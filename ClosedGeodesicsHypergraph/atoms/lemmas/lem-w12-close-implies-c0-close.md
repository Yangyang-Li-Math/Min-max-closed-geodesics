---
id: 0c546b0b2863
status: proved
type: lemma
references:
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Lemma — Curves close in the Sobolev norm are uniformly close

The bridge between the norm the construction measures in and the topology the geometry is visible in. Everything asserted to "depend continuously on the curve" is an application of it.

## Statement

> [!lemma] Curves close in the Sobolev norm are uniformly close
> For every $h \in W^{1,2}(\mathbf{S}^1, \mathbb{R}^N)$,
> $$
> \sup_{\mathbf{S}^1} |h| \;\leq\; 2\sqrt{\pi} \; \|h\|_{W^{1,2}} .
> $$
> In particular, applying this to $h = f - g$, two curves close in the [[def-sobolev-space-of-curves|Sobolev norm]] are uniformly close.

## Proof

> [!note]- Proof (click to expand)
> Since $\mathbf{S}^1$ has measure $2\pi$, there is a point $x_0$ at which $|h(x_0)|^2$ is at most the average of $|h|^2$, so
> $$
> |h(x_0)| \;\leq\; (2\pi)^{-1/2} \, \|h\|_{L^2} .
> $$
> For any $x$, the arc from $x_0$ to $x$ has length at most $2\pi$, so [[lem-morrey-embedding|Morrey's inequality]] gives $|h(x) - h(x_0)|^2 \leq 2\pi \|h'\|_{L^2}^2$. Adding,
> $$
> |h(x)| \;\leq\; (2\pi)^{-1/2} \|h\|_{L^2} + (2\pi)^{1/2} \|h'\|_{L^2} \;\leq\; (2\pi)^{1/2} \big( \|h\|_{L^2} + \|h'\|_{L^2} \big) ,
> $$
> and $\|h\|_{L^2} + \|h'\|_{L^2} \leq \sqrt2 \, \|h\|_{W^{1,2}}$ by Cauchy–Schwarz on two terms. The constant is $(2\pi)^{1/2} \sqrt2 = 2\sqrt\pi$. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **The sources state this as an immediate consequence of Morrey's inequality**, by applying it to $f - g$. That is one step short: Morrey bounds the *oscillation* of $f-g$ and not its size, so a difference could oscillate arbitrarily little while being uniformly far from zero. The missing ingredient is the $\int |h|^2$ term of the [[def-sobolev-space-of-curves|Sobolev norm]], which pins the curve down at one point; the proof above is Morrey plus that.
> - **This is what "depends continuously on the curve" means everywhere in the construction.** The break points of a piecewise geodesic curve, the minimising geodesics between them, the speeds of the reparametrisations: each is continuous in the uniform topology for elementary reasons, and this lemma is what upgrades that to continuity in the norm the argument actually measures in.
