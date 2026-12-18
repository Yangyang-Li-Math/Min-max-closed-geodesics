---
id: b5ea6b0c34ad
type: definition
---

# Definition — Second fundamental form

How much a submanifold bends inside the space around it. Every estimate in the shortening argument is an application of one consequence: a geodesic of the submanifold accelerates only normally, and by a bounded amount.

## Statement

> [!definition] Second fundamental form
> Let $M \subset \mathbb{R}^N$ be a submanifold with the induced metric, and let $\overline\nabla$ be the flat derivative of $\mathbb{R}^N$. For vector fields $X, Y$ tangent to $M$,
> $$
> A(X, Y) \;=\; \big( \overline\nabla_X Y \big)^\perp ,
> $$
> where $v^\perp$ denotes the component of a vector $v$ normal to $M$. It is symmetric and tensorial. Write $|A_M|$ for its pointwise norm and $\sup_M |A_M|$ for its supremum.

## Notes

> [!note]- Notes (click to expand)
> - **The splitting is the whole use.** For a curve $\gamma$ in $M$, the ambient acceleration splits as $\gamma'' = \nabla_{\gamma'}\gamma' + A(\gamma', \gamma')$. So $\gamma$ is a [[def-geodesic|geodesic]] of $M$ exactly when $\gamma''$ is everywhere normal to $M$, and then
> $$
> |\gamma''| \;=\; |A(\gamma', \gamma')| \;\leq\; |\gamma'|^2 \, \sup_M |A_M| .
> $$
> A geodesic of $M$ is thus a curve of $\mathbb{R}^N$ whose curvature is controlled by its speed and by one number attached to $M$. That is what turns statements about geodesics into integral estimates with explicit constants.
> - **It is extrinsic.** Nothing about $A$ is determined by the metric of $M$ alone; it records the embedding. Two isometric embeddings of the same surface have different second fundamental forms, and rescaling the ambient space rescales $|A|$ — which is why a bound on it is a normalisation rather than a hypothesis.
> - For a surface in $\mathbb{R}^3$ the eigenvalues of $A$ are the principal curvatures, their product is the Gauss curvature and their mean the mean curvature. In this argument only the norm is used, and only through the displayed inequality.
