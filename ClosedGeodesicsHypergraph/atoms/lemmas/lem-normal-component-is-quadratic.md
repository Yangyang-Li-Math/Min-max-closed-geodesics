---
id: 4ef3cf92dbc9
status: proved
type: lemma
references:
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Lemma — The normal component of a chord is quadratic

A submanifold with bounded curvature is flat to first order: the chord between two of its points leaves the tangent plane only by the square of its length. One line of integration, and it is what every estimate comparing a curve with a geodesic rests on.

## Statement

> [!lemma] The normal component of a chord is quadratic
> Let $M \subset \mathbb{R}^N$ be [[def-normalised-isometric-embedding|normalised]]. Then for all $x, y \in M$,
>
> ![[eq-normal-component-quadratic]]
>
> where $v^\perp$ is the component of $v$ normal to $M$ at $y$.

## Proof

> [!note]- Proof (click to expand)
> If $|x - y| \geq 1$ the claim is immediate, since $|(x-y)^\perp| \leq |x-y| \leq |x-y|^2$.
>
> Assume $|x - y| < 1$. The third normalisation condition gives a minimising unit speed [[def-geodesic|geodesic]] $\alpha : [0, \ell] \to M$ from $y$ to $x$ with $\ell = \operatorname{dist}_M(x,y) \leq 2|x-y|$. Let
> $$
> V \;=\; \frac{(x-y)^\perp}{|(x-y)^\perp|}
> $$
> be the unit normal at $y$, so that $\langle \alpha'(0), V \rangle = 0$. Then
> $$
> \begin{aligned}
> |(x-y)^\perp| &= \int_0^\ell \langle \alpha'(s), V \rangle \, ds
>   = \int_0^\ell \left\langle \alpha'(0) + \int_0^s \alpha''(t) \, dt, \; V \right\rangle ds \\
> &\leq \int_0^\ell \int_0^s |\alpha''(t)| \, dt \, ds
>   \;\leq\; \tfrac12 \ell^2 \sup_M |A_M| \;\leq\; \tfrac12 \big( 2|x-y| \big)^2 \cdot \tfrac1{16} ,
> \end{aligned}
> $$
> using that $\alpha$ is a geodesic of unit speed, so $|\alpha''| = |A(\alpha', \alpha')| \leq \sup_M |A_M|$ by the [[def-second-fundamental-form|second fundamental form]] bound. The right-hand side is $|x-y|^2/8$. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **Both normalisation conditions are used, and for different things.** The bound on the [[def-second-fundamental-form|second fundamental form]] controls how fast the geodesic turns away from its initial direction; the comparison between the intrinsic and ambient distances controls how long it has to do so. Neither alone gives the square.
> - **The constant has room in it.** What the proof gives is $|x-y|^2/8$, and what is claimed is $|x-y|^2$. The slack is deliberate: the shape of the bound is what later estimates use, and carrying an eighth through them would buy nothing.
> - The statement is about the *ambient* chord and the *ambient* normal, and is the only place the two geometries are compared directly rather than through an integral.
