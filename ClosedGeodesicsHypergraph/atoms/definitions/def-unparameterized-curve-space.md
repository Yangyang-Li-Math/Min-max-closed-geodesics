---
id: 09e91d1f49e1
type: definition
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Definition — The space of unparameterized curves

Quotient out everything that is not geometry. A geodesic and its reparametrisations are one geodesic, and counting critical points upstairs would count each of them infinitely often.

## Statement

> [!definition] The space of unparameterized curves
> Let $\Lambda M$ be the space of piecewise $C^1$ [[def-embedded-closed-curve|embedded]] [[def-closed-curve|closed curves]] in $M$. The circle acts on it by shifting the parameter and $\mathbb{Z}_2$ by reversing the orientation, together an action of $O(2)$, and the [[def-energy-of-a-curve|energy]] is invariant under it. Write
> $$
> \Sigma M \;=\; \Lambda M / O(2)
> $$
> for the quotient, the space of unparameterized, unoriented embedded closed curves, and $\Sigma^l M$ for the sublevel set where the energy is at most $l$.

## Notes

> [!note]- Notes (click to expand)
> - **Both halves of $O(2)$ are quotiented for the same reason.** A shift of the parameter and a reversal of the orientation both leave the image and the energy unchanged, so both would multiply every critical point into a circle or a pair. What remains is the curve as a subset, which is what the theorem counts.
> - **The energy descends because it is invariant; the parametrisation does not survive.** So a point of $\Sigma M$ has no speed, and statements about constant speed must be made upstairs and then checked to be invariant. That is a real constraint on how the deformation is described here.
> - **The point curves survive the quotient** as a subspace $\Sigma^0 M$, and the topological argument is about the pair, not about the space alone.
