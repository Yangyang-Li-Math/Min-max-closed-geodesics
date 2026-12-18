---
id: e147b7d2c686
type: definition
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Definition — Fermi coordinates along a geodesic

Coordinates in which a chosen geodesic is a straight line and the metric differs from the Euclidean one by a factor that depends only on the distance from it. They are what carries a construction in the plane onto a surface.

## Statement

> [!definition] Fermi coordinates along a geodesic
> Let $M$ be a surface with $\kappa^2 = \max_{p \in M} |K(p)|$ a bound on the [[def-sectional-curvature|sectional curvature]] in absolute value, and let a short [[def-geodesic|geodesic]] segment be given. In Fermi coordinates $(x,y)$ along it — arclength $x$ along the geodesic, signed distance $y$ from it — the segment is $\{y = 0\}$ and, for a short enough segment,
>
> ![[eq-fermi-metric-comparison]]

## Notes

> [!note]- Notes (click to expand)
> - **The distortion depends on one number: how far the curve strays from the axis.** Both bounds are functions of $y$ alone. So an estimate that controls the height of a curve above the geodesic controls how far the true metric is from the Euclidean one, and the whole transfer of the planar construction reduces to bounding that height.
> - **The bound is two-sided, and needs the absolute value of the curvature**, not an upper bound on it. This is the one place in the argument where a lower bound on curvature is used, and it is why $\kappa^2$ is a bound on $|K|$ rather than on $K$.
> - Both bounds equal $1$ at $y = 0$ and differ from it quadratically, which is the shape the Taylor estimate of the transfer needs.
