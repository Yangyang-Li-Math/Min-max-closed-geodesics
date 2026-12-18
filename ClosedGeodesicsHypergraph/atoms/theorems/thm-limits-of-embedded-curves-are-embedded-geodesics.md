---
id: b4fdb3e55551
status: proved
type: theorem
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Theorem — Limits of embedded curves are embedded geodesics

The payoff of preserving embeddedness: the limit cannot be a multiple cover. On an orientable surface that is a statement about winding numbers in an annulus, and it is what makes the count meaningful.

## Statement

> [!theorem] Limits of embedded curves are embedded geodesics
> Let $(c_n)$ be piecewise $C^1$ [[def-embedded-closed-curve|embedded]] [[def-closed-curve|closed curves]] in $M$ with
> $$
> \lim_n E\big( \tilde D(c_n) \big) \;=\; \lim_n E(c_n) \;=\; l \;>\; 0 ,
> $$
> where $\tilde D$ is [[def-global-embedded-deformation|the global embedded deformation]]. Then a subsequence converges, and the limit is an embedded [[def-closed-geodesic|closed geodesic]] of energy $l$ if $M$ is orientable — and either an embedded or a twice-traversed embedded closed geodesic if $M$ is not.

## Proof

> [!note]- Proof (click to expand)
> **A limit exists and is a closed geodesic.** The space of curves of bounded energy is compact, and by [[prop-the-local-deformation-keeps-half-the-deficit|the local energy drop]] a curve bounded away from the geodesics loses a definite amount of energy under $\tilde D$. A sequence whose energy is asymptotically unchanged by $\tilde D$ therefore accumulates on the geodesics; extract a convergent subsequence and call the limit $\gamma^m$, a closed geodesic traversed $m \geq 1$ times.
>
> **The multiplicity is one when $M$ is orientable.** Suppose $m \geq 2$. Convergence in $W^{1,2}$ implies uniform convergence, so for large $n$ the curve $c_n$ lies in a thin [[def-normal-bundle-and-tubular-neighbourhood|tubular neighbourhood]] of $\gamma$. Since $M$ is orientable the [[def-normal-bundle-and-tubular-neighbourhood|normal bundle]] of the embedded closed geodesic $\gamma$ is trivial, so that neighbourhood is an annulus $\mathbf{S}^1 \times (-\epsilon, \epsilon)$. An embedded closed curve in an annulus has [[def-winding-number|winding number]] $0$ or $\pm 1$ about the core. But to approximate $\gamma^m$ uniformly, $c_n$ must wrap $m$ times. Contradiction, so $m = 1$. $\square$

## Notes

```geometry
id: winding
src: assets/winding-in-an-annulus.svg
title: Why a double cover cannot be approximated
placement: both
```

The obstruction, in one picture. A [thin collar](geom://winding/annulus) of the geodesic is an annulus with the geodesic as its [core](geom://winding/core). A curve that goes round [once](geom://winding/curve-winding-one) can be embedded; one that tries to go round [twice](geom://winding/curve-winding-two) has to come back past itself, and [the two crossings](geom://winding/self-crossing) are where it does — so [wrapping twice and staying embedded are incompatible](geom://winding/wrapping-twice-forces-a-crossing).

> [!note]- Notes (click to expand)
> - **Embeddedness is used here as a hypothesis, having been preserved for exactly this.** The whole of the repair exists so that this argument has something to apply to: the winding bound is a statement about *embedded* curves in an annulus and is false without that word.
> - **The non-orientable case is not an oversight.** The normal bundle of $\gamma$ may be a Möbius band, whose tubular neighbourhood has a connected boundary traversing the core twice. That boundary is an embedded curve approximating $\gamma^2$, so $m = 2$ genuinely occurs and no argument can exclude it.
> - **Why the multiplicity matters at all.** An existence statement producing a multiple cover of a geodesic already found has produced nothing. Counting geodesics only makes sense once covers are excluded, and this theorem is where that exclusion happens.
