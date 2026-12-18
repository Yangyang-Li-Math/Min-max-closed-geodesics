---
id: 05e33c987207
type: definition
---

# Definition — Normal bundle and tubular neighbourhood

A thin collar around a submanifold, and the bundle whose twisting decides what shape the collar is. For a closed curve on a surface there are exactly two possibilities, and they give the two cases of the limit theorem.

## Statement

> [!definition] Normal bundle and tubular neighbourhood
> For a submanifold $S \subset M$, the *normal bundle* is the quotient of $TM|_S$ by $TS$. A *tubular neighbourhood* of $S$ is a neighbourhood diffeomorphic to a neighbourhood of the zero section of that bundle, carrying $S$ to the zero section; one exists for every closed submanifold.
>
> For a [[def-embedded-closed-curve|embedded]] [[def-closed-curve|closed curve]] in a surface the normal bundle has rank one, so it is either trivial — and a tubular neighbourhood is an annulus $\mathbf{S}^1 \times (-\epsilon, \epsilon)$ — or the Möbius bundle, and a tubular neighbourhood is a Möbius band.

## Notes

```geometry
id: mobius
src: assets/mobius-neighbourhood.svg
title: The Mobius case, and why it admits a double cover
placement: both
```

The other case. When the normal bundle is the Möbius bundle the collar is a [band whose ends are glued with a flip](geom://mobius/identification), and then the top and bottom edges are not two curves but [one](geom://mobius/boundary) — a single embedded closed curve which [runs along the core twice](geom://mobius/boundary-runs-twice-along-the-core). That is exactly the approximation the annulus forbids, which is why the non-orientable case has a second possibility and is not an oversight.

> [!note]- Notes (click to expand)
> - **On an orientable surface only the first case occurs**, since a curve with a Möbius neighbourhood is orientation-reversing and there is no such loop.
> - **The two cases are exactly the two cases of the limit theorem.** In an annulus an embedded closed curve has [[def-winding-number|winding number]] at most one about the core, so no multiple cover can be approximated; the boundary of a Möbius band is a single embedded curve traversing the core twice, so a double cover can be.
