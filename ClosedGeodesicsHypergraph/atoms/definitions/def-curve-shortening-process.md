---
id: 58d0b69d19f7
type: definition
references:
  - "[[ref-birkhoff|Birkhoff, Dynamical systems with two degrees of freedom]]"
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Definition — Curve shortening process

Four axioms, not a construction. Anything satisfying them drives the min-max argument, and the argument never opens up what the map actually does.

## Statement

> [!definition] Curve shortening process
> Let $\Lambda$ be [[def-piecewise-geodesic-curve-space|the space of piecewise geodesic closed curves]] and let $G \subset \Lambda$ be its [[def-immersed-closed-geodesics-of-bounded-length|immersed closed geodesics]]. A *curve shortening process* is a map $\Psi : \Lambda \to \Lambda$ such that
>
> 1. $\Psi(\gamma)$ is homotopic to $\gamma$, and $\operatorname{Length}(\Psi(\gamma)) \leq \operatorname{Length}(\gamma)$;
> 2. $\Psi(\gamma)$ depends continuously on $\gamma$;
> 3. there is a continuous $\phi : [0, \infty) \to [0, \infty)$ with $\phi(0) = 0$ such that
>    $$
>    \operatorname{dist}^2(\gamma, \Psi(\gamma)) \;\leq\; \phi\!\left( \frac{\operatorname{Length}^2(\gamma) - \operatorname{Length}^2(\Psi(\gamma))}{\operatorname{Length}^2(\Psi(\gamma))} \right) ;
>    $$
> 4. for every $\epsilon > 0$ there is $\delta > 0$ such that $\operatorname{dist}(\gamma, G) \geq \epsilon$ implies $\operatorname{Length}(\Psi(\gamma)) \leq \operatorname{Length}(\gamma) - \delta$.

## Notes

> [!note]- Notes (click to expand)
> - **Axioms 3 and 4 pull against each other on purpose.** Axiom 4 says the map cannot stall: every curve that is not already near a geodesic is moved, by a definite amount, uniformly. Axiom 3 says it cannot run away: no curve is moved further than the length it gives up. Together they say that a sequence along which the length is nearly stationary is itself nearly stationary — which is how an almost-maximal slice of a sweepout is forced to be almost a geodesic, and it is the only way the two axioms are ever used.
> - **The distance is the $W^{1,2}$ one.** Both axioms 3 and 4 measure in the norm $\Lambda$ carries, and axiom 3 would be false in $C^0$: two curves can be uniformly close with very different derivatives, and the energy gap sees the derivatives.
> - **Length here, energy later.** The axioms are stated in length while the min-max runs on energy. On $\Lambda$ the two are interchangeable, because every member is parametrised at constant speed and there the Cauchy–Schwarz inequality between them is an equality.
> - The denominator in axiom 3 is the *fractional* drop in squared length, not the absolute one — so the bound is scale-invariant, and a long curve is allowed to move further than a short one for the same relative gain.
