---
id: 47259ed97368
status: proved
type: proposition
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Proposition — For a bumpy metric the three values are distinct

The mechanism of the whole count: cap product extracts a lower class from a cycle, and a contractible neighbourhood of a finite critical set kills it. Two equal levels are therefore impossible.

## Statement

> [!proposition] For a bumpy metric the three values are distinct
> Let $g$ be a [[def-bumpy-metric|bumpy metric]] on the [[def-two-sphere|two-sphere]] and let $v_1, v_2, v_3$ be the generators of [[lem-thom-isomorphism-for-the-circle-bundle|the three homology classes]]. Then their [[def-relative-minmax-value|min-max values]] satisfy
> $$
> 0 \;<\; l(v_1) \;<\; l(v_2) \;<\; l(v_3) .
> $$

## Proof

> [!note]- Proof (click to expand)
> Positivity of $l(v_1)$ is [[prop-degree-one-sweepouts-have-positive-width|the width positivity]], since $v_1$ is represented by a sweepout of the sphere. The weak ordering is automatic: each class is the cap product of the next, so a cycle representing $v_{k+1}$ contains one representing $v_k$.
>
> Suppose two coincide, $l(v_k) = l(v_{k+1}) = l$. Since $g$ is bumpy, $G(l)$ is finite, so it can be covered by small contractible neighbourhoods whose union $U$ is contractible; the [[def-thom-class|Thom class]] $\tau$ therefore restricts to zero on $U$.
>
> Take a cycle $A$ representing $v_{k+1}$ with maximal energy just above $l$. By [[thm-the-deformation-pushes-sublevel-sets-down|the deformation theorem]], applied to this $l$ and this $U$, there is $\alpha > 0$ with $D'(A) \subset U \cup \Sigma^{l-\alpha}\mathbf{S}^2$. Cap with $\tau$: the result represents $v_k$, and the part of it supported in $U$ is annihilated because $\tau$ vanishes there, so its support lies in $\Sigma^{l-\alpha}\mathbf{S}^2$. Hence $l(v_k) \leq l - \alpha < l$, contradicting the assumption. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **Contractibility of $U$ is where bumpiness is spent**, and it is the only place. A critical set that were a circle rather than a finite set of points could not be covered by a contractible neighbourhood, $\tau$ need not vanish on it, and the argument would give nothing.
> - **The conclusion is about energies, and distinct energies mean distinct curves.** No two of the three geodesics can coincide, since a single curve has one energy. That is how a statement about three numbers becomes a statement about three geodesics.
