---
id: 99ff458d5ed9
status: proved
type: proposition
references:
  - "[[ref-smale|Smale, Diffeomorphisms of the 2-sphere]]"
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Proposition — The curve space retracts onto the round circles

What licenses computing on a finite-dimensional model: the space of all embedded closed curves on the two-sphere is, up to homotopy, the space of round circles.

## Statement

> [!proposition] The curve space retracts onto the round circles
> $\Sigma \mathbf{S}^2$ [[def-deformation-retract|deformation retracts]] onto [[def-round-circle-space|the space of round circles]] $\Gamma(\mathbf{S}^2)$, and the inclusion of pairs
> $$
> \big( \Gamma(\mathbf{S}^2), \, \Gamma^0(\mathbf{S}^2) \big) \hookrightarrow \big( \Sigma \mathbf{S}^2, \, \Sigma^0 \mathbf{S}^2 \big)
> $$
> induces an isomorphism on [[def-relative-homology|relative homology]].

## Proof

> [!note]- Proof (click to expand)
> [[thm-smale-diffeomorphisms-of-the-two-sphere|Smale's theorem]] states that the diffeomorphism group of the two-sphere retracts onto the orthogonal group $O(3)$. Transporting that retraction to curves, the space $\Sigma^* \mathbf{S}^2$ of *non-degenerate* unparameterized [[def-embedded-closed-curve|embedded]] closed curves deformation retracts onto the non-degenerate round circles $\Gamma^*(\mathbf{S}^2)$.
>
> The degenerate curves have to be added by hand, since Smale's theorem says nothing about them: extend the retraction over the boundary by sending curves that shrink to points to the corresponding point circles. The result is a retraction of the full $\Sigma \mathbf{S}^2$ onto $\Gamma(\mathbf{S}^2)$ carrying $\Sigma^0$ into $\Gamma^0$, and a [[def-deformation-retract|retraction of pairs]] induces an isomorphism on [[def-relative-homology|relative homology]]. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **The care at the degenerate end is not pedantry.** Both spaces contain curves of length zero, the retraction of Smale's theorem is not defined on them, and the classes the argument uses are *relative* to exactly those curves. A retraction that failed to extend would compute the homology of the wrong pair.
> - **This is the second and last place the topology of the sphere is used.** The first was the positivity of the width; this one is the source of the count. Between them the argument never asks what the surface is.
> - **Its three-dimensional analogue is Hatcher's proof of the Smale conjecture**, and substituting it is what turns this argument into one about minimal two-spheres in the three-sphere.
