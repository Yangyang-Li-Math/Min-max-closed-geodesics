#!/usr/bin/env python3
r"""submit_lint.py — is this vault ready to be submitted, and will it arrive whole?

Two different questions, and only the first has anyone else checking it.

**Will the submission be accepted.** Astrolabe's form validates a repository
before it will take it (`src/lib/server/submission.ts`): the repository must be
public, its licence must be one it can publish under, and it must look like a
vault — a `*Hypergraph/atoms/` pool with numbered sections either at the root
or under `topics/<name>/`. Those rules are mirrored here rather than restated,
so that a vault finds out at its own desk instead of at the form.

**Will it arrive whole.** Nobody checks this, and it is where the real damage
is. The exporter publishes a SUBSET, and what falls outside the subset is
dropped in silence: a figure the exporter cannot see does not warn, it just is
not there. Three ways a card loses content on the way to the site:

  * a figure written as a ```geometry block — the exporter reads `![[x.svg]]`
    wikilink embeds and nothing else;
  * anything under `## Notes` that sits outside the folded callout — the
    exporter takes the callout body and stops at the first line that is not
    part of it;
  * a `![[x.svg]]` naming a file that is not in the pool's `assets/`.

The site also shows two things taken from the first section, and both are easy
to get wrong while writing for a reader who is already inside the document: the
`# ` heading becomes the network's title in the index, and the first paragraph
becomes its blurb. "1. Introduction" is a fine chapter heading and a useless
title, and a blurb that ends in a colon is a sentence whose other half was an
embed.

Exit 1 on anything that would be refused or silently lost; warn on the rest.
Usage: python3 tools/submit_lint.py
"""
import re, sys, pathlib
import sys as _sys; _sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent)); import pools

V = pathlib.Path(__file__).resolve().parent.parent
bad, warn = [], []

# The set Astrolabe publishes under, from src/lib/server/submission.ts. Copyleft
# is neither accepted nor refused there — whether the compiled subset is a
# derivative work wants an answer written down once by a person — so it is a
# warning here rather than a failure.
ALLOWED = {'mit', 'apache-2.0', 'bsd-2-clause', 'bsd-3-clause', 'isc',
           'cc-by-4.0', 'cc0-1.0', 'unlicense'}
REVIEW = {'gpl-2.0', 'gpl-3.0', 'agpl-3.0', 'lgpl-2.1', 'lgpl-3.0', 'cc-by-sa-4.0'}

# ---- 1 · what the form checks ----------------------------------------------
lic = next((p for p in (V/'LICENSE', V/'LICENSE.md', V/'LICENSE.txt') if p.exists()), None)
if not lic:
    bad.append('no LICENSE — the form refuses a repository it cannot establish '
               'a licence for; the licence is what authorises publishing at all')
else:
    head = lic.read_text()[:400].lower()
    key = ('mit' if 'mit license' in head else
           'apache-2.0' if 'apache license' in head else
           'cc-by-4.0' if 'attribution 4.0' in head else
           'cc0-1.0' if 'cc0 1.0' in head else
           'bsd-3-clause' if 'redistribution and use' in head and 'neither the name' in head else
           'gpl-3.0' if 'gnu general public license' in head else None)
    if key in REVIEW:
        warn.append(f'LICENSE reads as {key}, which the form sends to review rather than accepting')
    elif key is None:
        warn.append('LICENSE present but its family was not recognised here — check it is one '
                    f'of: {", ".join(sorted(ALLOWED))}')

pool = pools.CLEAN[0]
if not (pool/'atoms').exists():
    bad.append(f'no {pool.name}/atoms/ — the form looks for a `*Hypergraph/atoms/` pool')

flat = sorted(p for p in V.glob('*.md') if re.match(r'^\d', p.name))
nested = sorted((V/'topics').glob('*/[0-9]*.md')) if (V/'topics').exists() else []
if not flat and not nested:
    bad.append('no numbered sections — the form looks for `NN-*.md` at the root or under topics/')

# ---- 2 · what the index will display ---------------------------------------
first = (flat or nested)[0] if (flat or nested) else None
if first:
    text = first.read_text()
    title = (re.search(r'^#\s+(.+)$', text, re.M) or [None, ''])[1].strip()
    if re.fullmatch(r'\d+[.．]?\s*(introduction|preliminaries|overview)?', title, re.I):
        bad.append(f'{first.name}: the heading "{title}" becomes the network\'s title in the index. '
                   'A section number is not a title.')
    body = re.sub(r'^---\n.*?\n---\n', '', text, flags=re.S)
    body = re.sub(r'^#\s+.*$', '', body, count=1, flags=re.M).strip()
    lead = body.split('\n\n')[0].strip() if body else ''
    if lead.endswith(':'):
        bad.append(f'{first.name}: the opening paragraph becomes the blurb and ends in a colon — '
                   'its other half is an embed the index will not show')
    if re.search(r'\[\[', lead):
        warn.append(f'{first.name}: the opening paragraph carries a wikilink; the index renders it as text')

cff = V/'CITATION.cff'
if not cff.exists():
    warn.append('no CITATION.cff — the site will credit the repository owner instead of the author, '
                'which it would rather not do')
else:
    c = cff.read_text()
    for field in ('authors:', 'license:', 'title:'):
        if field not in c:
            warn.append(f'CITATION.cff has no `{field}`')

# ---- 3 · what the exporter will silently drop -------------------------------
assets = {p.name for p in pool.rglob('*.svg')}
for f in pools.atoms():
    t = f.read_text()
    if '```geometry' in t:
        bad.append(f'{f.stem}: a ```geometry block. The exporter inlines `![[name.svg]]` embeds '
                   'and does not read this — the figure will not reach the site.')
    m = re.search(r'^## Notes\s*$', t, re.M)
    if m:
        seg, started = t[m.end():], False
        for ln in seg.split('\n'):
            if ln.lstrip().startswith('>'):
                started = True
            elif ln.strip() and not started and not ln.startswith('## '):
                bad.append(f'{f.stem}: prose under `## Notes` outside the folded callout. '
                           'The exporter takes the callout body only; this is dropped.')
                break
            elif started and ln.strip() and not ln.lstrip().startswith('>'):
                break
    for name in re.findall(r'!\[\[([^\]|#]+\.svg)', t):
        if name.strip() not in assets:
            bad.append(f'{f.stem}: embeds {name.strip()}, which is not in {pool.name}/assets/')

for m in bad:
    print(f'  {m}')
for m in warn:
    print(f'  warn: {m}')
print(f'\nsubmit lint: {len(bad)} blocker(s), {len(warn)} warning(s)'
      if bad or warn else 'submit lint: ready to submit')
sys.exit(1 if bad else 0)
