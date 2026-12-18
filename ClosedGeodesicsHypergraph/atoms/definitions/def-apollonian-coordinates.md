---
id: 9787de70c390
type: definition
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Definition — Apollonian coordinates

The coordinate system in which the whole repair is written. Its virtue is not that it simplifies a formula; it is that one of its two families of curves never meets itself, so a deformation moving points along that family cannot create a crossing.

## Statement

> [!definition] Apollonian coordinates
> Let $a \neq b$ be points of the plane $\mathbb{R}^2 \cong \mathbb{C}$. For $z$ off the segment being replaced, set
>
> ![[eq-apollonian-map]]
>
> The level curves $v = \mathrm{const}$ are the circular arcs joining $a$ to $b$; the level curves $u = \mathrm{const}$ are the circles orthogonal to them. These are the two Apollonian families with foci $a$ and $b$, and the straight segment from $a$ to $b$ is $v \equiv 0 \pmod{2\pi}$.

## Notes

The picture. Every term below is a link into it: hover or select one and the object lights up in the figure, and selecting an object in the figure lights up the term.

```geometry
id: apollonian
src: assets/apollonian-coordinates.svg
title: The two Apollonian families with foci a and b
placement: both
```

Two foci, [a](geom://apollonian/focus-a) and [b](geom://apollonian/focus-b). The [arcs joining them](geom://apollonian/family-v) are the level curves of $v$; the [circles orthogonal to those](geom://apollonian/family-u) are the level curves of $u$, and the two families [meet at right angles](geom://apollonian/orthogonality) everywhere. The [straight segment](geom://apollonian/segment-ab) from $a$ to $b$ is [the degenerate member](geom://apollonian/the-axis-is-a-level-set) of the first family, $v \equiv 0$ — and it is what the unrepaired construction inserts, so clearing a tube around it is the whole of the repair.

Read the figure once and the reason for the chart is visible: the [circles orthogonal to the arcs](geom://apollonian/family-u) foliate the plane and never meet each other, so a map that changes only $v$ slides every point along its own circle and cannot bring two points together.

> [!note]- Notes (click to expand)
> - **Why this and not any other chart.** The $u$-curves foliate the plane and no two of them meet. A map that changes only $v$ therefore moves every point along its own $u$-curve and can never bring two points together — so it carries [[def-embedded-closed-curve|embedded]] curves to embedded curves, with no verification required. Embeddedness is not checked afterwards here; it is built into the coordinates.
> - **The straight segment is a coordinate line.** The thing the unrepaired construction would insert, the minimising geodesic from $a$ to $b$, is exactly the level set $v \equiv 0$. So "clear a neighbourhood of the segment" becomes "move points off a level set", which is a statement about one coordinate.
> - **The map is conformal**, being a composition of a Möbius map and a logarithm, so the Euclidean metric is $\rho^2 (du^2 + dv^2)$ for a scalar $\rho$. Every energy computation reduces to bookkeeping about $\rho$ and about the coordinate speed, and the two can be estimated separately.
> - The ellipse with foci $a$ and $b$ through which the replaced arc passes has the arc in its interior, which is what localises the whole construction to a bounded region.
