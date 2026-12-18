---
id: 9c5b2a9c2e78
type: definition
---

# Definition — The Sobolev space of curves

The space the whole construction happens in: large enough to contain limits of curves with bounded energy, small enough that energy is defined on it.

## Statement

> [!definition] The Sobolev space of curves
> Let $M \subset \mathbb{R}^N$ be a submanifold. Then $W^{1,2}(\mathbf{S}^1, M)$ is the space of maps $\mathbf{S}^1 \to M$ whose $W^{1,2}$ norm is finite, where for $f : \mathbf{S}^1 \to \mathbb{R}^N$ the square of that norm is
> $$
> \int_{\mathbf{S}^1} \big( |f|^2 + |f'|^2 \big) ,
> $$
> the derivative being taken in the weak sense. Distance between two curves means distance in this norm, and is written $\operatorname{dist}$.

## Notes

> [!note]- Notes (click to expand)
> - **Why not $C^1$, and why not $C^0$.** A limit of curves with bounded [[def-energy-of-a-curve|energy]] need not be $C^1$, so a space of differentiable curves is not closed under the operations the argument performs; and on merely continuous curves the energy is not defined. $W^{1,2}$ is where the functional lives and where its sublevel sets are closed.
> - **It is stated through the ambient space on purpose.** The norm is written for maps into $\mathbb{R}^N$ and then restricted to those landing in $M$, using the [[def-isometric-embedding|isometric embedding]]. There is no linear structure on a space of maps into a manifold, so a norm is only available this way — differences of two curves are taken in $\mathbb{R}^N$, and every estimate comparing two curves is an estimate in the ambient space.
> - Convergence in this norm is stronger than uniform convergence, and the gap between the two is where the continuity of the shortening map is proved.
