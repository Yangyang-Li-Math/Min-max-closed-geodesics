---
id: b64c014ddcd2
status: proved
type: theorem
references:
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Theorem — Almost maximal slices are almost critical

The output of the whole construction: a minimising sequence of families whose nearly-longest curves are nearly geodesics, uniformly. Extracting a geodesic from it is then compactness and nothing else.

## Statement

> [!theorem] Almost maximal slices are almost critical
> Let $W$ be the [[def-width|width]] of a class of [[def-sweepout|sweepouts]] of a Riemannian [[def-two-sphere|two-sphere]], let $\sigma^j$ be sweepouts in the class with $\max_t E(\sigma^j(\cdot,t)) < W + 1/j$ whose slices lie in [[def-piecewise-geodesic-curve-space|the curve space]], and set $\gamma^j = \Psi(\sigma^j)$ for a [[def-curve-shortening-process|curve shortening process]] $\Psi$. Then $\gamma^j$ is a [[def-tight-sweepout-sequence|tight sequence of sweepouts]].

## Proof

> [!note]- Proof (click to expand)
> Let $\epsilon > 0$ and take $\delta$ from [[lem-almost-critical-under-a-small-length-loss|the tightening lemma]]. Let $j > 1/\delta$ and suppose a slice satisfies $\operatorname{Length}^2(\gamma^j(\cdot,t_0)) > 2\pi(W - \delta)$. Since $\Psi$ does not increase length and $\sigma^j$ has maximal energy below $W + 1/j < W + \delta$,
> $$
> 2\pi(W - \delta) \;<\; \operatorname{Length}^2(\gamma^j(\cdot,t_0)) \;\leq\; \operatorname{Length}^2(\sigma^j(\cdot,t_0)) \;<\; 2\pi(W + \delta) ,
> $$
> the outer inequalities using [[lem-length-squared-at-most-two-pi-energy|the exchange inequality]], which is an equality on the constant speed slices of the curve space. As $\gamma^j(\cdot,t_0) = \Psi(\sigma^j(\cdot,t_0))$, the tightening lemma gives $\operatorname{dist}(\gamma^j(\cdot,t_0), G) < \epsilon$, which is tightness. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **That the $\sigma^j$ exist with slices in the curve space is a separate step**, and it is where [[lem-replacement-preserves-the-homotopy-class|the homotopy lemma]] is used: replacing each slice by a piecewise geodesic one, and reparametrising, must return a family in the same class, or the width being compared against is a different number.
> - **The theorem produces no geodesic by itself.** It produces a sequence of families with a uniform property. The geodesic comes from letting $j \to \infty$ and using compactness of the curve space — which is available only because the space was discretised in the first place.
