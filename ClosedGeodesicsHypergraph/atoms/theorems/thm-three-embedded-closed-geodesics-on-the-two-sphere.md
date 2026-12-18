---
id: 03b0eae26313
status: proved
type: theorem
references:
  - "[[ref-lusternik-schnirelmann|Lusternik & Schnirelmann, Méthodes topologiques dans les problèmes variationnels]]"
  - "[[ref-lyusternik-schnirelmann-addendum|Lyusternik & Schnirelmann, Topological methods in variational problems]]"
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Theorem — Three embedded closed geodesics on the two-sphere

The three geodesics theorem: the statement this whole network exists to prove, and the answer to the question that opened the subject.

## Statement

> [!theorem] Three embedded closed geodesics on the two-sphere
> Every Riemannian metric on the [[def-two-sphere|two-sphere]] $\mathbf{S}^2$ admits at least three distinct [[def-embedded-closed-curve|embedded]] [[def-closed-geodesic|closed geodesics]].

## Proof

> [!note]- Proof (click to expand)
> **The bumpy case.** Let $g$ be a [[def-bumpy-metric|bumpy metric]]. By [[prop-the-curve-space-retracts-onto-the-round-circles|the retraction onto the round circles]], the relative homology of $(\Sigma \mathbf{S}^2, \Sigma^0 \mathbf{S}^2)$ is that of the pair of [[def-round-circle-space|round circles]], so [[lem-thom-isomorphism-for-the-circle-bundle|the three classes]] $v_1, v_2, v_3$ are non-trivial there and have [[def-relative-minmax-value|min-max values]] $l(v_1), l(v_2), l(v_3)$. By [[prop-for-a-bumpy-metric-the-three-values-are-distinct|the separation of the values]] these are positive and strictly increasing.
>
> Each is realised. The deformation of [[thm-the-deformation-pushes-sublevel-sets-down|the sublevel theorem]], instantiated at $l = l(v_i)$ with $U$ any neighbourhood of $G(l)$, would push any cycle of maximal energy below $l + \alpha$ down below $l$ if $G(l)$ were empty, contradicting the definition of $l(v_i)$ as an infimum; so $G(l(v_i)) \neq \emptyset$. Its members are [[def-embedded-closed-curve|embedded]] [[def-closed-geodesic|closed geodesics]] — embedded because every curve the deformation passes through is, by [[prop-the-embedded-process-satisfies-the-axioms|the repaired process]], and not a multiple cover by [[thm-limits-of-embedded-curves-are-embedded-geodesics|the limit theorem]], the two-sphere being orientable. Three distinct energies give three distinct curves.
>
> **An arbitrary metric.** Let $g$ be any metric and take bumpy metrics $g_n \to g$ smoothly. Each supplies three embedded closed geodesics $\gamma_{1,n}, \gamma_{2,n}, \gamma_{3,n}$ at its own strictly ordered values. By compactness a subsequence converges, giving embedded closed geodesics $\gamma_1, \gamma_2, \gamma_3$ for $g$.
>
> If the three limits are distinct, the theorem holds for $g$. If two collapse onto the same curve, their min-max values for $g$ coincide; but the argument of [[prop-for-a-bumpy-metric-the-three-values-are-distinct|the separation]] applies verbatim to $g$ and shows that two coincident values force $G_g(l)$ to be infinite — the contradiction there used only that the critical set could be covered by a contractible neighbourhood, which a finite set can. So in that case $g$ carries infinitely many embedded closed geodesics. Either way there are at least three. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **This is the root of the network.** Every other card is here because this one needs it.
> - **Stronger than the question it answers.** The conjecture asked about convex surfaces in three-dimensional Euclidean space; the theorem drops convexity and drops the ambient space, and holds for every Riemannian metric on the two-sphere. That is why the two are separate cards rather than one: the network proves the second and answers the first.
> - **Distinct means distinct as curves in the surface**, not as parametrised maps. Without that reading the statement would be empty — the multiple covers of a single geodesic already give infinitely many parametrised closed geodesics, and they are all [[def-immersed-closed-curve|immersed]].
> - **Three cannot be improved.** There are metrics attaining it exactly.
> - **The proof splits in three, and the three are independent difficulties.** Producing one closed geodesic is a min-max argument on a compact space of piecewise geodesic curves. Producing an *embedded* one requires replacing the shortening map by a deformation that cannot push one arc through another, at a cost of half the energy it gains. Producing *three* is a statement about the topology of the space of unparameterized curves, and about a cap product that separates three min-max levels. Each is a section of the exposition, and none of the three helps with the others.
