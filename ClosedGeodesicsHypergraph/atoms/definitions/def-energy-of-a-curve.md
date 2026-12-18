---
id: 54a077fc6d34
type: definition
---

# Definition — Energy of a curve

The functional every deformation in this argument decreases. It is not what the theorem is about, and choosing it over length is the first real decision the construction makes.

## Statement

> [!definition] Energy of a curve
> For a $W^{1,2}$ [[def-closed-curve|closed curve]] $\sigma : \mathbf{S}^1 \to M$,
>
> ![[eq-energy-of-a-curve]]
> For a family $\sigma : \mathbf{S}^1 \times [0,1] \to M$ the energy of the slice at $t$ is $E(\sigma(\cdot, t)) = \int_{\mathbf{S}^1} |\partial_x \sigma(x,t)|^2 \, dx$.

## Notes

> [!note]- Notes (click to expand)
> - **It is not invariant under [[def-reparametrisation|reparametrisation]], and that is the point.** Among all reparametrisations of a given curve, energy is smallest exactly at constant speed. So energy sees a direction that [[def-length-of-a-curve|length]] is blind to, and a deformation can decrease it there.
> - **The price is that it is not what is being counted.** A theorem about closed geodesics is a theorem about a geometric object; energy depends on the parametrisation. The construction pays that price and buys it back by reparametrising to constant speed after every step, which is where the two functionals agree again.
> - It is the square of the first term of the [[def-sobolev-space-of-curves|Sobolev norm]], which is why $W^{1,2}$ is the space this is defined on and no smaller one will do.
