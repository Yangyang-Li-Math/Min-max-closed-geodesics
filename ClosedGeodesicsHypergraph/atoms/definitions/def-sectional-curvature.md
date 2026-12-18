---
id: 53530e4df07a
type: definition
---

# Definition — Sectional curvature

The curvature of the two-dimensional slices of a manifold. On a surface there is only one slice, so it is a single function — and it enters this argument at exactly two points, never through its sign.

## Statement

> [!definition] Sectional curvature
> Let $(M, g)$ be a Riemannian manifold with curvature tensor $R$. For $p \in M$ and a two-dimensional subspace of $T_p M$ spanned by linearly independent $u, v$, the *sectional curvature* of that plane is
> $$
> K(u, v) \;=\; \frac{\langle R(u, v)v, \, u \rangle}{|u|^2 |v|^2 - \langle u, v \rangle^2} ,
> $$
> which depends on the plane and not on the basis chosen for it. The inequality $K \leq c$ means that every plane at every point of $M$ satisfies it.

## Notes

> [!note]- Notes (click to expand)
> - **On a surface it is one function.** The tangent space is two-dimensional, so there is a single plane at each point and $K$ is a function on $M$ — the Gauss curvature. Everything in this network is about surfaces, so *sectional curvature* and *Gauss curvature* are the same number here, and the two words are used interchangeably by the sources.
> - **One letter, three notations in the literature.** The normalisation condition is written $\mathrm{Riem}_M \leq 1/64$ in the sources, which is an upper bound on the sectional curvature despite using the curvature tensor's name; the comparison in Fermi coordinates later writes $\kappa^2 = \max_{p \in M} |K(p)|$, a bound on the *absolute value*, which is a different and stronger thing. This network writes $K$ for the sectional curvature throughout, and records the substitutions here.
> - **Where it is used, and it is only twice.** As an upper bound, to force geodesic balls of a definite radius to be [[def-strictly-geodesically-convex-ball|strictly geodesically convex]], which is what makes "the minimising geodesic between these two points" well defined; and as a two-sided bound, to compare the metric in Fermi coordinates along a geodesic with the Euclidean one, which is what carries a planar deformation onto a surface. No step of the argument uses a curvature sign.
> - **It scales the other way from length.** Multiplying the metric by $\lambda^2$ divides $K$ by $\lambda^2$. Together with the scaling of the [[def-injectivity-radius|injectivity radius]] and of the [[def-second-fundamental-form|second fundamental form]], this is why scaling a compact manifold up makes all three conditions of [[def-normalised-isometric-embedding|the normalisation]] hold at once: every one of them asks for the manifold to be *less* curved and *larger*, and scaling up does both.
