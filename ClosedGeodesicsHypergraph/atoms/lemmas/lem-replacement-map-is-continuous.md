---
id: 7c15c1a30520
status: proved
type: lemma
references:
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Lemma — The replacement map is continuous

The second axiom, and the only one whose proof is about the reparametrisation rather than about the geodesics. Its difficulty is that the intervals on which the reparametrised curve is straight move with the curve.

## Statement

> [!lemma] The replacement map is continuous
> Let $\gamma : \mathbf{S}^1 \to M$ be a [[def-sobolev-space-of-curves|Sobolev]] map with [[def-energy-of-a-curve|energy]] at most $L$. Then the map sending $\gamma$ to $\tilde\gamma_e$ — the result of the first two steps of [[def-staggered-geodesic-replacement|staggered geodesic replacement]] — is continuous from $W^{1,2}$ to [[def-piecewise-geodesic-curve-space|the curve space]] in the $W^{1,2}$ norm.

## Proof

> [!note]- Proof (click to expand)
> The energy bound and [[lem-morrey-embedding|Morrey's inequality]] give $\operatorname{dist}_M(\gamma(x_{2j}), \gamma(x_{2j+2})) \leq 2\pi$ for every $j$, so each replacement is by a minimising geodesic inside a [[def-strictly-geodesically-convex-ball|strictly geodesically convex]] ball and is therefore well defined.
>
> 1. **The sample points move continuously.** By [[lem-w12-close-implies-c0-close|uniform closeness]], curves close in $W^{1,2}$ are close in $C^0$, so $\gamma_e(x_{2j}) = \gamma(x_{2j})$ depends continuously on $\gamma$.
> 2. **The geodesic between them moves continuously.** On the set of pairs at distance at most $4\pi$, the minimising geodesic joining them depends continuously on the pair and has $|\partial_t| \leq 4\pi$ and $|\partial_t^2| \leq \pi^2$. With step 1 this makes $\gamma \mapsto \gamma_e$ continuous, and $C^1$-close on each interval.
> 3. **The reparametrisation is the delicate half.** Write $a_j^i$ for the distance from $\gamma^i(x_{2j})$ to $\gamma^i(x_{2j+2})$ and $S^i = \tfrac1{2\pi} \sum_j a_j^i$ for the speed of $\tilde\gamma_e^i$; both are continuous in $\gamma^i$ by step 1. The curve $\tilde\gamma_e^i$ is straight on intervals $I_j^i$ whose endpoints are the partial sums of the $a_\ell^i / S^i$, so the intervals themselves move with the curve. Set $I_j = I_j^1 \cap I_j^2$; the complement of their union has small measure, and on it the crude bound $|(\tilde\gamma_e^i)'| \leq L$ makes the contribution small.
> 4. **Two regimes on the remaining intervals.** If $a_j^1 < \epsilon$ then $a_j^2 < 2\epsilon$ by continuity, and the whole contribution of $I_j$ is at most $2L(a_j^1 + a_j^2) \leq 6\epsilon L$; summing over at most $L$ of them contributes at most $6\epsilon L^2$. If instead $a_j^1 \geq \epsilon$, then $\tilde\gamma_e^i$ restricted to $I_j$ is $\gamma_e^i \circ P_j^i$ with $|(P_j^i)'| = 2\pi S^i / (L a_j^i)$ bounded away from zero, and since the $\gamma_e^i$ are $C^2$ bounded and $C^1$ close on $[x_{2j}, x_{2j+2}]$, that contribution is small too.
> 5. **Wirtinger converts derivatives into distance.** The reparametrisation fixes $x_0 = x_{2L}$, so $\tilde\gamma_e^1 - \tilde\gamma_e^2$ may be compared with its value there and [[lem-wirtinger-inequality|Wirtinger's inequality]] turns the bound on $\int |(\tilde\gamma_e^1 - \tilde\gamma_e^2)'|^2$ into a bound on the $W^{1,2}$ distance. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **Why the two regimes.** A short segment cannot be compared with its counterpart, because the reparametrisation on it is a division by something near zero; a long one can. The split at $\epsilon$ is not a technicality — it is the only way to get a bound that does not degenerate as a segment collapses, and segments do collapse, since nothing prevents two consecutive sample points from coinciding.
> - **The fixed point is load-bearing.** Step 5 needs $\tilde\gamma_e^1 - \tilde\gamma_e^2$ to vanish somewhere, and the reparametrisations supply that by fixing $x_0$. Choosing them to fix a point is a decision made in the construction, not an accident.
