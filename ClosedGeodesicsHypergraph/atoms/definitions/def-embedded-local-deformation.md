---
id: 54e31dd3ebbc
type: definition
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Definition — The embedded local deformation

Clear the tube, then lay the geodesic into it. The order is the entire content of the definition, and reversing it gives back the map that destroys embeddedness.

## Statement

> [!definition] The embedded local deformation
> Work in [[def-fermi-coordinates|Fermi coordinates]] along the minimising [[def-geodesic|geodesic]] $g_{ab}$ joining the endpoints of an arc $c_1$ of a curve $c$, and let $D_{ab}$ be the map replacing $c_1$ by $g_{ab}$. Then
> $$
> \tilde D_{ab}(c) = \begin{cases}
> c & \text{if } c_1 \text{ is a geodesic} \\
> D_{ab}\big( D_{ab}^*(c) \big) & \text{otherwise,}
> \end{cases}
> $$
> where $D_{ab}^*$ is the [[def-planar-puffing-map|planar puffing map]] applied to the whole of $c$.

## Notes

> [!note]- Notes (click to expand)
> - **Why the composition is in this order.** $D_{ab}^*$ pushes every part of the curve off the axis $v = 0$, leaving a tube around it empty; only then does $D_{ab}$ lay $g_{ab}$ — which is exactly that axis — into the space just cleared. The new segment cannot meet the rest of the curve because the rest of the curve was moved out of its way first. Performed in the other order, the replacement happens while the curve is still there to be crossed.
> - **The puffing acts on the whole curve, the replacement on one arc.** That asymmetry is necessary: what must be cleared is everything that might be in the way, and what is in the way is not confined to the arc being replaced.
> - **The geodesic case is not a degenerate convention.** An arc that is already a minimising geodesic has nothing to gain, so there is no deficit out of which to pay the puffing penalty, and the deformation must be the identity there or it would increase energy.
