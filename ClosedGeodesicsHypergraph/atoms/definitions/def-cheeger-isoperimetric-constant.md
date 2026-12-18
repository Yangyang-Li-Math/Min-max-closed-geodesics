---
id: 65f0c843a14e
type: definition
---

# Definition — The isoperimetric constant of a surface

The shortest a curve can be while still cutting the surface into two pieces of comparable size. It is positive, and that positivity is the only reason the min-max value is not zero.

## Statement

> [!definition] The isoperimetric constant of a surface
> For a closed Riemannian surface $(M, g)$, the *isoperimetric constant* is
> $$
> h(M) \;=\; \inf \left\{ \frac{\operatorname{Length}(\partial \Omega)}{\min \{ \operatorname{Area}(\Omega), \operatorname{Area}(M \setminus \Omega) \}} \right\} ,
> $$
> the infimum over open $\Omega \subset M$ with smooth boundary. It is positive for every closed $M$.

## Notes

> [!note]- Notes (click to expand)
> - **Positivity is what is used and it is not obvious.** It says a surface cannot be cut in half along an arbitrarily short curve — false, for instance, for a surface with a long thin neck of vanishing width, which is why compactness of $M$ is needed and why $h$ depends on the metric.
> - **It enters at exactly one point**: a degree one family of curves must pass through one that separates the surface into two pieces of equal area, and this bounds that curve's [[def-length-of-a-curve|length]] from below. Everything downstream sees only the resulting positive number.
