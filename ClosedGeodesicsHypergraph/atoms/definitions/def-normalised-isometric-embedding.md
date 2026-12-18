---
id: 28ef21e93f4c
type: definition
references:
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Definition — Normalised isometric embedding

Three bounds on the ambient picture. They read like hypotheses and are not: every compact Riemannian manifold satisfies them after one rescaling, and each constant is the exact value some later estimate needs.

## Statement

> [!definition] Normalised isometric embedding
> A Riemannian manifold $M$, [[def-isometric-embedding|isometrically embedded]] in $\mathbb{R}^N$, is *normalised* if
>
> 1. its [[def-second-fundamental-form|second fundamental form]] satisfies $\sup_M |A_M| \leq 1/16$;
> 2. its [[def-injectivity-radius|injectivity radius]] satisfies $\operatorname{inj} M \geq 8\pi$ and its [[def-sectional-curvature|sectional curvature]] satisfies $K \leq 1/64$;
> 3. for all $x, y \in M$ with $|x - y| \leq 1$, the [[def-riemannian-distance|intrinsic distance]] satisfies $\operatorname{dist}_M(x, y) \leq 2 |x - y|$.

## Notes

> [!note]- Notes (click to expand)
> - **This is a choice of scale, not a restriction on $M$.** Rescaling the metric by $\lambda^2$ multiplies $\operatorname{inj} M$ by $\lambda$ and divides $|A_M|$ by $\lambda$ and $K$ by $\lambda^2$; the third condition compares two distances that scale together, and it holds at small scale on any compact submanifold because the intrinsic and extrinsic distances agree to first order. So every compact Riemannian manifold — isometrically embedded in some $\mathbb{R}^N$, which is always possible — satisfies all three after being scaled up enough. And the conclusion the normalisation is used for, the existence of a closed geodesic, is unchanged by scaling. Nothing is assumed; a representative is chosen.
> - **The constant in the first condition is exactly what one estimate needs.** The key inequality of the shortening argument compares a Lipschitz curve $\sigma_1$ on an interval $I$ with the minimising geodesic $\sigma_2$ having the same endpoints, and the error term it must control is $\kappa = -2\int_I \langle \sigma_1 - \sigma_2, \sigma_2'' \rangle$. Since $\sigma_2''$ is normal with $|\sigma_2''| \leq |\sigma_2'|^2 \sup_M |A_M|$, the error is at most $\tfrac18 |\sigma_2'|^2 \int_I |\sigma_1 - \sigma_2|^2$, and Wirtinger's inequality turns this into
>   $$
>   \frac{\big( |\sigma_2'| \cdot \operatorname{Length}(I) \big)^2}{8\pi^2} \int_I |(\sigma_1 - \sigma_2)'|^2 \;\leq\; \frac{1}{2} \int_I |(\sigma_1 - \sigma_2)'|^2
>   $$
>   precisely because segments are constrained to have length at most $2\pi$. The bound $1/16$ is the value at which the error is at most half the main term. A larger constant would leave the main term uncontrolled; a smaller one would buy nothing.
> - **The two constants in the second condition are chosen to agree.** Balls of radius less than $\min \{\operatorname{inj} M / 2,\ \pi/(2\sqrt{K})\}$ are [[def-strictly-geodesically-convex-ball|strictly geodesically convex]]. Here $\operatorname{inj} M / 2 \geq 4\pi$ and, since $K \leq 1/64$ gives $\sqrt{K} \leq 1/8$, also $\pi/(2\sqrt{K}) \geq 4\pi$. Both bounds land on $4\pi$, and that is why the sources record "every geodesic ball of radius at most $4\pi$ is strictly geodesically convex" as a consequence of this condition rather than as a fourth one.
> - **The sources write $\mathrm{Riem}_M$** for the quantity bounded in the second condition. It is an upper bound on the sectional curvature.
> - **The third condition is the one that mixes the two geometries.** Everything else here is intrinsic or extrinsic separately; this says the two distances are comparable at unit scale, which is what lets an estimate proved with the ambient $|x-y|$ be read as a statement about $M$. It is used exactly once, to bound the length of a minimising geodesic by twice the chord it subtends.
