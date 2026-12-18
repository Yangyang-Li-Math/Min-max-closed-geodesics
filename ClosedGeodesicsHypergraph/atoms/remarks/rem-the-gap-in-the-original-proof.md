---
id: 544bbc7edf25
type: remark
references:
  - "[[ref-lusternik-schnirelmann|Lusternik & Schnirelmann, Méthodes topologiques dans les problèmes variationnels]]"
  - "[[ref-lyusternik-schnirelmann-addendum|Lyusternik & Schnirelmann, Topological methods in variational problems]]"
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Remark — The gap in the original proof

The theorem was announced seventeen years before it was proved, and the missing step is the one this network spends a whole section on.

## Statement

> [!remark] The gap in the original proof
> The argument published for [[thm-three-embedded-closed-geodesics-on-the-two-sphere|the three geodesics theorem]] in 1930 is incomplete. The gap was repaired in a 1947 addendum, and the refined [[def-curve-shortening-process|curve shortening process]] it turns on — the one that strictly preserves embeddedness, admitting no self-intersections — was given a rigorous and detailed exposition later.

## Notes

> [!note]- Notes (click to expand)
> - The 1930 monograph is [[ref-lusternik-schnirelmann]], the addendum [[ref-lyusternik-schnirelmann-addendum]], and the exposition Ballmann's [[ref-ballmann]], which is what this network follows.
> - **What was missing was exactly the embeddedness.** The min-max scheme and the topological count were in place from the start; what was not was a shortening process that could be run on a family of embedded curves and return a family of embedded curves. [[def-staggered-geodesic-replacement|Staggered geodesic replacement]] does not qualify — it lays a minimising geodesic across whatever else the curve was doing there — and the repair is to clear a tube around that geodesic before laying it down, at a cost of half the energy gained.
> - **Why the gap is easy to miss.** Every individual step of the 1930 argument is about a deformation that decreases energy, and each is correct; what fails is a property nobody was tracking, and it fails silently, since the deformed curve is still a perfectly good curve. That is the kind of defect a network of statements is built to make visible: embeddedness has to be a hypothesis and a conclusion of the same card, or it is not being carried at all.
