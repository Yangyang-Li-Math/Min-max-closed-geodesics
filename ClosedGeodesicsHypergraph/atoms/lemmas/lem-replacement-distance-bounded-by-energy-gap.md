---
id: e84d080ae929
status: proved
type: lemma
references:
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Lemma — Displacement is bounded by the energy it gains

Replacing an arc by the geodesic between its endpoints cannot move it further than the energy it gives up. This is the estimate the third axiom of a curve shortening process is built from, and the reason the construction cannot run away.

## Statement

> [!lemma] Displacement is bounded by the energy it gains
> There is a constant $C$ such that the following holds. Let $I$ be an interval of length at most $2\pi/L$, let $\sigma_1 : I \to M$ be Lipschitz with $|\sigma_1'| \leq L$, and let $\sigma_2 : I \to M$ be the minimising [[def-geodesic|geodesic]] with the same endpoints. Then
>
> ![[eq-replacement-distance-energy]]
>
> the distance being taken in the [[def-sobolev-space-of-curves|Sobolev norm]] on $I$.

## Proof

> [!note]- Proof (click to expand)
> Integrating by parts, and using that $\sigma_1$ and $\sigma_2$ agree at the endpoints of $I$,
> $$
> \kappa \;\equiv\; -2 \int_I \langle \sigma_1 - \sigma_2, \; \sigma_2'' \rangle
> \;=\; \int_I |\sigma_1'|^2 - \int_I |\sigma_2'|^2 - \int_I |(\sigma_1 - \sigma_2)'|^2 .
> $$
> It suffices to bound $|\kappa|$ by half of the last integral.
>
> 1. **The geodesic accelerates only normally.** Since $\sigma_2$ is a geodesic of $M$, its ambient acceleration $\sigma_2''$ is normal, with $|\sigma_2''| \leq |\sigma_2'|^2 \sup_M |A_M| \leq |\sigma_2'|^2/16$ by the [[def-second-fundamental-form|second fundamental form]] bound of the normalisation.
> 2. **Only the normal part of the difference is seen.** As $\sigma_2''$ is normal, $\langle \sigma_1 - \sigma_2, \sigma_2'' \rangle = \langle (\sigma_1 - \sigma_2)^\perp, \sigma_2'' \rangle$, so by [[lem-normal-component-is-quadratic|the quadratic bound on the normal component]],
> $$
> |\langle \sigma_1 - \sigma_2, \sigma_2'' \rangle| \;\leq\; |\sigma_1 - \sigma_2|^2 \, \frac{|\sigma_2'|^2}{16} .
> $$
> 3. **Wirtinger closes it.** The difference $\sigma_1 - \sigma_2$ vanishes at both endpoints of $I$, so [[lem-wirtinger-inequality|Wirtinger's inequality]] applies with the interval length $\operatorname{Length}(I)$, giving $\int_I |\sigma_1 - \sigma_2|^2 \leq (\operatorname{Length}(I)/\pi)^2 \int_I |(\sigma_1 - \sigma_2)'|^2$. Since $|\sigma_2'|$ is constant with $|\sigma_2'| \operatorname{Length}(I) \leq 2\pi$,
> $$
> |\kappa| \;\leq\; \frac{|\sigma_2'|^2}{8} \int_I |\sigma_1 - \sigma_2|^2
> \;\leq\; \frac{\big( |\sigma_2'| \operatorname{Length}(I) \big)^2}{8\pi^2} \int_I |(\sigma_1 - \sigma_2)'|^2
> \;\leq\; \frac12 \int_I |(\sigma_1 - \sigma_2)'|^2 .
> $$
> 4. **Conclusion.** The displayed identity now reads $E(\sigma_1) - E(\sigma_2) = \int_I |(\sigma_1 - \sigma_2)'|^2 + \kappa \geq \tfrac12 \int_I |(\sigma_1 - \sigma_2)'|^2$. Applying Wirtinger once more to the other half of the Sobolev norm,
> $$
> \operatorname{dist}^2(\sigma_1, \sigma_2) \;\leq\; \left( 1 + \Big( \frac{\operatorname{Length}(I)}{\pi} \Big)^2 \right) \int_I |(\sigma_1 - \sigma_2)'|^2 \;\leq\; 2 \left( 1 + \frac{4}{L^2} \right) \big( E(\sigma_1) - E(\sigma_2) \big) ,
> $$
> so $C = 4$ serves for every $L \geq 2$. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **The sources stop one step early.** They bound $|\kappa|$ by half the main term and leave the conclusion to the reader. Step 4 is that conclusion, and it is where the constant becomes explicit: it is $2(1 + (\operatorname{Length}(I)/\pi)^2)$, and the interval length is what makes it a number rather than a parameter.
> - **This is where the exponent comes from.** The left side is a distance *squared* and the right side is an energy *difference*. Nothing about the estimate would survive if either were changed, and the third axiom of a [[def-curve-shortening-process|curve shortening process]] is stated with a square for exactly this reason.
> - **A confirmation of a misprint.** Step 3 uses Wirtinger in the form $\int_I f^2 \leq (\operatorname{Length}(I)/\pi)^2 \int_I (f')^2$ — which is the corrected statement recorded on [[lem-wirtinger-inequality|the Wirtinger card]], not the one printed in the sources. So the sources use the inequality correctly here while stating it wrongly there, which settles which of the two readings was meant.
