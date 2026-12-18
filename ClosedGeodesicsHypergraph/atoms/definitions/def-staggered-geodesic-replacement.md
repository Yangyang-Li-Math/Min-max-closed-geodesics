---
id: 7c72a9b8c3ba
type: definition
references:
  - "[[ref-birkhoff|Birkhoff, Dynamical systems with two degrees of freedom]]"
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Definition — Staggered geodesic replacement

The one construction anybody has to write down: cut the circle in half twice, out of phase, and straighten each half in turn. This is the $\Psi$ that Birkhoff's argument runs on.

## Statement

> [!definition] Staggered geodesic replacement
> Let $\Lambda$ be [[def-piecewise-geodesic-curve-space|the space of piecewise geodesic closed curves]] for the integer $L$, and fix $2L$ evenly spaced points
> $$
> x_0, x_1, x_2, \ldots, x_{2L} = x_0 \in \mathbf{S}^1, \qquad |x_j - x_{j+1}| = \frac{\pi}{L} .
> $$
> For $\gamma \in \Lambda$, define $\Psi(\gamma)$ in four steps:
>
> 1. on each *even* interval $[x_{2j}, x_{2j+2}]$, replace $\gamma$ by the minimising [[def-geodesic|geodesic]] with the same endpoints, giving $\gamma_e$;
> 2. reparametrise $\gamma_e$ to [[def-reparametrisation|constant speed]], giving $\tilde\gamma_e$;
> 3. on each *odd* interval, replace $\tilde\gamma_e$ by the minimising geodesic with the same endpoints, giving $\tilde\gamma_o$;
> 4. reparametrise $\tilde\gamma_o$ to constant speed, giving $\Psi(\gamma)$.

## Notes

```geometry
id: staggered
src: assets/staggered-partition.svg
title: Why the two passes are out of phase
placement: both
```

Why staggered, in one picture. The circle is cut at [evenly spaced points](geom://staggered/partition); the [first pass](geom://staggered/even-intervals) straightens every other interval and cannot touch the points bounding them, so a [break sitting exactly there](geom://staggered/surviving-break) survives it. The [second pass](geom://staggered/odd-intervals) is shifted by one interval, and that same break is now interior to one of its intervals. So [a curve fixed by both passes has no break anywhere](geom://staggered/staggering-removes-every-break), and is a geodesic.

> [!note]- Notes (click to expand)
> - **Names for the intermediate data.** The reparametrisation of step 2 moves the partition points, and the moved ones are written $\tilde x_j$. It is recorded as a substitution: $\gamma_e = \tilde\gamma_e \circ P$ for a monotone piecewise linear $P : \mathbf{S}^1 \to \mathbf{S}^1$ fixing $x_0 = x_{2L}$. Every estimate on step 2 is an estimate on how far $P$ is from the identity, and the fixed point $x_0$ is what lets Wirtinger's inequality be applied to differences.
> - **Why staggered.** A single pass over the even intervals leaves the points $x_{2j}$ untouched, so a curve broken exactly there is fixed by it whatever it does at those breaks. The odd pass puts the previous pass's break points into the *interior* of an interval, where they can be straightened away. A curve fixed by both passes therefore has no break anywhere, and is a geodesic — which is what identifies the fixed-point set of $\Psi$ with the [[def-immersed-closed-geodesics-of-bounded-length|geodesics]] of the curve space.
> - **Why the reparametrisations.** Without them $\Psi$ would not land in $\Lambda$, whose members are parametrised at constant speed; and constant speed is what makes length and energy interchangeable, which every estimate about $\Psi$ uses at both ends.
> - That $\Psi$ maps $\Lambda$ into $\Lambda$ and satisfies the first axiom of a [[def-curve-shortening-process|curve shortening process]] is immediate — a minimising geodesic is no longer than what it replaces, and is homotopic to it through the geodesic homotopy between them. The other three axioms are not immediate, and are the content of the estimates that follow.
> - **What this map costs.** Step 1 replaces an arc of $\gamma$ by the minimising geodesic between its endpoints, and that geodesic may pass straight through another part of the same curve. So $\Psi$ does not preserve embeddedness, and no amount of care in choosing $L$ repairs that.
