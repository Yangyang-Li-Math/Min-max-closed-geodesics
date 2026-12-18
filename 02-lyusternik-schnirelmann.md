---
topic: embedded-closed-geodesics
type: topic
section: "3"
---
# 3. Lyusternik–Schnirelmann's embedded closed geodesics

The previous section produced a closed geodesic and no more: the map it ran on replaces arcs by minimising geodesics, and such a replacement can push one part of a curve straight through another. This section replaces that map by one which cannot, at a cost of half the energy it gains.

## The idea, in one sentence

Before laying the geodesic down, push the whole curve *off* it — outwards, along a family of trajectories no two of which ever meet — so that when the geodesic arrives, the tube around it is empty.

## 3.1. The deformation in the plane

Everything is done first in the plane, where the coordinate system is what makes the argument work.

![[def-apollonian-coordinates]]

![[def-puffing-transformation]]

![[def-planar-puffing-map]]

That the map preserves embeddedness needs no proof: it changes only one coordinate, and the curves along which points therefore travel are disjoint. What does need proof is that the evacuation is affordable.

![[lem-puffing-costs-a-bounded-factor-of-energy]]

The penalty is second order in the parameter and the gain is not. So the parameter can be chosen after the gain is known, and the net change is still a strict decrease — that ordering is the whole argument.

## 3.2. Carrying it to the surface

On a surface the deformation is performed in a chart small enough for the metric to be nearly Euclidean, and the distortion between the two is measured by one number: how far the curve strays from the geodesic.

![[def-fermi-coordinates]]

What is needed, then, is that a curve which is nearly as short as the geodesic below it also stays close to it. That is comparison geometry, and it is the one genuinely geometric input of the section.

![[lem-height-is-bounded-by-the-length-deficit]]

![[def-embedded-local-deformation]]

![[prop-the-local-deformation-keeps-half-the-deficit]]

Half the deficit is spent on staying embedded. Half is kept.

![[def-global-embedded-deformation]]

## What the limits are

Preserving embeddedness was not an aesthetic choice. It is what excludes multiple covers from the limit, and without that exclusion counting geodesics would be meaningless.

![[thm-limits-of-embedded-curves-are-embedded-geodesics]]

## 3.3. The axioms again

![[def-embedded-curve-shortening-process]]

![[prop-the-embedded-process-satisfies-the-axioms]]

So the min-max scheme of the previous section runs unchanged, and now every curve it passes through is embedded. That is what makes the counting argument of the next section a statement about embedded closed geodesics rather than about immersed ones.
