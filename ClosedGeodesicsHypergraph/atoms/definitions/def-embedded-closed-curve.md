---
id: 1e66a5b84b81
type: definition
---

# Definition — Embedded closed curve

A closed curve that does not meet itself. One extra word against the immersed case, and the entire difficulty of the three geodesics theorem lives in it.

## Statement

> [!definition] Embedded closed curve
> A [[def-closed-curve|closed curve]] $\gamma : \mathbf{S}^1 \to M$ is *embedded* if it is [[def-immersed-closed-curve|immersed]] and injective.

## Notes

> [!note]- Notes (click to expand)
> - **No third condition is needed.** In general an embedded submanifold is required to be an injective immersion that is also a homeomorphism onto its image, and the third clause is not automatic. Here it is: the circle is compact and $M$ is Hausdorff, so a continuous injection out of the circle is a homeomorphism onto its image. The image of an embedded closed curve is therefore a genuine submanifold of $M$ diffeomorphic to a circle.
> - **"Simple" is the same word.** The historical statements — the conjecture, and the theorem as it is usually quoted — say *simple closed geodesic*; the deformation arguments say *embedded*. This network says embedded throughout, because that is the property the deformation is built to preserve, and keeps *simple* only inside the conjecture's own statement.
> - **Injectivity is not preserved by anything obvious.** Neither the geodesic equation nor any energy estimate sees it, and the two curves before and after a shortening step can be $C^0$-close with one embedded and the other not. It is a global condition, and it can be destroyed by a purely local move — which is exactly what [[def-staggered-geodesic-replacement|staggered geodesic replacement]] does, and why it has to be replaced.
> - **The count depends on it.** Counting embedded closed geodesics is a sensible question with the answer three; counting [[def-closed-geodesic|closed geodesics]] as maps is not, since multiple covers make the answer infinite whenever it is not zero.
