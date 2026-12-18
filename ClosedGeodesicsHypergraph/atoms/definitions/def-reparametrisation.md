---
id: 639479e8b87f
type: definition
---

# Definition — Reparametrisation and constant speed

Running along the same curve at a different rate. Everything in the construction that looks like bookkeeping is really an estimate on how far a reparametrisation is from the identity.

## Statement

> [!definition] Reparametrisation and constant speed
> A *reparametrisation* of a [[def-closed-curve|closed curve]] $\sigma : \mathbf{S}^1 \to M$ is a curve $\sigma \circ P$, where $P : \mathbf{S}^1 \to \mathbf{S}^1$ is a monotone piecewise continuously differentiable bijection.
>
> A curve has *constant speed*, or is *parametrised proportionally to arclength*, if $|\sigma'|$ is almost everywhere equal to a constant — necessarily $\operatorname{Length}(\sigma)/(2\pi)$.

## Notes

> [!note]- Notes (click to expand)
> - **The two functionals split on this.** [[def-length-of-a-curve|Length]] is unchanged by a reparametrisation; [[def-energy-of-a-curve|energy]] is not, and is minimised over them exactly at constant speed.
> - **Every step of the shortening construction ends with one.** Replacing arcs by geodesics destroys constant speed, and the reparametrisation restores it — not for tidiness, but because it is what restores the equality between length and energy that the next estimate is written against.
> - **The reparametrisation is where half the analysis lives.** Writing the curve before the reparametrisation as $\tilde\sigma \circ P$, the whole question of how far the step moved the curve becomes the question of how far $P$ is from the identity, measured by $\int_{\mathbf{S}^1} (P' - 1)^2$. Fixing one point of the circle under $P$ is what allows Wirtinger's inequality to convert that into a bound on the curve.
