# The three geodesics theorem, as a network

Every Riemannian metric on the two-sphere carries at least three embedded
closed geodesics. This repository is the min-max proof of that, written as a
**pre-formalization network**.

The source is `incomplete_notes/Minmax_theory_on_curves_and_surfaces`, a
five-day mini-course. The network is what that text looks like when every
claim it makes is given its own address.

| | |
|---|---|
| Statements | 91 |
| Edges | 233 |
| Works cited | 10 |
| Sections | 4 |
| Settled | 31 of 31 — 24 proved here, 7 cited from the literature |

---

## What "as a network" means

A mathematical text carries a graph — this lemma is used by that theorem,
this word was defined three pages ago — and prints it as a linear document.
Reading is the work of rebuilding the graph in your head, and the parts of it
the author folded away have to be rebuilt too.

Here the graph is the artefact. Each statement is one Markdown file with its
own identity; each dependency is a file too; and the four numbered chapters at
the root are *thin* — prose that says what connects the statements, embedding
them rather than restating them. You can read it top to bottom like a document,
or follow one theorem down to the definitions it rests on, or open the graph
view and see the whole shape.

This is called **pre-formalization** because it is what would come before a
Lean or Rocq development and is useful without one. Deciding what the atomic
statements are, what each one depends on, and where the argument stops and the
literature begins is most of the work of formalizing, and none of it requires
a proof assistant. The output is a document a person can read and a skeleton a
machine could be pointed at.

### What it is not

It is not a formalization: nothing here is machine-checked, and a card can
pass every check in this repository while being false. What the checks buy is
structural rigidity — that every term used is defined somewhere, that every
statement's dependencies are declared, that the boundary between what is
proved here and what is imported is explicit. That is a precondition for
correctness, not a substitute for it.

---

## Opening it

**Nothing has to be configured.** The vault's settings are committed, so a
fresh clone opens correctly:

```bash
git clone https://github.com/Yangyang-Li-Math/Min-max-closed-geodesics.git
```

then in Obsidian: **Open folder as vault** → choose the cloned folder. Start at
[`00-introduction.md`](00-introduction.md).

Stock Obsidian, nothing to install. There are no community plugins, so
Obsidian will not ask you to trust anything.

What is already set, and why, in case something looks wrong:

| Setting | Value | Why |
|---|---|---|
| Appearance → CSS snippets | `card-types` **on** | colours each statement callout by what it is. **If every callout is grey, this is what is off** — a definition then looks exactly like a theorem. |
| Files & links → Excluded files | `tools/`, `incomplete_notes/`, `FRONTIER.md`, `README.md` | keeps the machinery, the LaTeX source and the generated files out of search and out of the graph, so what you see is the mathematics |
| Files & links → New note location | `ClosedGeodesicsHypergraph` | see the warning below |
| Graph view → Groups | one colour per `type:`, and `status: cited` in grey | a card whose proof is in the literature should not look like one proved here. Status groups are listed after type groups because Obsidian takes the **last** matching group. |

`.obsidian/workspace.json` is deliberately **not** committed — it is one
reader's pane layout, not part of the network — so you get Obsidian's default
layout and a pull never overwrites yours.

### One thing to be careful about

**Clicking an unresolved `[[link]]` creates an empty note.** That is Obsidian's
behaviour and no setting turns it off; it is how three empty cards got into
this vault while it was being built. If it happens, delete the file — nothing
linked to it except your click. The New note location above is set so that an
accidental note at least lands in the pool rather than at the root, where it
would sit among the chapters looking like one.

---

## Reading it

The four numbered files at the root are the exposition.

* [`00-introduction.md`](00-introduction.md) — the question, why the answer is
  three and not one, and the vocabulary
* [`01-birkhoff-curve-shortening.md`](01-birkhoff-curve-shortening.md) — one
  closed geodesic, by min-max on a compact space of piecewise geodesic curves
* [`02-lyusternik-schnirelmann.md`](02-lyusternik-schnirelmann.md) — the same
  scheme with a deformation that cannot make a curve cross itself
* [`03-resolution.md`](03-resolution.md) — where the number three comes from,
  and the theorem

Every card has the same anatomy:

```
---
id: 4606badb2311      sha256 of the Statement — the mathematical address
type: theorem
status: proved        computed by the tools, never written by hand
references:           where it comes from; provenance is metadata, not content
---
# Theorem — <what it says>
<one or two sentences of intuition>
## Statement          mathematics only: no names, no citations, no section pointers
## Proof              folded; absent means the status says why
## Notes              folded; commentary, the source's wording, why a constant is what it is
```

The `id` is worth understanding, because it is the one thing that behaves
unusually: it is the hash of the Statement and of nothing else. Renaming a
file is free and changes no identity; changing a single word of a Statement
changes the address, deliberately, because it is a different claim. Proofs,
Notes, link display text and filenames do not enter it.

`ClosedGeodesicsHypergraph/rules.md` states the conventions in full, and
`ClosedGeodesicsHypergraph/notation.md` is normative: one name and one symbol
per concept, with the card that defines each, plus the **ground notions** —
the things this network uses without defining, because carding all of
Riemannian geometry to reach the first statement about closed geodesics would
serve nobody.

### What a status means

| | |
|---|---|
| `proved` | the argument is on the card, and every citation in it resolves inside this repository or to a declared ground notion |
| `cited` | somebody else's theorem, consumed here and not reproved; `cited:` names where the proof is |
| `debt` | the statement stands, the proof is missing — **there are none** |

The seven `cited` cards are the network's boundary: Nash's embedding theorem,
Smale's theorem on `Diff(S²)`, Alexandrov comparison, Abraham's bumpy metric
theorem, the Thom isomorphism, Arzelà–Ascoli, and the sharpness example. That
list is not curated by hand — see `boundary_lint` below, which is how those
seven were found.

---

## The harness

The checks are not decoration. Most of them exist because something went wrong
once and no other check could see it. They are Python 3, standard library
only — no dependencies, no virtual environment.

```bash
python3 tools/loop.py          # one turn: wire, address, check, report
python3 tools/loop.py --fix    # also insert the links a card is missing
```

That is the whole workflow. `loop.py` exists because the steps are **not
interchangeable and the wrong order fails silently**: edges are rebuilt from
the links in the cards, and an edge's address is computed from its endpoints'
addresses, so addressing before wiring leaves stale ids behind while every
individual file stays well-formed.

### The three things it does

**Wire** — `gen_bib` rebuilds `references.bib` from the reference cards,
`gen_edges` rebuilds `edges/` from the links in the cards, and `assign_ids`
addresses first the cards and then the edges.

**Saturate** — `saturate.py` computes the number the loop drives to zero:
concepts used in a Statement that are registered in `notation.md` and linked
at their first occurrence. With `--fix` it inserts the multi-word ones. Single
words are never inserted automatically, because `geodesic` occurs inside
`closed geodesic`, `geodesic ball` and `piecewise geodesic`, and a
substitution that cut one of those in half would link a reader to a card that
does not define what they clicked.

**Check** — eight gates and four advisory checks.

| gate | what it catches |
|---|---|
| `structure_lint` | a second `## Statement`, which makes a card's address meaningless while rendering perfectly; a `references:` entry resolving to nothing; a word `notation.md` retired still being used |
| `boundary_lint` | a named theorem used in a proof and stated nowhere — the network quietly not being self-contained |
| `render_lint` | LaTeX that will not render in Obsidian; a callout whose type disagrees with the card's |
| `noise_lint` | author names, citations or section pointers inside a Statement |
| `edge_lint` | an edge with no link behind it, or a link with no edge |
| `bib_lint` | a reference card without a BibTeX entry, or a `references.bib` out of sync |
| `figure_lint`, `hedge_lint` | a figure that does not exist; a hedge like "nearly optimal" standing where a bound should be |

The advisory four — `notation_lint`, `bundle_lint`, `shared_lint`,
`rigor_lint` — report and exit zero, because each asks a question only a
person can answer: is this symbol registered against the right card, does this
card define two things that should be one card each, are these two proofs
repeating a lemma nobody has extracted, is this proof an outline dressed as a
proof.

### Two more, run by hand

```bash
python3 tools/frontier.py     # regenerates FRONTIER.md: what to expand next
python3 tools/cone.py         # is the root's proof cone closed?
```

`cone.py` walks a card's dependency cone and reports whether every path ends
at something settled. For the root it currently says:

```
=== cone of [[thm-three-embedded-closed-geodesics-on-the-two-sphere]] ===
  statements in cone : 15
  leaves (landing)   : 5  (5 proved, 0 debt)
  debts (breakpoints): 0
  VERDICT: CLOSED — every path ends at a proved leaf or a definition
```

`FRONTIER.md` is generated and not committed: a stale copy claims to say what
to do next while describing an older graph.

### Adding to it

The cycle is: pick a passage, split it into concepts, look for the claims the
prose folded into subordinate clauses, decide for each whether it is a card or
a ground notion, write it, register its terms in `notation.md`, replace the
passage with embeds, and run the loop. Repeat until both numbers are zero.
`rules.md § 6` says the same thing in the vault's own terms.

---

## Layout

```
00-…03-….md                     the exposition
ClosedGeodesicsHypergraph/
  atoms/<type>s/                one file per statement
  edges/{references,depends,uses}/    one file per dependency
  rules.md                      what a card is and what an edge means
  notation.md                   one symbol per concept, and the ground notions
bibliography/references/        one file per work cited
tools/                          the checks, and loop.py which runs them
incomplete_notes/               the LaTeX source this was cut from
```

## Licence

The lecture notes in `incomplete_notes/` are their author's. The network is
offered under the same terms as the rest of this repository.
