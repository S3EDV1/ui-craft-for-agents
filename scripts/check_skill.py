#!/usr/bin/env python3
"""Validates skills/ui-design-engineer. Run from the repo root: python3 scripts/check_skill.py
Exit 1 on any problem. Checks: frontmatter and folder name, every path in the skill resolves
inside the skill folder, relative Markdown links in the repo exist, Stitch counts match the data file."""
import json, os, re, sys

ROOT = os.getcwd()
SK = 'skills/ui-design-engineer'
errors = []
def err(m): errors.append(m)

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
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(n.get('published', ''))): err(f'{nm}: published must be YYYY-MM-DD')
    if not isinstance(n.get('runtime_deps'), int) or n['runtime_deps'] < 0: err(f'{nm}: runtime_deps must be a non-negative integer')
    if 'min_kb' in n or 'gzip_kb' in n:
        if not n.get('size_source') or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(n.get('size_checked', ''))): err(f'{nm}: measured size needs size_source and size_checked')
        mk, gk = n.get('min_kb'), n.get('gzip_kb')
        if not (isinstance(mk, (int, float)) and isinstance(gk, (int, float)) and 0 < gk <= mk): err(f'{nm}: sizes must satisfy 0 < gzip_kb <= min_kb')
    elif n.get('size_source') or n.get('size_checked'): err(f'{nm}: size source given without a size')

# 5. README: last-review date matches the data file, in-page anchors exist
rd = open('README.md', encoding='utf-8').read()
mm = re.search(r'Last review(?:ed)?(?::| \|) (\d{4}-\d{2}-\d{2})', rd)
if not mm or mm.group(1) != data['checked']: err(f"README 'Last review' date ({mm.group(1) if mm else 'missing'}) does not match data file ({data['checked']})")
heads = {re.sub(r'[^a-z0-9 -]', '', h.lower()).strip().replace(' ', '-') for h in re.findall(r'^#+ (.+)$', rd, re.M)}
for a in re.findall(r'href="#([^"]+)"', rd):
    if a not in heads: err(f'README anchor #{a} has no matching heading')

if errors:
    print('FAILED'); [print(' -', e) for e in errors]; sys.exit(1)
print('skill checks passed')

# 6. blob/main links in README.md and llms.txt point to files that exist; no /tree/ or /raw/ links
import os
BLOB = 'https://github.com/S3EDV1/ui-design-toolkit/blob/main/'
for f in ('README.md', 'llms.txt'):
    s = open(f, encoding='utf-8').read()
    for u in re.findall(r'https://github\.com/S3EDV1/ui-design-toolkit/(?:blob/main|tree|raw)[^\s)>"]*', s):
        if not u.startswith(BLOB): err(f'{f}: internal link must use blob/main: {u}'); continue
        if not os.path.isfile(u[len(BLOB):].split('#')[0]): err(f'{f}: blob/main link target missing: {u}')
