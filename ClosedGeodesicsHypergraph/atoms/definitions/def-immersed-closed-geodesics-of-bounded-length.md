---
id: 592e0faeb43f
type: definition
references:
  - "[[ref-birkhoff|Birkhoff, Dynamical systems with two degrees of freedom]]"
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Definition — The immersed closed geodesics of bounded length

The target set: what the shortening process is trying to reach, and the set every distance in the axioms is measured against.

## Statement

> [!definition] The immersed closed geodesics of bounded length
> Let $\Lambda$ be [[def-piecewise-geodesic-curve-space|the space of piecewise geodesic closed curves]] for the integer $L$. Then
> $$
> G \;=\; \{\, \gamma \in \Lambda \;:\; \gamma \text{ is a closed geodesic in } M \,\}
> $$
> is the set of [[def-immersed-closed-curve|immersed]] [[def-closed-geodesic|closed geodesics]] in $M$ of length at most $2\pi L$.

## Notes

> [!note]- Notes (click to expand)
> - **Why the two descriptions agree.** A closed geodesic of length at most $2\pi L$, parametrised at constant speed, is piecewise geodesic with $L$ unnecessary breaks, has every segment of length at most $2\pi$, and has speed at most $L$ — so it lies in $\Lambda$. Conversely a member of $\Lambda$ that is a geodesic has length at most $2\pi L$, since it has $L$ segments each of length at most $2\pi$. The length bound is therefore not an extra hypothesis; it is what membership in $\Lambda$ already forces.
> - **Immersed, not embedded.** Nothing here forbids self-intersections, and that is the honest state of the construction at this stage: the process that produces a member of $G$ is allowed to push one arc of a curve through another. Recovering embeddedness costs a different deformation entirely.
> - $G$ is exactly the fixed-point set of [[def-staggered-geodesic-replacement|the staggered replacement map]] — a curve fixed by both the even and the odd pass has no break and no reparametrisation defect. That identification is what makes the fourth axiom of a [[def-curve-shortening-process|curve shortening process]] a statement about geodesics rather than about fixed points.
