---
id: a8aa0e4f6e68
status: proved
type: lemma
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Lemma — Height is bounded by the length deficit

The bridge between the two currencies of the repair: an arc that is nearly as short as the geodesic below it also stays close to it. Without this the transfer to the surface would have nothing to estimate the metric distortion with.

## Statement

> [!lemma] Height is bounded by the length deficit
> Let $a, b, c$ be the sides of a [[def-geodesic|geodesic]] triangle on a surface whose [[def-sectional-curvature|sectional curvature]] is bounded by $\kappa^2 > 0$, with $L(c) \leq \pi/3\kappa$ and $L(a) + L(b) \leq 2/\kappa$, and let $m$ be the height from the vertex opposite $c$. Then
>
> ![[eq-comparison-triangle-height]]
>
> where $a * b$ is the concatenation of the two other sides.

## Proof

> [!note]- Proof (click to expand)
> By [[thm-alexandrov-comparison|Alexandrov comparison]] it suffices to prove the inequality for a comparison triangle on the model sphere of constant curvature $\kappa^2$, where it is trigonometry. Write $a, b, c$ for the side lengths there and let the altitude $m$ divide $c$ into $c_1 + c_2$.
>
> 1. **The spherical law of cosines applied to the two right triangles** gives $\cos(\kappa a) = \cos(\kappa m)\cos(\kappa c_1)$ and $\cos(\kappa b) = \cos(\kappa m)\cos(\kappa c_2)$, hence
> $$
> \cos(\kappa m) \;=\; \frac{\cos(\kappa a) + \cos(\kappa b)}{\cos(\kappa c_1) + \cos(\kappa c_2)} .
> $$
> 2. **Bound the denominator.** Since $\cos(\kappa c_1) + \cos(\kappa c_2) = 2\cos(\kappa c/2)\cos(\kappa(c_1 - c_2)/2) \leq 2\cos(\kappa c/2)$ and $\cos(\kappa(a-b)/2) \leq 1$,
> $$
> \cos(\kappa m) \;\geq\; \frac{\cos\!\big(\kappa \tfrac{a+b}{2}\big)}{\cos(\kappa c/2)} ,
> \qquad\text{so}\qquad
> 1 - \cos(\kappa m) \;\leq\; \frac{\cos(\kappa c/2) - \cos\!\big(\kappa\tfrac{a+b}{2}\big)}{\cos(\kappa c/2)} .
> $$
> 3. **Expand the numerator.** By sum-to-product it is $2\sin\!\big(\kappa\tfrac{a+b+c}{4}\big)\sin\!\big(\kappa\tfrac{a+b-c}{4}\big)$, which by $\sin x \leq x$ is at most $\tfrac{\kappa^2}{8}\big((a+b)^2 - c^2\big)$. The denominator is at least $\cos(\pi/6) = \sqrt3/2$ because $\kappa c \leq \pi/3$, so
> $$
> 1 - \cos(\kappa m) \;\leq\; \frac{\kappa^2}{4\sqrt3} \big( (a+b)^2 - c^2 \big) .
> $$
> 4. **Convert the left side.** Since $\kappa m \leq \kappa(a+b) \leq 2$, the Taylor bound gives $1 - \cos(\kappa m) \geq \tfrac{(\kappa m)^2}{2}\big(1 - \tfrac{(\kappa m)^2}{12}\big) \geq \tfrac{\kappa^2 m^2}{3}$. Combining,
> $$
> m^2 \;\leq\; \frac{\sqrt3}{4} \big( (a+b)^2 - c^2 \big) \;\leq\; 2 \big( (a+b)^2 - c^2 \big) . \qquad \square
> $$

## Notes

> [!note]- Notes (click to expand)
> - **The constant that comes out is $\sqrt3/4$ and the constant claimed is $2$.** The slack is deliberate: what the transfer uses is the shape of the bound, and a sharper constant would propagate through nothing.
> - **Both hypotheses are used and neither is cosmetic.** The bound on $L(c)$ keeps the denominator of step 3 away from zero; the bound on $L(a) + L(b)$ keeps $\kappa m$ inside the range where the Taylor estimate of step 4 holds. Drop either and the inequality fails at large scale, which is why the deformation is local.
> - **This converts a length deficit into a height, and the transfer needs a height.** The metric in [[def-fermi-coordinates|Fermi coordinates]] differs from the Euclidean one by a factor depending only on the distance from the axis, so the maximum height of the replaced arc is exactly the quantity the distortion is measured by.
