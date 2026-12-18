---
id: 198f4dc809c6
status: proved
type: lemma
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Lemma — Three classes on the space of round circles

Where the number three comes from. Not from the geometry, not from the deformation — from the mod two homology of a disc bundle over the projective plane.

## Statement

> [!lemma] Three classes on the space of round circles
> For the disc bundle $\pi$ of [[def-round-circle-space|round circles]] on the [[def-two-sphere|two-sphere]],
> $$
> H_i\big( \Gamma(\mathbf{S}^2), \, \Gamma^0(\mathbf{S}^2); \, \mathbb{Z}_2 \big) \;\cong\; \mathbb{Z}_2
> \qquad \text{for } i = 1, 2, 3 ,
> $$
> with generators $v_1, v_2, v_3$ satisfying $\tau \cap v_3 = v_2$ and $\tau \cap v_2 = v_1$ for the [[def-thom-class|mod two Thom class]] $\tau$.

## Proof

> [!note]- Proof (click to expand)
> [[thm-thom-isomorphism|The Thom isomorphism]] for the disc bundle of a line bundle over a closed surface, with $\mathbb{Z}_2$ coefficients, identifies the [[def-relative-homology|relative homology]] $H_i(\Gamma, \Gamma^0; \mathbb{Z}_2)$ with $H_{i-1}(\mathbb{RP}^2; \mathbb{Z}_2)$, which is $\mathbb{Z}_2$ in degrees $0$, $1$, $2$ and zero elsewhere. That gives the three groups. Under the isomorphism, [[def-cap-product|cap product]] with $\tau$ corresponds to the identity on the base, whence the two relations. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **The generator $v_1$ is concrete and worth holding on to.** It is the family of all circles parallel to a fixed great circle — a single [[def-sweepout|sweepout]] of the sphere, running from a point through the great circle to the antipodal point. The higher classes are families of such families.
> - **Three, and not more, because $\mathbb{RP}^2$ is a surface.** The count is the number of non-zero mod two homology groups of the base, shifted by one. Nothing about geodesics enters, which is why the same computation over $\mathbb{RP}^3$ gives four and predicts a different theorem.
