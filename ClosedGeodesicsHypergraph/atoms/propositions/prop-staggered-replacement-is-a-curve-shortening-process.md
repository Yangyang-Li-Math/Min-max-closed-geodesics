---
id: 84d7f46afa8f
status: proved
type: proposition
references:
  - "[[ref-birkhoff|Birkhoff, Dynamical systems with two degrees of freedom]]"
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Proposition — Staggered replacement is a curve shortening process

The four axioms, verified for the one construction anybody writes down. After this the argument never opens the construction again.

## Statement

> [!proposition] Staggered replacement is a curve shortening process
> [[def-staggered-geodesic-replacement|Staggered geodesic replacement]] is a [[def-curve-shortening-process|curve shortening process]] on [[def-piecewise-geodesic-curve-space|the space of piecewise geodesic closed curves]].

## Proof

> [!note]- Proof (click to expand)
> 1. **Homotopy and length.** A minimising [[def-geodesic|geodesic]] is no longer than the arc it replaces and is homotopic to it through the geodesic homotopy between them, and a [[def-reparametrisation|reparametrisation]] changes neither [[def-length-of-a-curve|length]] nor homotopy class. So $\Psi$ maps the curve space to itself, $\operatorname{Length}(\Psi(\gamma)) \leq \operatorname{Length}(\gamma)$, and $\Psi(\gamma)$ is homotopic to $\gamma$.
> 2. **Continuity.** [[lem-replacement-map-is-continuous|The continuity of the replacement map]] is stated for the first two steps. Steps three and four are the first two applied to the partition $\{x_{2j+1}\}$ in place of $\{x_{2j}\}$, with $\tilde\gamma_e$ in place of $\gamma$; its hypothesis, an energy bound of $L$, holds because step 1 does not increase energy. So the same statement applies to them, and the composition of continuous maps is continuous.
> 3. **Displacement against the energy gap.** Applying [[lem-replacement-distance-bounded-by-energy-gap|the displacement estimate]] on each of the $L$ intervals of the first step, and passing between the two functionals with [[lem-length-squared-at-most-two-pi-energy|the exchange inequality]] at the two ends where the speed is constant,
> $$
> \operatorname{dist}^2(\gamma, \gamma_e) \;\leq\; 2\pi L^2 C \left( \frac{\operatorname{Length}^2(\gamma) - \operatorname{Length}^2(\Psi(\gamma))}{\operatorname{Length}^2(\Psi(\gamma))} \right) ,
> $$
> using $\operatorname{Length}(\Psi(\gamma)) \leq 2\pi L$. For the reparametrisation half, write $\gamma_e = \tilde\gamma_e \circ P$; since $|\tilde\gamma_e'|$ is constant away from the breaks and $\int P' = 2\pi$,
> $$
> \int_{\mathbf{S}^1} (P' - 1)^2 \;=\; 2\pi \, \frac{E(\gamma_e) - E(\tilde\gamma_e)}{E(\tilde\gamma_e)} \;\leq\; 2\pi \, \frac{\operatorname{Length}^2(\gamma) - \operatorname{Length}^2(\Psi(\gamma))}{\operatorname{Length}^2(\Psi(\gamma))} ,
> $$
> so the reparametrisation is near the identity exactly when the energy barely dropped; [[lem-wirtinger-inequality|Wirtinger's inequality]] converts this into a bound on $\operatorname{dist}(\gamma_e, \tilde\gamma_e)$, splitting the circle into the points near a break — few, handled by $|\tilde\gamma_e'| \leq L$ — and the rest, where $\tilde\gamma_e$ is a geodesic and $|\tilde\gamma_e''| \leq L^2/16$ makes its velocity Lipschitz. Steps three and four are this estimate applied to the shifted partition, exactly as in the continuity argument, and contribute a second term of the same form. Together these give a continuous $\phi$ with $\phi(0) = 0$ as the axiom asks.
> 4. **Uniform decrease off the geodesics.** Let $\gamma_j$ satisfy $E(\Psi(\gamma_j)) \geq E(\gamma_j) - 1/j$. The curve space is compact, so a subsequence converges to some $\gamma$; by axioms 2 and 3 already proved, $\Psi(\gamma) = \gamma$. A fixed point has no break and no reparametrisation defect, so it lies in [[def-immersed-closed-geodesics-of-bounded-length|the geodesics of the curve space]]. Hence no sequence staying a fixed distance from them can have its energy drop tend to zero, which is the axiom. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **Axiom 4 is proved by contradiction and gives no rate.** What comes out is the existence of $\delta$ for each $\epsilon$, with no formula, because the argument runs through compactness. That is enough for the min-max scheme, which only ever asks whether some $\delta$ exists.
> - **The fourth axiom is where the two passes earn their keep.** A fixed point of a single pass need only be unbroken at the points that pass leaves alone; a fixed point of both is unbroken everywhere. Without staggering, axiom 4 would be false and the whole scheme would stall on curves that are broken exactly at the partition.
