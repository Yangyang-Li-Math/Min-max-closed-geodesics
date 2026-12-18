---
id: 40e7c65735f9
status: proved
type: theorem
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Theorem — The deformation pushes sublevel sets down

Either a curve is near a geodesic of the critical energy, or its energy can be pushed strictly below it. This is the form in which the deformation is consumed by the counting argument, and the only form.

## Statement

> [!theorem] The deformation pushes sublevel sets down
> Let $l > 0$ and let $U$ be an open neighbourhood of the set $G(l)$ of [[def-embedded-closed-curve|embedded]] [[def-closed-geodesic|closed geodesics]] of energy $l$ in [[def-unparameterized-curve-space|the space of unparameterized curves]], with $U = \emptyset$ permitted when $G(l) = \emptyset$. Then there is $\alpha > 0$ and a deformation $D'$, built from [[def-global-embedded-deformation|the global embedded deformation]], with
> $$
> D' \big( \Sigma^{l + \alpha} M \big) \;\subset\; U \cup \Sigma^{l - \alpha} M .
> $$

## Proof

> [!note]- Proof (click to expand)
> Build $D'$ as a composition of finitely many partial deformations weighted by a continuous [[def-partition-of-unity|partition of unity]], arranged along nested neighbourhoods $U = U_0 \supset U_1 \supset \dots \supset U_n$ of $G(l)$ so that a curve leaving $U_i$ at the $i$-th step is still inside $U_{i-1}$.
>
> Outside the innermost $U_n$, curves of bounded energy are bounded away from the critical set, so by [[prop-the-local-deformation-keeps-half-the-deficit|the uniform energy drop]] there is $\alpha > 0$ for which the full deformation lowers the energy by at least $2\alpha$ there. Now trace a curve $c \in \Sigma^{l+\alpha} M$:
>
> - if it never enters $U_{n-1}$, every weight is one and the full deformation is applied, so $E(D'(c)) \leq l + \alpha - 2\alpha = l - \alpha$ and $D'(c) \in \Sigma^{l-\alpha} M$;
> - if it does enter $U_{n-1}$ at some step, the nesting keeps the subsequent partial deformations from carrying it out of $U_0 = U$, so $D'(c) \in U$.
>
> In either case $D'(c) \in U \cup \Sigma^{l-\alpha} M$. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **The nesting is what makes a partition of unity safe.** A weighted composition moves a curve by a fraction of each partial deformation, and without the nested neighbourhoods a curve could be carried out of $U$ by the very steps meant to trap it there.
> - **The theorem is the only bridge between the analysis and the topology.** Everything before it is about deformations of curves; everything after it is about homology classes and cap products. It is used exactly once, and what it supplies is the $\alpha$ by which a min-max value can be made to drop.
