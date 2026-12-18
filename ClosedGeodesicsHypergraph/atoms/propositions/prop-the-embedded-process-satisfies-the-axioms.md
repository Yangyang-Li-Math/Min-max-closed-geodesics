---
id: e8d7128f8353
status: proved
type: proposition
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Proposition — The embedded process satisfies the axioms

The four properties again, for the repaired map. Nothing in the min-max scheme has to be revisited, which is the point of having stated the scheme through axioms in the first place.

## Statement

> [!proposition] The embedded process satisfies the axioms
> [[def-embedded-curve-shortening-process|The embedded curve shortening process]] is a [[def-curve-shortening-process|curve shortening process]], and it carries [[def-embedded-closed-curve|embedded]] curves to embedded curves.

## Proof

> [!note]- Proof (click to expand)
> 1. **Homotopy and length.** [[def-embedded-local-deformation|The local deformation]] acts inside a simply connected [[def-fermi-coordinates|Fermi]] patch, so the deformed curve is homotopic to the original. By [[prop-the-local-deformation-keeps-half-the-deficit|the local energy drop]] the [[def-energy-of-a-curve|energy]], and with it the [[def-length-of-a-curve|length]], is non-increasing.
> 2. **Continuity.** The segment endpoints are chosen to depend continuously on the curve, and both [[def-planar-puffing-map|the planar puffing map]] and the geodesic replacement vary continuously with them, so the composition does.
> 3. **Displacement against the energy gap.** The displacement splits into the part contributed by the replacement and the part contributed by the puffing. Both the parameter $\lambda$ and the height $m$ are chosen from the deficit $\alpha$, so the total pointwise displacement is dominated by the energy drop; the modulus $\phi$ the axiom asks for is the resulting function of the fractional change in squared length.
> 4. **Uniform decrease off the geodesics.** A curve at distance at least $\epsilon$ from [[def-immersed-closed-geodesics-of-bounded-length|the geodesics of the curve space]] contains a segment deviating from a minimising geodesic by a uniform amount, so its deficit satisfies $\alpha \geq \alpha_0(\epsilon) > 0$. The local energy drop then gives a uniform $\delta$. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **This is what the axiomatic statement of the scheme bought.** Because the min-max argument consumes only the four properties, replacing the construction is a local edit: the width, the tightening and the extraction of a limit are all unchanged, and none of them is restated.
> - **Embeddedness is an extra conclusion, not one of the four.** No axiom mentions it, and none could — a curve shortening process is defined on a space that contains curves with self-intersections. What the repaired map adds is a property the scheme does not ask for and the counting argument later needs.
