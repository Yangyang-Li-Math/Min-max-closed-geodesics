---
topic: embedded-closed-geodesics
type: topic
section: "2"
---
# 2. Birkhoff's Curve Shortening Process

One closed geodesic on any Riemannian two-sphere, produced by a map that shortens curves and stands still only where it should. Everything in this section is about that map; the geodesic falls out of it at the end almost for free.

![[thm-one-closed-geodesic-on-every-riemannian-two-sphere]]

## The ambient picture

Every estimate below is written with explicit constants, and they are legible only against a fixed choice of scale. That choice is made once, here, and never revisited.

![[def-isometric-embedding]]

![[def-riemannian-distance]]

![[lem-chord-at-most-intrinsic-distance]]

The three quantities the choice of scale constrains are the three ways a submanifold can fail to look flat: it can bend, it can close up on itself, and it can curve.

![[def-second-fundamental-form]]

![[def-injectivity-radius]]

![[def-sectional-curvature]]

![[def-normalised-isometric-embedding]]

The conditions on the injectivity radius and the curvature are there for one purpose, and it is worth naming separately, because it is what makes "the minimising geodesic between these two points" a function of the two points rather than a choice.

![[def-strictly-geodesically-convex-ball]]

## Two functionals, and the rate between them

The theorem is about length; the construction deforms energy. The whole section trades between them, and the trade has a rate.

![[def-length-of-a-curve]]

![[def-energy-of-a-curve]]

![[def-reparametrisation]]

![[def-sobolev-space-of-curves]]

![[lem-length-squared-at-most-two-pi-energy]]

The equality case is the half that gets used. It is why every step of the construction ends by reparametrising: restoring constant speed is restoring the exchange rate, not tidying up.

## The analytic tools

Two inequalities, and nothing deeper is needed anywhere in the section.

![[lem-morrey-embedding]]

![[lem-w12-close-implies-c0-close]]

![[lem-wirtinger-inequality]]

Morrey converts an energy bound into equicontinuity, which is where every compactness argument starts. Wirtinger converts control of a derivative into control of a function, which is how every energy estimate becomes a distance estimate — but only after something has been arranged to vanish somewhere, and arranging that is the recurring move of the section.

## 2.1. The space of curves and the shortening process

Discretising is the price of compactness, and compactness is what turns "the length stops dropping" into "the curve stops moving".

![[def-piecewise-geodesic-curve-space]]

![[def-immersed-closed-geodesics-of-bounded-length]]

What the min-max scheme consumes is not a construction but four properties. Anything with them will do, and the scheme never opens up what the map actually does.

![[def-curve-shortening-process]]

### The construction

![[def-staggered-geodesic-replacement]]

### The estimates

Two of the four axioms are immediate. The other two are the section's work, and both come down to comparing a curve with the geodesic that replaces it.

![[lem-normal-component-is-quadratic]]

![[lem-replacement-distance-bounded-by-energy-gap]]

![[lem-replacement-map-is-continuous]]

![[prop-staggered-replacement-is-a-curve-shortening-process]]

## 2.2. Sweepouts and the width

The curves are in place; what is missing is a reason for a long one to exist.

![[def-sweepout]]

![[def-width]]

![[prop-degree-one-sweepouts-have-positive-width]]

This is the only place the topology of the sphere is used. Everything before it is a construction on curves that never asks what the surface is, and everything after it holds for any class of positive width.

Applying the construction slice by slice must return a sweepout in the same class, or the number being compared against is a different number.

![[lem-replacement-preserves-the-homotopy-class]]

## 2.3. Almost maximal implies almost critical

![[def-tight-sweepout-sequence]]

![[lem-almost-critical-under-a-small-length-loss]]

![[thm-almost-maximal-slices-are-almost-critical]]

## What is not proved

The geodesic produced is immersed, not embedded. Nothing above prevents it from crossing itself, and the reason is visible in the first step of the construction: replacing an arc of an embedded curve by the minimising geodesic between its endpoints can push it through another part of the same curve. Repairing that is the subject of the next section, and it is a repair to the map, not to the min-max scheme built on it.
