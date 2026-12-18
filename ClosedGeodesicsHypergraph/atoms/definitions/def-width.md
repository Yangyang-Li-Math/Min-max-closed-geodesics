---
id: d37954ed3837
type: definition
references:
  - "[[ref-birkhoff|Birkhoff, Dynamical systems with two degrees of freedom]]"
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Definition — Width of a homotopy class of sweepouts

The size of the largest curve a family cannot avoid passing through, minimised over all families in the class. It is a min-max value, and the number the whole construction is built to realise.

## Statement

> [!definition] Width of a homotopy class of sweepouts
> Let $\Omega$ be the [[def-sweepout|sweepouts]] of a Riemannian [[def-two-sphere|two-sphere]] $M$, and for $\hat\sigma \in \Omega$ let $\Omega_{\hat\sigma}$ be the set of sweepouts homotopic to $\hat\sigma$ through sweepouts. The *width* of that class is
> $$
> W \;=\; \inf_{\sigma \in \Omega_{\hat\sigma}} \ \max_{t \in [0,1]} \ E(\sigma(\cdot, t)) ,
> $$
>
> where $E$ is the [[def-energy-of-a-curve|energy]] of the slice:
>
> ![[eq-energy-of-a-curve]]

## Notes

> [!note]- Notes (click to expand)
> - **The order of the quantifiers is the definition.** The maximum is over the slices of one family — the worst curve it is forced through — and the infimum is over families. A family may be improved anywhere except at its worst slice; the width is what survives every improvement.
> - **Positivity is a theorem, not part of the definition.** For $M$ diffeomorphic to the two-sphere and the class in which the induced map from the two-sphere has degree one, $W > 0$: some slice of any such family separates $M$ into two pieces of equal area, and the Cheeger isoperimetric constant bounds its length from below. This is the only place the topology of the sphere enters the existence argument, and everything downstream is a statement about an arbitrary positive $W$.
> - **Energy, not length.** Length is invariant under reparametrisation and so cannot be decreased in that direction; energy is minimised over reparametrisations exactly at constant speed. The two agree on curves of constant speed, which is why the construction reparametrises after every replacement — it is restoring the equality between the functional being minimised and the one being estimated.
> - The width is not attained by a single family in general; the whole difficulty is to extract, from a minimising sequence of families, slices that converge to something geodesic.
