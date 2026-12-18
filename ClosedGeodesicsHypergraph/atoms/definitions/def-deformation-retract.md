---
id: d208e4b1437c
type: definition
---

# Definition — Deformation retract

A subspace onto which the whole space can be continuously squeezed, without moving the subspace. It has the same homotopy type, and therefore the same homology — which is the only consequence used here.

## Statement

> [!definition] Deformation retract
> A subspace $A \subset X$ is a *deformation retract* if there is a continuous $F : X \times [0,1] \to X$ with $F_0$ the identity, $F_1(X) \subset A$, and $F_t|_A$ the identity for every $t$. A deformation retract of pairs $(X, B) \to (A, B \cap A)$ induces an isomorphism on [[def-relative-homology|relative homology]].

## Notes

> [!note]- Notes (click to expand)
> - **The condition that $A$ is fixed throughout is what makes it a *deformation* retract**, and it is what the induced isomorphism needs. A retraction alone, with no homotopy to the identity, gives no such conclusion.
> - **For pairs it is the subspace that has to be watched.** The retraction used here squeezes curves onto round circles, and it must carry degenerate curves to degenerate ones, or it computes the homology of the wrong pair. Arranging that at the degenerate end is a separate step from the theorem it is built on.
