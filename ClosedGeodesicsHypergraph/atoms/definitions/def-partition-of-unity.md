---
id: 8b5dbad676f7
type: definition
---

# Definition — Partition of unity

A way of blending finitely many local constructions into one global one. Here it blends partial deformations, and the blending is what makes a deformation defined on the whole sublevel set.

## Statement

> [!definition] Partition of unity
> Given a finite open cover $\{U_i\}$ of a space, a *partition of unity subordinate to it* is a family of continuous functions $h_i$ with values in $[0,1]$, each supported in $U_i$, summing to one at every point.

## Notes

> [!note]- Notes (click to expand)
> - **What is blended here are deformations, not functions.** A weight $h_i$ between zero and one means the $i$-th partial deformation is applied part of the way, so a curve can be moved by a fraction of a step. That is why the neighbourhoods it is used with must be nested: a fractional step must not carry a curve out of the region the construction is trying to trap it in.
