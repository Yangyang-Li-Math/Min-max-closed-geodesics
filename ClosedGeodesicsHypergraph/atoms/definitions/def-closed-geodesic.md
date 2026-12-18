---
id: ba3d509a280a
type: definition
---

# Definition — Closed geodesic

A geodesic that closes up smoothly. The word "smoothly" is the whole content: a geodesic that merely returns to its starting point is a weaker and much cheaper object.

## Statement

> [!definition] Closed geodesic
> Let $(M, g)$ be a Riemannian manifold. A *closed geodesic* is a [[def-closed-curve|closed curve]] $\gamma : \mathbf{S}^1 \to M$ that is smooth and satisfies the [[def-geodesic|geodesic]] equation $\nabla_{\gamma'} \gamma' = 0$ at every point of $\mathbf{S}^1$. It is *non-trivial* if it is not a constant map.

## Notes

> [!note]- Notes (click to expand)
> - **Stronger than a geodesic loop.** A geodesic segment $\gamma : [0, \ell] \to M$ with $\gamma(0) = \gamma(\ell)$ is a *geodesic loop*; it may arrive with a velocity different from the one it left with, and then it has a corner at that point. A closed geodesic has none: the condition is imposed on the circle, so the velocities match automatically. Geodesic loops are easy to produce and are not what any of this is about.
> - **Non-trivial has to be said.** A constant map satisfies the equation, so "there exists a closed geodesic" is true on every manifold and says nothing.
> - **Multiple covers.** If $\gamma$ is a closed geodesic then so is $t \mapsto \gamma(mt)$ for every integer $m \geq 1$, with $m$ times the length. So the closed geodesics of a surface, counted as maps, are never finite in number when there is one at all, and any statement counting them must be counting something else — distinct images, or [[def-embedded-closed-curve|embedded]] ones.
> - **Immersed for free.** A geodesic has constant speed, so a non-trivial closed geodesic has nowhere-vanishing velocity and is [[def-immersed-closed-curve|immersed]] automatically. Nothing forces it to be embedded, and that gap is what the hard half of the three geodesics argument exists to close.
