---
topic: embedded-closed-geodesics
type: topic
section: "4"
---
# 4. Resolution of the three geodesics conjecture

One sweepout gives one geodesic. Three geodesics need three independent reasons for a sweepout to be forced, and those reasons are homology classes in the space of curves. This section produces them, separates the min-max values they define, and reaches the theorem.

![[thm-three-embedded-closed-geodesics-on-the-two-sphere]]

## 4.1. The right space

A geodesic and its reparametrisations are one geodesic. Counting critical points before quotienting would count each of them infinitely often, so the first move is to throw away everything that is not geometry.

![[def-unparameterized-curve-space]]

![[def-round-circle-space]]

## The model is enough

The min-max values have to be taken in the infinite-dimensional space; the homology can be computed in the finite-dimensional one. What connects them is a theorem of differential topology, and the care it needs is all at the degenerate end.

![[prop-the-curve-space-retracts-onto-the-round-circles]]

## Where the number three comes from

Not from the geometry and not from the deformation — from the mod two homology of a disc bundle over the projective plane.

![[def-thom-class]]

![[lem-thom-isomorphism-for-the-circle-bundle]]

![[def-relative-minmax-value]]

The weak ordering of the three values is automatic, because each class is the cap product of the next. Making the inequalities strict is the entire difficulty of the section.

## 4.2. Separating the levels

The bridge from the analysis to the topology, used exactly once, and what it supplies is the amount by which a value can be made to drop.

![[thm-the-deformation-pushes-sublevel-sets-down]]

![[def-bumpy-metric]]

![[prop-for-a-bumpy-metric-the-three-values-are-distinct]]

The mechanism is worth stating on its own: the cap product extracts a lower class from a cycle, and a contractible neighbourhood of a finite critical set annihilates what it extracts. Multiplicity in the topology becomes multiplicity in the geometry.

## 4.3. Removing the genericity

For an arbitrary metric, take bumpy metrics converging to it and pass to the limit. Either the three limits stay distinct, or two collide — and then their min-max values for the limit metric coincide, which the argument above shows is impossible unless the critical set is infinite. Either way the count is at least three.

That limit argument is the one step of this section borrowed from elsewhere: it is the device Wang and Zhou use for minimal spheres [[ref-wang-zhou]], and it is what turns a statement about generic metrics into a statement about all of them.

## What the argument used

Two topological facts about the two-sphere, and nothing else about it. The width of a degree one family is positive, which is why the min-max values are not zero; and the space of embedded closed curves collapses onto a disc bundle over the projective plane, which is why there are three of them rather than one. Between those two points the argument is a construction on curves that never asks what the surface is — which is exactly why the same machinery, run over $\mathbb{RP}^3$ with Hatcher's theorem in place of Smale's, counts four minimal two-spheres in the three-sphere instead.
