---
id: 9b0321324418
type: definition
references:
  - "[[ref-birkhoff|Birkhoff, Dynamical systems with two degrees of freedom]]"
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Definition — Sweepout

A one-parameter family of closed curves that starts at a point, ends at a point, and covers the surface on the way. It is the object min-max minimises over, and its two degenerate ends are what make it carry topology.

## Statement

> [!definition] Sweepout
> Let $M$ be a Riemannian [[def-two-sphere|two-sphere]]. A *sweepout* is a continuous map
> $$
> \sigma : \mathbf{S}^1 \times [0, 1] \longrightarrow M
> $$
> such that
>
> 1. $\sigma(\cdot, t)$ lies in $W^{1,2}$ for each $t$;
> 2. $t \mapsto \sigma(\cdot, t)$ is continuous from $[0,1]$ to $W^{1,2}$;
> 3. $\sigma$ maps $\mathbf{S}^1 \times \{0\}$ and $\mathbf{S}^1 \times \{1\}$ to points.
>
> The set of sweepouts is written $\Omega$.

## Notes

> [!note]- Notes (click to expand)
> - **Two continuities, and they are different.** Condition 1 asks each slice to be a $W^{1,2}$ curve; condition 2 asks the family to move continuously *in that norm*, not merely pointwise. The second is the one that is delicate to preserve: applying a replacement map slice by slice gives a family whose continuity in $t$ has to be proved, and it is proved from the continuity of the map on a single curve.
> - **The degenerate ends are the whole point.** Collapsing both ends to points makes a sweepout a loop in the space of curves based at the constant maps, so sweepouts have homotopy classes, and a class can be nontrivial. Without them there would be nothing to minimise over but a single family, and no reason for the minimum to be positive.
> - The same ends are where every construction has to be checked twice. A reparametrisation of a slice of length zero is not defined, so a homotopy written through reparametrisations must be written so as to survive at $t = 0$ and $t = 1$ anyway.
> - Nothing here requires slices to be embedded, or even immersed. A sweepout of embedded curves is a strictly stronger object, and it is what the three geodesics argument eventually needs.
