---
id: e50b52020de8
type: definition
---

# Definition — Geodesic

A curve that does not turn. The equation says the acceleration has no component the surface could feel, and everything else about geodesics follows from it.

## Statement

> [!definition] Geodesic
> Let $(M, g)$ be a Riemannian manifold with Levi-Civita connection $\nabla$. A smooth curve $\gamma : I \to M$ is a *geodesic* if
> $$
> \nabla_{\gamma'} \gamma' \;=\; 0 .
> $$

## Notes

> [!note]- Notes (click to expand)
> - **Speed is automatic.** Differentiating $\langle \gamma', \gamma' \rangle$ and using the equation gives $\tfrac{d}{dt} |\gamma'|^2 = 0$, so a geodesic has constant speed. This is why the equation is not the same as "locally shortest": the shortest path is a geodesic only once it is parametrised proportionally to arclength, and the parametrisation is part of the condition rather than a normalisation applied afterwards.
> - **Locally shortest, not globally.** Every geodesic minimises length among nearby curves with the same endpoints over short enough intervals, and no further. On a sphere a great-circle arc longer than half the circle is a geodesic and is not shortest.
> - **For a submanifold of Euclidean space the equation reads off the ambient acceleration.** If $M \subset \mathbb{R}^N$ carries the induced metric, then $\gamma$ is a geodesic exactly when $\gamma''$, computed in $\mathbb{R}^N$, is everywhere normal to $M$. That form is what makes the estimates of the shortening argument possible at all: it bounds $|\gamma''|$ by $|\gamma'|^2$ times the size of the second fundamental form, which the ambient normalisation controls.
> - The constant maps satisfy the equation. They are geodesics, trivially, and every existence statement here has to say so and exclude them.
