---
id: ceccae19c9c0
type: definition
---

# Definition — The two-sphere

The surface the theorem is about. What is fixed is its topology; what varies, over the whole statement, is the metric.

## Statement

> [!definition] The two-sphere
> $$
> \mathbf{S}^2 \;=\; \{\, x \in \mathbb{R}^3 \;:\; |x| = 1 \,\}
> $$
> with its standard smooth structure. A surface is *a two-sphere* if it is diffeomorphic to $\mathbf{S}^2$.
>
> A *Riemannian two-sphere* is a pair $(M, g)$ with $M$ a two-sphere and $g$ an arbitrary Riemannian metric on it. No relation between $g$ and the round metric is assumed, and none between $M$ and any embedding of it in $\mathbb{R}^3$.

## Notes

> [!note]- Notes (click to expand)
> - **Topological, smooth, and Riemannian are three different things here, and only the first two coincide.** In dimension two every topological manifold carries a smooth structure and it is unique up to diffeomorphism, so *topological two-sphere* and *diffeomorphic to $\mathbf{S}^2$* say the same thing — which is why the sources use the two phrasings interchangeably. The metric is a different matter entirely, and it is what the quantifier in the theorem ranges over.
> - **This is where the topology enters the argument, and it enters twice.** Once to make the width of a degree-one family of curves positive, which is what stops the min-max value from being zero; and once to identify the space of unparameterized embedded closed curves with a disc bundle over the real projective plane, which is what produces three critical levels rather than one. Nothing between those two points uses the topology at all.
> - **Not a convex surface.** A [[def-convex-surface|convex surface]] in $\mathbb{R}^3$ is a two-sphere carrying the induced metric, so the theorem covers the conjecture; the converse fails, and the metrics the theorem admits are not embeddable in $\mathbb{R}^3$ in general.
