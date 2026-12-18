---
topic: embedded-closed-geodesics
type: topic
section: "1"
date: 2026-08-01
tags: [differential-geometry, min-max, closed-geodesics]
plugins: [figure-highlight]
---
# The min-max proof of the three geodesics theorem

Every Riemannian metric on the two-sphere carries at least three embedded closed geodesics: the min-max construction that produces one, the refinement that stops it crossing itself, and the topology of the space of curves that makes three of them.

## 1. Introduction

The search for closed geodesics has been a central topic in differential geometry. The story traces back to a conjecture of Henri Poincaré [[ref-poincare]]:

![[conj-three-simple-closed-geodesics-on-convex-surfaces]]

Three, and not one: the number is a fact about surfaces, not a limitation of the argument that produces them. There are metrics that attain it and stop.

![[ex-metric-with-exactly-three-embedded-closed-geodesics]]

To find closed geodesics on topologically nontrivial spaces, George D. Birkhoff [[ref-birkhoff]] introduced the curve shortening process, which successfully produced at least one immersed closed geodesic on surfaces of spherical topology. This method was subsequently refined by L. Lusternik and L. Schnirelmann [[ref-lusternik-schnirelmann]]. They initiated a program using the topology of the space of unparameterized curves to prove the following theorem, known as the three geodesics theorem:

![[thm-three-embedded-closed-geodesics-on-the-two-sphere]]

![[rem-the-gap-in-the-original-proof]]

The Lusternik–Schnirelmann theorem and the machinery it is built from — Birkhoff's curve shortening process, Ballmann's embedded refinement of it, and the topology of the space of unparameterized curves — are the subject of what follows.

## The vocabulary

Four words carry the statement, and three of them are easy to read past. A curve here is a map and not its image; *closed* is about the domain and not the image; and the gap between *immersed* and *embedded* is the whole difficulty of the theorem.

![[def-closed-curve]]

![[def-geodesic]]

![[def-closed-geodesic]]

![[def-immersed-closed-curve]]

![[def-embedded-closed-curve]]

The two settings — the one the question was asked in, and the one the answer holds in.

![[def-convex-surface]]

![[def-two-sphere]]

