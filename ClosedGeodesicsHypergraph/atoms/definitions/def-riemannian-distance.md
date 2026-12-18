---
id: fcfd4a7fe573
type: definition
---

# Definition — Riemannian distance

Distance measured inside the manifold, along paths that stay in it. It is the only distance the manifold has of its own, and the whole point of the third normalisation condition is to compare it with one it does not.

## Statement

> [!definition] Riemannian distance
> Let $(M, g)$ be a connected Riemannian manifold. For $x, y \in M$,
> $$
> \operatorname{dist}_M(x, y) \;=\; \inf \big\{\, \operatorname{Length}(\alpha) \;:\; \alpha \text{ a piecewise smooth path in } M \text{ from } x \text{ to } y \,\big\} .
> $$

## Notes

> [!note]- Notes (click to expand)
> - **It is a metric, and it induces the manifold topology.** Symmetry and the triangle inequality are immediate from concatenating and reversing paths; that $\operatorname{dist}_M(x,y) = 0$ forces $x = y$ is the only point needing an argument, and it is local.
> - **On a compact manifold the infimum is attained**, by a [[def-geodesic|geodesic]], and the geodesic is unique when the two points are close enough — close enough being what a [[def-strictly-geodesically-convex-ball|strictly geodesically convex ball]] makes precise. The whole shortening construction is an iterated application of that: *the* minimising geodesic between two nearby points is a well-defined, continuously varying object.
> - **Intrinsic.** It depends on $g$ alone, so any two [[def-isometric-embedding|isometric embeddings]] of the same manifold give the same $\operatorname{dist}_M$ while giving different ambient distances. That is exactly the asymmetry the third normalisation condition has to fix by hand.
> - Not to be confused with the $W^{1,2}$ distance between two *curves*, which the shortening axioms measure in and which this network also writes $\operatorname{dist}$. The arguments are points of $M$ in one case and curves in the other.
