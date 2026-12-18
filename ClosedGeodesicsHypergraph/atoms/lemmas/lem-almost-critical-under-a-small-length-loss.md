---
id: 314cb943b087
status: proved
type: lemma
references:
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Lemma — A curve that barely shortens is near a geodesic

The triangle inequality between the two axioms that pull against each other. It is the whole content of the tightening step, and it is three lines.

## Statement

> [!lemma] A curve that barely shortens is near a geodesic
> Let $\Psi$ be a [[def-curve-shortening-process|curve shortening process]] and let $G$ be [[def-immersed-closed-geodesics-of-bounded-length|the geodesics of the curve space]]. Given $W \geq 0$ and $\epsilon > 0$ there is $\delta > 0$ such that if $\gamma$ lies in [[def-piecewise-geodesic-curve-space|the curve space]] and
> $$
> 2\pi(W - \delta) \;<\; \operatorname{Length}^2(\Psi(\gamma)) \;\leq\; \operatorname{Length}^2(\gamma) \;<\; 2\pi(W + \delta) ,
> $$
> then $\operatorname{dist}(\Psi(\gamma), G) < \epsilon$.

## Proof

> [!note]- Proof (click to expand)
> If $W \leq \epsilon^2/6$ the curve is short and [[lem-wirtinger-inequality|Wirtinger's inequality]] gives the conclusion directly, with $\delta = \epsilon^2/6$.
>
> Assume $W > \epsilon^2/6$ and split by the triangle inequality:
> $$
> \operatorname{dist}(\Psi(\gamma), G) \;\leq\; \operatorname{dist}(\Psi(\gamma), \gamma) + \operatorname{dist}(\gamma, G) .
> $$
> The hypothesis says $\Psi$ shortens $\gamma$ by less than $2\delta$. The fourth axiom, read backwards, therefore bounds $\operatorname{dist}(\gamma, G)$ by $\epsilon/2$ once $\delta$ is small enough. The third axiom bounds $\operatorname{dist}(\Psi(\gamma), \gamma)$ by a function of the fractional length drop, which the hypothesis makes small, so it too is below $\epsilon/2$ for small $\delta$. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **This is the only place both of the last two axioms are used at once**, and it is why they are stated together. Axiom 4 alone would place $\gamma$ near the geodesics and say nothing about $\Psi(\gamma)$; axiom 3 alone would say $\Psi$ moved little and nothing about where. The conclusion is about $\Psi(\gamma)$, which is the curve the construction hands on.
> - **The degenerate case is not a technicality.** For small $W$ the geodesics near the curve may be the constant maps, and the fourth axiom carries no information; Wirtinger covers that range separately. The threshold $\epsilon^2/6$ is where the two arguments meet.
