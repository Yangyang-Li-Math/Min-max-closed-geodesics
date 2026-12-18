---
id: c4e89b3c8480
type: definition
---

# Definition — Relative homology and cohomology

Homology of a space measured relative to a subspace, so that what happens inside the subspace is not counted. The counting argument is entirely about a pair, and the subspace is the degenerate curves.

## Statement

> [!definition] Relative homology and cohomology
> For a pair $(X, A)$ with $A \subset X$ and a coefficient group, $H_i(X, A)$ is the homology of the chain complex of $X$ modulo the chains in $A$, and $H^i(X, A)$ the cohomology of its dual. A class of $H_i(X, A)$ is represented by a cycle in $X$ whose boundary lies in $A$; two such represent the same class when they differ by a boundary and by a chain in $A$.

## Notes

> [!note]- Notes (click to expand)
> - **Relative and not absolute, because the interesting cycles are not cycles.** A family of curves running from a point through a great circle to the antipodal point is not closed — it has two ends. It becomes a cycle only once the point curves are quotiented away, which is what taking the pair does.
> - **Coefficients here are always $\mathbb{Z}_2$.** The bundle the argument computes with is non-orientable, so integer coefficients would give a different and smaller answer.
> - **Two notions on one card, deliberately.** `bundle_lint` reports this, and it is right to: most consumers use only the homology. They are kept together because the cohomology here is the dual of the same complex and nothing else — a separate card would say only "the dual of the previous one", which is not a definition anybody would open. The [[def-thom-class|Thom class]] is the one consumer that needs the cohomology, and it names it.
> - The pair in question is $(\Sigma \mathbf{S}^2, \Sigma^0 \mathbf{S}^2)$, or its finite-dimensional model $(\Gamma, \Gamma^0)$; the two have the same relative homology, which is the content of the retraction.
