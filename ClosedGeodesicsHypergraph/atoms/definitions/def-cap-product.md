---
id: 7ffd9a04e284
type: definition
---

# Definition — Cap product

The pairing that lets a cohomology class cut a homology class down by its degree. Used here for one purpose: to extract a lower class from a cycle, supported inside it.

## Statement

> [!definition] Cap product
> For a pair $(X, A)$ and coefficients in a ring, the *cap product* is the bilinear map
> $$
> \frown \;:\; H^k(X, A) \otimes H_n(X, A) \longrightarrow H_{n-k}(X, A) ,
> $$
> written $\tau \cap v$. It is natural: for a map $F$, $\; F_*(F^*\tau \cap v) = \tau \cap F_*v$.

## Notes

> [!note]- Notes (click to expand)
> - **The support is what the argument uses, not the algebra.** A cycle representing $\tau \cap v$ can be taken inside the support of a cycle representing $v$. So if $v$ has been pushed into a region, so has $\tau \cap v$ — and if $\tau$ vanishes on part of that region, that part contributes nothing.
> - **Naturality is what lets a deformation be applied first and the cap taken afterwards.** Without it, capping and deforming would not commute and the separation argument would not close.
> - Degree drops by the degree of the cohomology class; here $\tau$ has degree one, so the ladder of three classes steps down one at a time.
