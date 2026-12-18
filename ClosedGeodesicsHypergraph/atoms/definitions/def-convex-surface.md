---
id: 03a66e0c0e90
type: definition
---

# Definition — Convex surface

The setting the question was first asked in. It is a hypothesis the answer turns out not to need, and saying exactly what it is makes visible how much was dropped.

## Statement

> [!definition] Convex surface
> A *convex surface* is the boundary $\partial K$ of a compact convex set $K \subset \mathbb{R}^3$ with non-empty interior, assumed smooth, and carrying the Riemannian metric induced from $\mathbb{R}^3$.

## Notes

> [!note]- Notes (click to expand)
> - **A convex surface is a Riemannian two-sphere, and not every Riemannian two-sphere is one.** Smoothness and convexity make $\partial K$ diffeomorphic to $\mathbf{S}^2$ — radial projection from an interior point does it — so the [[def-two-sphere|two-sphere]] statement covers this one. The converse fails twice over: an abstract metric on $\mathbf{S}^2$ need not embed isometrically in $\mathbb{R}^3$ at all, and one that does need not bound a convex body.
> - **Convexity is equivalent to non-negative Gauss curvature here**, for a smooth closed surface in $\mathbb{R}^3$. That is a real restriction, and it is what the original question traded for tractability.
> - **The proof uses none of it.** No step of the argument asks for a curvature sign, for an ambient Euclidean space, or for an embedding. The normalisation the shortening estimates do use — a bound on the second fundamental form of *some* isometric embedding, a lower bound on the injectivity radius — is available on any compact Riemannian surface after rescaling, and is a choice of scale rather than a hypothesis.
> - **The smoothness clause is not free.** The boundary of a general compact convex body is only Lipschitz, and geodesics on it need not be unique or smooth. The question is asked, and answered, for smooth ones.
