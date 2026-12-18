---
id: e2c3afe0bf97
type: definition
---

# Definition — Strictly geodesically convex ball

The property that makes "the minimising geodesic between these two points" a well-defined object, and one that depends continuously on the two points. Every replacement step of the shortening process is an application of it.

## Statement

> [!definition] Strictly geodesically convex ball
> A subset $U$ of a Riemannian manifold is *strictly geodesically convex* if any two points of $U$ are joined by a unique minimising [[def-geodesic|geodesic]] of the ambient manifold, and that geodesic lies in $U$, meeting the boundary of $U$ at most in its endpoints.

## Notes

> [!note]- Notes (click to expand)
> - **Uniqueness is the operative word.** Existence of a minimising geodesic is compactness and needs nothing; it is uniqueness that makes *the* minimising geodesic from $x$ to $y$ a function of the pair $(x,y)$, and smooth dependence on the pair is what makes the replacement map continuous. Without it the construction would not be single-valued, let alone continuous.
> - **A bound on the radius that works.** Balls of radius less than $\min \{\operatorname{inj} M / 2,\ \pi / (2\sqrt{K})\}$ are strictly convex, where $K > 0$ bounds the [[def-sectional-curvature|sectional curvature]] from above — the second term being dropped when the curvature is non-positive. The two terms guard against the two ways convexity fails: the first against geodesics wrapping around, the second against conjugate points inside the ball.
> - The property is not inherited by intersections with arbitrary sets, and it is not implied by convexity of any coordinate picture — it is a statement about the geodesics of the ambient manifold, not about a chart.
