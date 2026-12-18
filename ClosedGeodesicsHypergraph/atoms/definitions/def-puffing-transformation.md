---
id: 0b4a135d10d8
type: definition
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Definition — The puffing transformation

A monotone map of the line that leaves a band alone and pushes everything outside it into two thin strips. Composed with the Apollonian chart it evacuates a tube around the segment the construction is about to insert.

## Statement

> [!definition] The puffing transformation
> Fix a maximal $\lambda_0 \in (0, \pi/4]$ and let $\lambda \in [0, \lambda_0]$, $\beta = \lambda/\pi$. Let $g_\beta(x) = \beta \arctan(x/\beta)$ for $\beta > 0$ and $g_0 = 0$. The *puffing transformation* $\Phi_\lambda : \mathbb{R} \to \mathbb{R}$ is
>
> ![[eq-puffing-transformation]]
>
> It fixes $[\lambda, 2\pi - \lambda]$ and compresses everything outside into $(\lambda/2, \lambda]$ and $[2\pi - \lambda, 2\pi - \lambda/2)$.

## Notes

```geometry
id: puffing
src: assets/puffing-transformation.svg
title: The transformation, and the strip it empties
placement: both
```

The graph. On [the middle band](geom://puffing/identity-band) the map is the identity — it does nothing at all to most of the plane. Everything outside is squeezed into [two thin strips](geom://puffing/compressed-strips), and the point of the construction is what is left over: [nothing lands within λ/2 of the axis](geom://puffing/nothing-lands-near-zero), so [the shaded strip](geom://puffing/emptied-strip) around [v = 0](geom://puffing/axis-v-zero) is empty and the minimising geodesic can be laid into it.

> [!note]- Notes (click to expand)
> - **The two constants are what make the emptied region have a width.** Everything outside the fixed band lands strictly beyond $\lambda/2$, so the strip $|v| < \lambda/2$ is left empty — not merely thinned. A map that only pushed points off the level set $v = 0$ without a definite gap would clear nothing that could be laid into.
> - **The arctangent is only for smoothness.** Any monotone map with the same fixed band and the same image would do; this one is $C^1$ at the seams, which is what the family needs in order to depend continuously on $\lambda$.
> - **Its derivative never exceeds one**, since $g_\beta'(x) = (1 + (x/\beta)^2)^{-1} \leq 1$, with equality only at the two seams. So the coordinate speed of a curve is not increased at all by the transformation, and the whole energy penalty comes from the conformal factor rather than from the parametrisation.
