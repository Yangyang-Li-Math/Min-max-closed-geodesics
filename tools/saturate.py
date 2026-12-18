#!/usr/bin/env python3
r"""saturate.py — the closing loop: one number for how linked the graph is.

`term_lint` and `undefined_lint` each surface bare terms, from different
angles and with different false positives, and both exit 0. That is right for
advisory checks and wrong for a loop: a loop needs a quantity that goes to
zero, and a way to move it. This driver computes that quantity and, with
`--fix`, moves the safe part of it.

Three counts, and only the third is the loop's:

  1. **registration** — every definition and equation card must have a row in
     `notation.md`. Nothing is auto-fixable here: naming a concept is a
     judgement, and a row written by a script would say nothing.
  2. **suppressed** — bare occurrences that are correctly bare. A later repeat
     in the same section (rules.md § 5 asks for the *first* occurrence), a
     card's own term inside its own Statement, a word swallowed by a longer
     phrase, anything inside maths or inside a link already.
  3. **missing** — a concept's first use in a Statement, in prose, with no
     link on it. This is the number the loop drives to zero.

`--fix` inserts the links for the multi-word cases and re-runs `assign_ids`.
Single words are never auto-linked: `geodesic` occurs inside `closed
geodesic`, `geodesic ball`, `geodesic triangle` and `piecewise geodesic`, and
a substitution that cut one of those in half would link a reader to a card
that does not define what they clicked. Those are listed for a person.

Inserting a link edits a Statement, which changes its id — deliberately, since
a Statement that now names its terms is a different text. So this is a batch
one runs on purpose, never a hook on save.

Usage: python3 tools/saturate.py [--fix]
"""
import re, sys, pathlib, subprocess
import sys as _sys; _sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent)); import pools

V = pathlib.Path(__file__).resolve().parent.parent
FIX = '--fix' in sys.argv

# ---- the concept inventory --------------------------------------------------
concept_cards = [f for f in pools.atoms() if f.parent.name in ('definitions', 'equations')]
term2card = dict(pools.definition_terms())
for f in concept_cards:                       # equation cards claim their title too
    if f.parent.name != 'equations':
        continue
    m = re.search(r'^#\s+.*?—\s*(.+)$', f.read_text(), re.M)
    if m:
        for ph in pools.phrases_of(m.group(1)):
            term2card.setdefault(ph, f.stem)
phrases = sorted(term2card, key=len, reverse=True)

# ---- registration -----------------------------------------------------------
notation = (pools.CLEAN[0] / 'notation.md').read_text()
registered = set(re.findall(r'\[\[([a-z0-9-]+)\]\]', notation))
ground_rows = re.findall(r'^\|\s*([^|]+?)\s*\|\s*[^|]+?\s*\|$', notation, re.M)
unregistered = sorted(f.stem for f in concept_cards if f.stem not in registered)

# ---- link saturation --------------------------------------------------------
def spans_to_skip(body):
    """Places a term may sit without owing a link.

    Inside an existing wikilink or embed; inside maths, where a wikilink would
    render as raw text; and on a callout header line, which is the statement's
    title rather than its prose (`assign_ids` drops those lines too).
    """
    out = [(m.start(), m.end()) for m in re.finditer(r'!?\[\[[^\]]*\]\]', body)]
    out += [(m.start(), m.end()) for m in re.finditer(r'\$\$.*?\$\$', body, re.S)]
    out += [(m.start(), m.end()) for m in re.finditer(r'\$[^$\n]*\$', body)]
    out += [(m.start(), m.end()) for m in re.finditer(r'^\s*>+\s*\[![a-z]+\].*$', body, re.M)]
    return out

missing, suppressed, linked = [], 0, 0
edits = {}                                     # file -> list of (start, end, card, phrase)

for f in pools.atoms():
    text = f.read_text()
    m = re.search(r'## Statement\n(.*?)(?=\n## Proof|\n## Notes|\n## References|\Z)', text, re.S)
    if not m:
        continue
    body, base = m.group(1), m.start(1)
    skip = spans_to_skip(body)
    low = body.lower()
    claimed = []
    for ph in phrases:                          # longest first
        card = term2card[ph]
        if card == f.stem:
            continue
        already = re.search(r'!?\[\[' + re.escape(card) + r'[\|\]]', body)
        if already:
            linked += 1
        first = True
        for occ in re.finditer(r'(?<![a-z])' + re.escape(ph) + r'(?![a-z])', low):
            s, e = occ.start(), occ.end()
            if any(a <= s < b for a, b in skip) or any(a <= s < e <= b for a, b in claimed):
                claimed.append((s, e)); suppressed += 1; continue
            claimed.append((s, e))
            if already or not first:
                suppressed += 1; continue
            first = False
            if ' ' in ph or '-' in ph:
                edits.setdefault(f, []).append((base + s, base + e, card, body[s:e]))
                missing.append((f.stem, ph, card, True))
            else:
                missing.append((f.stem, ph, card, False))

auto = [x for x in missing if x[3]]
byhand = [x for x in missing if not x[3]]

print('concept coverage')
print(f'  definition + equation cards   {len(concept_cards):>4}')
print(f'  registered in notation.md     {len(concept_cards) - len(unregistered):>4}'
      f'  ({100 * (len(concept_cards) - len(unregistered)) // max(len(concept_cards),1)}%)')
print(f'  ground notions declared       {len(ground_rows):>4}')
for s in unregistered:
    # a paste-ready row, not an inserted one: naming a concept is the one part
    # of this loop a script must not do, and a row written by a machine would
    # say nothing a reader could not already read off the filename
    kind = 'Displayed formulas' if s.startswith('eq-') else 'the table'
    print(f'    UNREGISTERED  {s}')
    print(f'                  paste into {kind}:  | ? | ? | [[{s}]] |')
print()
print('link saturation (Statement sections)')
print(f'  concept uses already linked   {linked:>4}')
print(f'  correctly bare (suppressed)   {suppressed:>4}')
print(f'  first use missing a link      {len(missing):>4}'
      f'   ({len(auto)} auto-fixable, {len(byhand)} single-word, by hand)')
for stem, ph, card, _ in auto:
    print(f'    FIX   {stem}: "{ph}" -> [[{card}]]')
for stem, ph, card, _ in byhand:
    print(f'    HAND  {stem}: "{ph}" -> [[{card}]]  (single word — inside a compound?)')

if FIX and edits:
    for f, es in edits.items():
        text = f.read_text()
        for start, end, card, shown in sorted(es, reverse=True):
            text = text[:start] + f'[[{card}|{shown}]]' + text[end:]
        f.write_text(text)
    print(f'\nrewrote {len(edits)} card(s); re-addressing')
    subprocess.run([sys.executable, str(V / 'tools' / 'assign_ids.py')], check=True)
    subprocess.run([sys.executable, str(V / 'tools' / 'gen_edges.py')], check=True)

print(f'\nsaturation: {len(missing)} link(s) short of closed'
      + ('' if not unregistered else f', {len(unregistered)} card(s) unregistered'))
sys.exit(0)
