---
id: d7eb7bcd5871
type: definition
references:
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Definition — Tight sequence of sweepouts

A minimising sequence of families whose nearly-longest slices are nearly geodesics, uniformly. Producing one is the entire output of the curve shortening construction.

## Statement

> [!definition] Tight sequence of sweepouts
> Let $W$ be the [[def-width|width]] of a class of [[def-sweepout|sweepouts]] and let $G$ be the [[def-immersed-closed-geodesics-of-bounded-length|immersed closed geodesics]] of the curve space. A sequence $\gamma^j$ of sweepouts in the class is *tight* if for every $\epsilon > 0$ there is $\delta > 0$ such that, whenever $j > 1/\delta$ and a slice satisfies
> $$
> \operatorname{Length}^2(\gamma^j(\cdot, t_0)) > 2\pi (W - \delta) ,
> $$
> that slice satisfies $\operatorname{dist}(\gamma^j(\cdot, t_0), G) < \epsilon$.

## Notes

> [!note]- Notes (click to expand)
> - **This card supplies a definition the sources use without stating.** They write that a particular sequence of sweepouts "is tight" and then prove exactly the property above of it. Naming the property is what lets the existence argument be read as two independent halves — construct a tight sequence, then extract a geodesic from one — instead of as one computation.
> - **Uniformity in both variables is what is being asserted.** The $\delta$ does not depend on which slice, and the threshold on $j$ is a function of $\delta$ alone. Without that, a sequence could have almost-maximal slices drifting away from $G$ at a rate that outruns the improvement in the family.
> - **Why almost-maximal and not maximal.** The maximum need not be attained by any single family, and even where it is, the maximising slice need not vary continuously along a minimising sequence. Tightness quantifies over every slice that is nearly worst, which is a condition a sequence can actually be shown to satisfy.
> - The condition is stated with $\operatorname{Length}^2$ against $2\pi W$ rather than with energy against $W$, because the slices of these families are parametrised at constant speed, where the Cauchy–Schwarz inequality between the two is an equality.
