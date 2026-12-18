---
id: b712e015c487
type: definition
---

# Definition — Injectivity radius

The scale below which the manifold still looks like its tangent space. It is the number that says how large a region may be treated as a single coordinate chart, uniformly.

## Statement

> [!definition] Injectivity radius
> Let $(M, g)$ be a Riemannian manifold. For $p \in M$, the *injectivity radius at $p$* is
> $$
> \operatorname{inj}(p) \;=\; \sup \{\, r > 0 \;:\; \exp_p \text{ is a diffeomorphism on the ball of radius } r \text{ in } T_p M \,\} ,
> $$
> and the *injectivity radius of $M$* is $\operatorname{inj} M = \inf_{p \in M} \operatorname{inj}(p)$.

## Notes

> [!note]- Notes (click to expand)
> - **A lower bound is a uniform statement.** What the argument needs is not that each point has some radius, but that one radius works at every point at once — otherwise the estimates would degrade along a sequence of base points and no compactness argument would survive. On a compact manifold the infimum is attained and positive, so the bound exists; making it a specific number is a matter of scale.
> - **Two ways it can be small**, and both are geometric: a short closed geodesic through $p$, or a point conjugate to $p$ nearby. The first is a global failure of injectivity, the second an infinitesimal one, and a lower bound rules out both.
> - **Scaling.** Multiplying the metric by $\lambda^2$ multiplies $\operatorname{inj} M$ by $\lambda$. So a lower bound of any prescribed size is free on a compact manifold, at the price of shrinking the curvature bounds — which happens to be the direction the normalisation wants them to move anyway.
