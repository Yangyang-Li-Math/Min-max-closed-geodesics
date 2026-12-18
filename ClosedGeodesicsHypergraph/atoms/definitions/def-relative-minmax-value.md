---
id: bdce7cffac3d
type: definition
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Definition — Min-max value of a homology class

The width again, indexed by a homology class instead of a homotopy class. Three classes give three numbers, and separating them is what gives three geodesics.

## Statement

> [!definition] Min-max value of a homology class
> For a non-trivial [[def-relative-homology|relative homology]] class $v$ of $(\Sigma \mathbf{S}^2, \Sigma^0 \mathbf{S}^2)$, set
> $$
> l(v) \;=\; \inf_{[A] \in v} \; \max_{[c] \in [A]} \; E(c) ,
> $$
> the infimum over relative cycles representing $v$ of the maximum [[def-energy-of-a-curve|energy]] on the cycle.

## Notes

> [!note]- Notes (click to expand)
> - **This is the [[def-width|width]] with the quantifiers unchanged and the competitor set enlarged.** A homotopy class of [[def-sweepout|sweepouts]] gives one number; a homology class gives another, and the homological version is what supports a ladder, since cap product acts on homology and not on homotopy.
> - **The ordering is automatic from the ladder.** Because each class is the cap product of the next, a cycle representing $v_{k+1}$ contains one representing $v_k$, so the maximum over the smaller cycle is no larger: $l(v_1) \leq l(v_2) \leq l(v_3)$. Making the inequalities strict is the entire difficulty, and it is not automatic.
