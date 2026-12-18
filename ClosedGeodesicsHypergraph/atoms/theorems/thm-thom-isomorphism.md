---
id: ba481daaae2a
status: cited
type: theorem
cited: true
references:
  - "plain citation: standard, e.g. Milnor & Stasheff, Characteristic Classes, § 10"
---

# Theorem — Thom isomorphism

Imported, not proved here. The relative homology of a disc bundle over its boundary sphere bundle is the homology of the base, shifted by the rank. It is the entire source of the number three.

## Statement

> [!theorem] Thom isomorphism
> Let $\pi : D \to B$ be the disc bundle of a real line bundle over a closed manifold $B$, with boundary $\partial D$. Then for every $i$,
> $$
> H_i \big( D, \, \partial D; \, \mathbb{Z}_2 \big) \;\cong\; H_{i-1} \big( B; \, \mathbb{Z}_2 \big) ,
> $$
> the isomorphism being [[def-cap-product|cap product]] with the [[def-thom-class|mod two Thom class]].

## Notes

> [!note]- Notes (click to expand)
> - **Mod two coefficients are what make it unconditional.** Over $\mathbb{Z}$ the isomorphism needs the bundle to be orientable, and the bundle this network applies it to is not. That restriction is also why the classes it produces are classes of *unoriented* curves.
> - **Only the line bundle case is used**, and only over $\mathbb{RP}^2$. The general statement is for a rank $k$ bundle with a shift by $k$.
> - This is one of the network's boundaries: the statement is here so that what rests on it is visible, and the proof is not.
