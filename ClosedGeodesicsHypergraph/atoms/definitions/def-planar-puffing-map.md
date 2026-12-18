---
id: 1290d6af30db
type: definition
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Definition — The planar puffing map

The transformation read through the chart: a deformation of the plane that clears a tube around the segment and cannot make an embedded curve cross itself.

## Statement

> [!definition] The planar puffing map
> In the [[def-apollonian-coordinates|Apollonian coordinates]] $(u,v)$ with foci $a$ and $b$, the *planar puffing map* is
> $$
> D_{ab}^*(p) \;=\; \big( u, \; \Phi_\lambda(v) \big) ,
> $$
> where $\Phi_\lambda$ is the [[def-puffing-transformation|puffing transformation]].

## Notes

> [!note]- Notes (click to expand)
> - **Embeddedness is preserved for a structural reason, not an analytic one.** The map changes only $v$, so every point travels along its own $u$-curve, and distinct $u$-curves are disjoint. Two points that were distinct stay distinct. No estimate is involved and none could be: injectivity is not a quantity.
> - **It is the identity except near the segment**, since $\Phi_\lambda$ fixes the band $[\lambda, 2\pi - \lambda]$. So the deformation is local in the sense that matters — it can be performed inside one chart and glued to the identity outside.
