---
id: 4016023df6f7
status: proved
type: theorem
references:
  - "[[ref-birkhoff|Birkhoff, Dynamical systems with two degrees of freedom]]"
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Theorem — One closed geodesic on every Riemannian two-sphere

The first of the three difficulties, and the only one that a min-max argument alone settles. What comes out is one curve, and it may cross itself.

## Statement

> [!theorem] One closed geodesic on every Riemannian two-sphere
> Every Riemannian metric on the [[def-two-sphere|two-sphere]] admits at least one non-trivial [[def-closed-geodesic|closed geodesic]].

## Proof

> [!note]- Proof (click to expand)
> Rescale so that the surface is [[def-normalised-isometric-embedding|normalised]] in some $\mathbb{R}^N$; this changes neither the hypothesis nor the conclusion, since a closed geodesic of the rescaled metric is one of the original. Fix an integer $L$ and let $\Lambda$ be [[def-piecewise-geodesic-curve-space|the curve space]] it determines, $G$ its [[def-immersed-closed-geodesics-of-bounded-length|geodesics]].
>
> 1. **The min-max value is positive.** Take the class of [[def-sweepout|sweepouts]] whose induced map from the two-sphere has degree one. By [[prop-degree-one-sweepouts-have-positive-width|the width positivity]], instantiated with this $M$ and this class, its [[def-width|width]] satisfies $W > 0$.
> 2. **There is a shortening process to run.** By [[prop-staggered-replacement-is-a-curve-shortening-process|the verification of the axioms]], [[def-staggered-geodesic-replacement|staggered geodesic replacement]] $\Psi$ is a [[def-curve-shortening-process|curve shortening process]] on $\Lambda$.
> 3. **The minimising sequence can be taken inside the curve space.** Choose sweepouts $\hat\sigma^j$ in the class with $\max_t E(\hat\sigma^j(\cdot,t)) < W + 1/j$, and replace each slice by a piecewise geodesic one, reparametrised to constant speed. By [[lem-replacement-preserves-the-homotopy-class|the homotopy lemma]] — whose hypothesis $\max_t E \leq L$ holds for $L$ chosen above $W + 1$ — the result $\sigma^j$ is a sweepout in the same class, so it competes for the same $W$, and its slices lie in $\Lambda$.
> 4. **The sequence tightens.** Set $\gamma^j = \Psi(\sigma^j)$. By [[thm-almost-maximal-slices-are-almost-critical|the tightening theorem]], applied to $W$, to this $\Psi$ and to this $\sigma^j$, the sequence $\gamma^j$ is [[def-tight-sweepout-sequence|tight]]: for every $\epsilon > 0$ there is $\delta > 0$ with $\operatorname{dist}(\gamma^j(\cdot,t_0), G) < \epsilon$ for every $j > 1/\delta$ and every slice of squared length above $2\pi(W - \delta)$.
> 5. **Such slices exist, and they force $G$ to be non-empty.** Each $\gamma^j$ has some slice of maximal energy, and that maximum is at least $W$ by the definition of the width, so by [[lem-length-squared-at-most-two-pi-energy|the exchange inequality]] — an equality on the constant speed slices of $\Lambda$ — its squared length is at least $2\pi W > 2\pi(W - \delta)$. Step 4 therefore applies to it. Letting $\epsilon \to 0$ produces curves at distance tending to zero from $G$, and $\Lambda$ is compact, so $G \neq \emptyset$.
> 6. **What lies in $G$ is what was wanted.** A member of $G$ is a closed geodesic of $M$. It is non-trivial: it is a limit of curves of squared length at least $2\pi W$, and $W > 0$ by step 1, so it is not a constant map. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **Non-trivial cannot be dropped.** Constant maps satisfy the geodesic equation, so without that word the statement is true on every manifold and empty.
> - **What is produced is [[def-immersed-closed-curve|immersed]], not [[def-embedded-closed-curve|embedded]].** The construction replaces arcs of a curve by minimising geodesics, and such a replacement can push one part of a curve through another. Recovering embeddedness is a different deformation, and the count three is a different argument again; neither follows from this.
> - **The shape of the proof.** Sweep the sphere by closed curves from a point to a point, take the largest curve each family is forced through, minimise over families in a fixed homotopy class. The minimum is positive because a degree-one family must pass through a curve cutting the sphere into halves of equal area. A shortening process, applied slice by slice, makes the almost-largest slices of a minimising sequence uniformly close to the geodesics; the geodesics are therefore not absent.
> - **Where the topology is used, and where it is not.** Only in the positivity of the min-max value. Every step after that holds on any compact surface, for any homotopy class with positive width — and every step before it is a construction on curves that never asks what the surface is.
