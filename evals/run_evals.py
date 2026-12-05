#!/usr/bin/env python3
"""Static eval runner.
  python3 evals/run_evals.py run <case-id> <output-dir>   check files an agent produced for a case (exit 1 if any check fails)
  python3 evals/run_evals.py selftest                      run every case against evals/fixtures/<id>/pass (must pass)
                                                           and evals/fixtures/<id>/fail (must fail); used in CI
The checks read files only. They do not run an agent."""
import fnmatch, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, '..', 'skills', 'ui-design-engineer', 'data', 'sources.json'), encoding='utf-8'))
# Packages that count as animation engines: every motion entry in the data file with an npm package
# (unless marked counts_as_engine false), plus a few known aliases and sibling packages.
ALIASES = {'framer-motion', 'anime.js', 'react-spring', 'lottie-react', '@rive-app/react', '@rive-app/canvas', '@lottiefiles/dotlottie-web', '@lottiefiles/dotlottie-react', '@react-spring/three', '@react-three/drei', '@babylonjs/core'}
ENGINES = {m['npm']['npm'] for m in DATA['motion'] if m.get('npm') and m.get('counts_as_engine', True)}
ANIM = ENGINES | ALIASES

def files(d, pats):
    out = []
    for dp, dn, fs in os.walk(d):
        dn[:] = [x for x in dn if x not in ('node_modules', '.git')]
        for f in fs:
            if any(fnmatch.fnmatch(f, p) for p in pats): out.append(os.path.join(dp, f))
    return out

def read(p):
    try: return open(p, encoding='utf-8', errors='replace').read()
    except OSError: return ''

def run_check(c, d):
    t = c['type']
    if t in ('regex_present', 'regex_absent'):
        fl = re.I if 'i' in c.get('flags', '') else 0
        n = sum(len(re.findall(c['pattern'], read(f), fl)) for f in files(d, c['files']))
        return (n >= c.get('min', 1)) if t == 'regex_present' else (n == 0)
    if t == 'max_animation_libs':
        libs = set()
        for f in files(d, ['package.json']):
            try: j = json.loads(read(f))
            except ValueError: continue
            for k in ('dependencies', 'devDependencies'): libs |= set(j.get(k, {})) & ANIM
        return len(libs) <= c['max']
    if t == 'reduced_motion_if_animated':
        txt = ''.join(read(f) for f in files(d, ['*.css', '*.html', '*.js', '*.jsx', '*.ts', '*.tsx', '*.mjs']))
        css_anim = re.search(r'@keyframes|animation\s*:|transition\s*:', txt)
        js_anim = re.search(r'\.animate\(|\bgsap\.|\banime\(|from\s+[\'"](motion|motion/react|framer-motion|animejs|@react-spring/[a-z]+|gsap)[\'"]|require\([\'"](gsap|animejs|motion)[\'"]\)|\brequestAnimationFrame\s*\(', txt)
        pkg_anim = False
        for f in files(d, ['package.json']):
            try: j = json.loads(read(f))
            except ValueError: continue
            pkg_anim |= bool((set(j.get('dependencies', {})) | set(j.get('devDependencies', {}))) & ANIM)
        if not (css_anim or js_anim or pkg_anim): return True
        return bool(re.search(r'prefers-reduced-motion|useReducedMotion|reducedMotion', txt))
    if t == 'report_sections':
        r = read(os.path.join(d, 'REPORT.md')).lower()
        return bool(r) and all(p in r for p in c['phrases'])
    raise SystemExit(f'unknown check type {t}')

def run_case(case, d):
    ok = True
    for c in case['checks']:
        r = run_check(c, d); ok &= r
        print(f"  {'PASS' if r else 'FAIL'}  {case['id']}: {c['why']}")
    return ok

cases = {c['id']: c for c in json.load(open(os.path.join(HERE, 'cases.json')))['cases']}
a = sys.argv[1:]
if len(a) == 3 and a[0] == 'run':
    sys.exit(0 if run_case(cases[a[1]], a[2]) else 1)
if a == ['selftest']:
    bad = 0
    for cid, case in cases.items():
        fx = os.path.join(HERE, 'fixtures', cid)
        extra = sorted(k for k in os.listdir(fx) if k.startswith(('fail-', 'pass-'))) if os.path.isdir(fx) else []
        kinds = ['pass', 'fail'] + extra
        for kind in kinds:
            d = os.path.join(HERE, 'fixtures', cid, kind)
            if not os.path.isdir(d): print(f'missing fixture {d}'); bad += 1; continue
            print(f'{cid}/{kind}')
            res = run_case(case, d)
            if kind.startswith('pass') and not res: bad += 1; print('  ^ expected every check to pass')
            if kind.startswith('fail') and res: bad += 1; print('  ^ expected at least one check to fail')
    # coverage: for every engine in the data file, a project that adds it next to another engine must fail the one-engine check
    import tempfile
    chk = [c for c in cases['landing-page']['checks'] if c['type'] == 'max_animation_libs'][0]
    for pkg in sorted(ANIM):
        other = 'gsap' if pkg != 'gsap' else 'motion'
        with tempfile.TemporaryDirectory() as td:
            open(os.path.join(td, 'package.json'), 'w').write(json.dumps({'dependencies': {pkg: '1', other: '1'}}))
            if run_check(chk, td): bad += 1; print(f'coverage gap: {pkg} is not counted as an animation package')
    print(f'coverage: {len(ANIM)} animation package names checked ({len(ENGINES)} from the data file, {len(ALIASES)} aliases)')
    print('selftest', 'FAILED' if bad else 'ok'); sys.exit(1 if bad else 0)
sys.exit(__doc__)
