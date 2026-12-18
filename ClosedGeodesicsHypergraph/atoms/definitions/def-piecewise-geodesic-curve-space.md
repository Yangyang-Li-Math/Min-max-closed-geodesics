---
id: dc2ef4a7b23b
type: definition
references:
  - "[[ref-birkhoff|Birkhoff, Dynamical systems with two degrees of freedom]]"
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Definition — The space of piecewise geodesic closed curves

The curves the shortening process acts on. Every constraint here buys the same thing: a space small enough to be compact, and still large enough to contain every closed geodesic the argument wants to find.

## Statement

> [!definition] The space of piecewise geodesic closed curves
> Let $M$ be a Riemannian manifold and fix a positive integer $L$. Let $\Lambda$ be the set of [[def-closed-curve|closed curves]] $\gamma : \mathbf{S}^1 \to M$ that are piecewise [[def-geodesic|geodesic]] with exactly $L$ break points — unnecessary breaks are allowed, so a break point may be one at which $\gamma$ is in fact smooth — subject to
>
> 1. each geodesic segment has length at most $2\pi$;
> 2. $\gamma$ is parametrised by a constant multiple of arclength;
> 3. $|\gamma'| \leq L$.
>
> $\Lambda$ carries the distance and the topology of the $W^{1,2}$ norm on maps $\mathbf{S}^1 \to M$.

## Notes

> [!note]- Notes (click to expand)
> - **Finite-dimensional, and compact.** A curve in $\Lambda$ is determined by its $L$ break points together with the parametrisation, so $\dim \Lambda$ is a function of $L$ and $\dim M$; the length and Lipschitz bounds make the set of admissible break-point tuples closed and bounded. Compactness is the whole reason for discretising — it is unavailable on the full space of $W^{1,2}$ loops, and it is what turns "the length stops dropping" into "the curve stops moving".
> - **Unnecessary breaks are the point of "exactly $L$".** Without them $\Lambda$ would not be closed: a sequence of $L$-broken curves can converge to one with fewer genuine corners. Allowing a break where the curve is smooth makes the count a bookkeeping device rather than a constraint.
> - **A warning about the source's word.** These notes say *piecewise linear* and *the linear map from $x$ to $y$* throughout, meaning in both cases the minimising geodesic — there is no linear structure on $M$ to be had. The condition that segments have length at most $2\pi$, together with strict convexity of balls of radius $4\pi$ in the normalised ambient setting, is what makes that geodesic exist and be unique.
> - Two constants are called $L$ in the sources: the number of breaks and the Lipschitz bound. They are deliberately the same, and nothing depends on their being equal.
