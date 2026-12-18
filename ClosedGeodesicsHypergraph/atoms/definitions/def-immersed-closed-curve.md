---
id: 9b3a59d62db4
type: definition
---

# Definition — Immersed closed curve

Injectivity is asked of the derivative, not of the curve. The distinction is the one the whole argument turns on: the cheap construction yields an immersed geodesic, and every difficulty afterwards is about ruling out the self-intersections that word permits.

## Statement

> [!definition] Immersed closed curve
> Let $M$ be a smooth manifold. A [[def-closed-curve|closed curve]] $\gamma : \mathbf{S}^1 \to M$ is *immersed* if it is continuously differentiable and its differential is injective at every point — equivalently, if
> $$
> \gamma'(t) \neq 0 \qquad \text{for every } t \in \mathbf{S}^1 .
> $$
> An immersed closed curve may meet itself, and may run over the same image more than once.

## Notes

> [!note]- Notes (click to expand)
> - **A curve is a map, not a subset.** Being immersed is a property of the parametrisation. Two maps with the same image can differ in it, and the next note is exactly that situation.
> - **For a geodesic the word is nearly free.** A geodesic has $|\gamma'|$ constant, so it either vanishes identically — and the curve is a point — or vanishes nowhere. A non-constant closed geodesic is therefore immersed automatically. The word is not doing work in the hypothesis; it is doing work in the *conclusion*, where it marks what is not being claimed.
> - **Multiple covers are immersed.** If $c$ is an injective closed geodesic, then $t \mapsto c(mt)$ is again a closed geodesic, and again immersed, for every $m \geq 1$. So an existence statement that produces an immersed closed geodesic has produced possibly nothing new — it may have handed back the $m$-fold cover of a geodesic already in hand. Excluding $m \geq 2$ from a limit is a separate argument, and on an orientable surface it is a topological one: an embedded curve in an annulus has winding number $0$ or $\pm 1$ about the core, so it cannot approximate a cover of higher multiplicity.
> - **What the stronger word would say.** A closed curve is *embedded* when it is injective as well as immersed; the circle being compact, an injective continuous map onto its image is then a homeomorphism onto it, so no third condition is needed. That is the property [[def-staggered-geodesic-replacement|staggered geodesic replacement]] destroys — it lays a minimising geodesic across whatever else the curve was doing there — and the property the refinement of it is built to preserve.
> - **Not every curve in the space is immersed.** A member of [[def-piecewise-geodesic-curve-space|the space of piecewise geodesic closed curves]] has no tangent at a genuine break point, so it is not immersed there. The word appears in this network only where the geodesic subset does, which is the subset on which it is meaningful.
