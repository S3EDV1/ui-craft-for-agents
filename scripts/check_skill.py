#!/usr/bin/env python3
"""Validates skills/ui-design-engineer. Run from the repo root: python3 scripts/check_skill.py
Exit 1 on any problem. Checks: frontmatter and folder name, every path in the skill resolves
inside the skill folder, relative Markdown links in the repo exist, Stitch counts match the data file."""
import datetime, json, os, re, sys

ROOT = os.getcwd()
SK = 'skills/ui-design-engineer'
errors = []
def err(m): errors.append(m)
def isodate(s):
    """True for a real calendar date written YYYY-MM-DD (2026-99-99 is rejected)."""
    try: datetime.date.fromisoformat(str(s)); return re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(s)) is not None
    except ValueError: return False

# 1. frontmatter
text = open(f'{SK}/SKILL.md', encoding='utf-8').read()
m = re.match(r'---\n(.*?)\n---\n', text, re.S)
if not m: sys.exit('SKILL.md has no frontmatter')
fm = {}
for line in m.group(1).split('\n'):
    if re.match(r'^[A-Za-z_-]+:', line):
        k, _, v = line.partition(':'); fm[k] = v.strip()
name = fm.get('name', '')
if name != os.path.basename(SK): err(f"frontmatter name '{name}' does not match folder '{os.path.basename(SK)}'")
if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name) or len(name) > 64: err('name must be lowercase letters, digits and single hyphens, max 64 chars')
d = fm.get('description', '')
if not d or len(d) > 1024: err(f'description must be 1-1024 chars (is {len(d)})')
if len(fm.get('compatibility', '')) > 500: err('compatibility longer than 500 chars')

# 2. paths inside the skill resolve inside the skill folder
PATH = re.compile(r'`([A-Za-z0-9_][A-Za-z0-9_./-]*\.(?:md|json|png|py|sh|txt|yml))`')
LINK = re.compile(r'\]\((?!https?://|#|mailto:)([^)#\s]+)|(?:src|srcset|href)="(?!https?://|#|mailto:)([^"#\s]+)"')
skill_files = [os.path.join(dp, f) for dp, _, fs in os.walk(SK) for f in fs if f.endswith('.md')]
for f in skill_files:
    t = open(f, encoding='utf-8').read()
    for ref in set(PATH.findall(t)) | {a or b for a, b in LINK.findall(t)}:
        cands = [os.path.normpath(os.path.join(SK, ref)), os.path.normpath(os.path.join(os.path.dirname(f), ref))]
        hit = [c for c in cands if os.path.exists(c)]
        if not hit:
            # allow references to repo files outside the skill only if written as a plain word, not a path in backticks
            err(f'{f}: path `{ref}` not found inside the skill folder'); continue
        if not any(c == SK or c.startswith(SK + '/') for c in hit): err(f'{f}: path `{ref}` points outside the skill folder')
# files the skill relies on must exist
for need in ['data/sources.json', 'assets/examples/design-1.png', 'assets/examples/design-2.png', 'assets/examples/design-3.png', 'assets/examples/design-4.png']:
    if not os.path.exists(f'{SK}/{need}'): err(f'missing {SK}/{need}')

# 3. relative links in all repo Markdown files exist
for dp, dn, fs in os.walk('.'):
    dn[:] = [x for x in dn if x != '.git']
    for f in fs:
        if not f.endswith('.md'): continue
        p = os.path.join(dp, f); t = open(p, encoding='utf-8').read()
        for ref in {a or b for a, b in LINK.findall(t)}:
            if not os.path.exists(os.path.normpath(os.path.join(dp, ref))): err(f'{p}: broken relative link {ref}')

# 4. Stitch counts
data = json.load(open(f'{SK}/data/sources.json', encoding='utf-8'))
skills = data['stitch']['skills']
st = open(f'{SK}/references/stitch-skills.md', encoding='utf-8').read()
mm = re.search(r'\*\*(\d+) skills\*\*: (\d+) in stitch-design, (\d+) in stitch-build, (\d+) in stitch-utilities', st)
if not mm: err('stitch-skills.md: count sentence not found')
else:
    got = tuple(int(x) for x in mm.groups())
    want = (len(skills),) + tuple(sum(1 for s in skills if s['plugin'] == p) for p in ('stitch-design', 'stitch-build', 'stitch-utilities'))
    if got != want: err(f'stitch-skills.md says {got}, data file has {want}')
# every motion library's first URL appears in the reference prose
mt = open(f'{SK}/references/motion-engines.md', encoding='utf-8').read()
for lib in data['motion']:
    if lib['urls'] and lib['urls'][0].rstrip('/') not in mt: err(f"data file lists {lib['name']} but its URL {lib['urls'][0]} is not in motion-engines.md")

# 4b. data file structure
for lib in data['motion']:
    n = lib.get('npm')
    if not n or 'version' not in n: continue
    nm = lib['name']
    if not isodate(n.get('published', '')): err(f'{nm}: published must be YYYY-MM-DD')
    if not isinstance(n.get('runtime_deps'), int) or n['runtime_deps'] < 0: err(f'{nm}: runtime_deps must be a non-negative integer')
    if 'min_kb' in n or 'gzip_kb' in n:
        if not n.get('size_source') or not isodate(n.get('size_checked', '')): err(f'{nm}: measured size needs size_source and size_checked')
        mk, gk = n.get('min_kb'), n.get('gzip_kb')
        if not (isinstance(mk, (int, float)) and isinstance(gk, (int, float)) and 0 < gk <= mk): err(f'{nm}: sizes must satisfy 0 < gzip_kb <= min_kb')
    elif n.get('size_source') or n.get('size_checked'): err(f'{nm}: size source given without a size')

# 5. README: last-review date matches the data file, in-page anchors exist
rd = open('README.md', encoding='utf-8').read()
mm = re.search(r'Last review(?:ed)?(?::| \|) (\d{4}-\d{2}-\d{2})', rd)
if not mm or mm.group(1) != data['checked']: err(f"README 'Last review' date ({mm.group(1) if mm else 'missing'}) does not match data file ({data['checked']})")
heads = {re.sub(r'[^a-z0-9 -]', '', h.lower()).strip().replace(' ', '-') for h in re.findall(r'^#+ (.+)$', rd, re.M)}
heads |= set(re.findall(r'<a\s+(?:id|name)="([^"]+)"', rd))  # HTML anchors are valid targets too
for a in re.findall(r'href="#([^"]+)"', rd):
    if a not in heads: err(f'README anchor #{a} has no matching heading')


# 6. blob/main links in README.md and llms.txt point to files that exist; no /tree/ or /raw/ links
import os
BLOB = 'https://github.com/S3EDV1/ui-craft-for-agents/blob/main/'
for f in ('README.md', 'llms.txt'):
    s = open(f, encoding='utf-8').read()
    for u in re.findall(r'https://github\.com/S3EDV1/ui-craft-for-agents/(?:blob/main|tree|raw)[^\s)>"]*', s):
        if not u.startswith(BLOB): err(f'{f}: internal link must use blob/main: {u}'); continue
        if not os.path.isfile(u[len(BLOB):].split('#')[0]): err(f'{f}: blob/main link target missing: {u}')

# 7. every record type in the data file has the right shape
D = r'\d{4}-\d{2}-\d{2}'
def is_url(u): return isinstance(u, str) and re.fullmatch(r'https?://[^\s]+', u) is not None
def need(rec, where, keys):
    for k in keys:
        if not isinstance(rec.get(k), str) or not rec[k].strip(): err(f'{where}: "{k}" must be a non-empty string')
if not isodate(data.get('checked', '')): err('data file: checked must be YYYY-MM-DD')
for key in ('motion', 'components'):
    if not isinstance(data.get(key), list) or not data[key]: err(f'data file: {key} must be a non-empty list'); continue
    names = [r.get('name') for r in data[key]]
    if len(set(names)) != len(names): err(f'data file: duplicate names in {key}')
    for r in data[key]:
        w = f"{key}/{r.get('name', '?')}"
        need(r, w, ['name'] + (['summary'] if key == 'motion' else ['best_for', 'license']))
        if not isinstance(r.get('urls'), list) or not r['urls'] or not all(is_url(u) for u in r['urls']): err(f'{w}: urls must be a non-empty list of http(s) URLs')
        if key == 'motion' and 'counts_as_engine' in r and not isinstance(r['counts_as_engine'], bool): err(f'{w}: counts_as_engine must be true or false')
        n = r.get('npm')
        if n is not None:
            if not isinstance(n, dict) or not isinstance(n.get('npm'), str) or not n['npm']: err(f'{w}: npm record needs a package name')
            elif 'version' in n:
                for k in ('version', 'license_field'):
                    if not isinstance(n.get(k), str) or not n[k]: err(f'{w}: npm.{k} must be a non-empty string')
                if not re.fullmatch(r'\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?', str(n.get('version'))): err(f"{w}: npm.version must look like 1.2.3")
                if not isodate(n.get('published', '')): err(f'{w}: npm.published must be YYYY-MM-DD')
                if not isinstance(n.get('runtime_deps'), int) or isinstance(n.get('runtime_deps'), bool) or n['runtime_deps'] < 0: err(f'{w}: npm.runtime_deps must be a non-negative integer')
                for k in ('peer_react', 'peer_react_native'):
                    if k not in n or not (n[k] is None or isinstance(n[k], str)): err(f'{w}: npm.{k} must be a string or null')
                if not isinstance(n.get('unpacked_kb'), (int, float)) or n['unpacked_kb'] <= 0: err(f'{w}: npm.unpacked_kb must be a positive number')
st = data['stitch']
for k in ('repo', 'docs_index'):
    if not is_url(st.get(k)): err(f'stitch.{k} must be a URL')
for r in st.get('pages', []):
    need(r, f"stitch.pages/{r.get('topic', '?')}", ['topic', 'summary'])
    if not is_url(r.get('url')): err(f"stitch.pages/{r.get('topic', '?')}: url must be a URL")
if not st.get('pages'): err('stitch.pages must not be empty')
for r in st['skills']:
    w = f"stitch.skills/{r.get('skill', '?')}"
    need(r, w, ['plugin', 'skill', 'does'])
    if r.get('plugin') not in ('stitch-design', 'stitch-build', 'stitch-utilities'): err(f'{w}: unknown plugin')
    if not isinstance(r.get('on_docs_page'), bool): err(f'{w}: on_docs_page must be true or false')
com = st.get('community')
for r in (com if isinstance(com, list) else [com]):
    if not isinstance(r, dict): err('stitch.community must be a record or a list of records'); continue
    need(r, 'stitch.community', ['name', 'by'])
    if not is_url(r.get('url')): err('stitch.community: url must be a URL')
for r in data.get('conventions', []):
    need(r, 'conventions', ['used_for'])
    if not is_url(r.get('url')): err(f"conventions: url must be a URL ({r.get('used_for', '?')[:30]})")

if errors:
    print('FAILED'); [print(' -', e) for e in errors]; sys.exit(1)
print('skill checks passed')
