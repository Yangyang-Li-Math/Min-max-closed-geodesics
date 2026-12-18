---
id: 1f1f74ef823c
status: proved
type: proposition
references:
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Proposition — Degree one sweepouts have positive width

The one place the topology of the sphere enters the existence argument. Everything before it is a construction on curves; everything after it holds for any class of positive width.

## Statement

> [!proposition] Degree one sweepouts have positive width
> Let $M$ be a Riemannian [[def-two-sphere|two-sphere]] and let the homotopy class of [[def-sweepout|sweepouts]] be the one whose induced map from the two-sphere to $M$ has [[def-degree-of-a-map|degree]] one. Then the [[def-width|width]] of that class is positive.

## Proof

> [!note]- Proof (click to expand)
> A sweepout in this class induces a [[def-degree-of-a-map|degree]] one map of the two-sphere to $M$, so it is surjective and its slices cannot all bound a region of small area on one side: some slice $\sigma(\cdot, t_0)$ separates $M$ into two pieces of equal area. The [[def-cheeger-isoperimetric-constant|isoperimetric constant]] of $M$ then bounds the [[def-length-of-a-curve|length]] of that slice from below by a positive number depending only on $(M,g)$, and [[lem-length-squared-at-most-two-pi-energy|the exchange inequality]] converts that into a lower bound on the [[def-energy-of-a-curve|energy]] of the slice. Since this holds for every sweepout in the class, the infimum over the class of the maximum over slices is positive. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **The bound is uniform over the class, which is what the min-max needs.** A statement about one sweepout would say nothing: the width is an infimum, and only a bound holding for every competitor survives it.
> - **Nothing else in the existence argument uses the sphere.** The construction of the shortening map, all four of its axioms, and the tightening are statements about a compact Riemannian manifold. Replace the sphere by any surface with a class of sweepouts of positive width and the same argument runs unchanged — which is the reason the count *three*, later, has to come from somewhere else entirely.
