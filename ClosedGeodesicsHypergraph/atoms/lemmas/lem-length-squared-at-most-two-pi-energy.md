---
id: 45cf2a5553b8
status: proved
type: lemma
references:
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Lemma — Length squared is at most two pi times energy

The bridge between the functional the theorem is about and the functional the construction deforms. Its equality case is the more useful half, and it is what every reparametrisation step in the argument is buying.

## Statement

> [!lemma] Length squared is at most two pi times energy
> For every $W^{1,2}$ [[def-closed-curve|closed curve]] $\sigma : \mathbf{S}^1 \to M$,
>
> ![[eq-length-energy-inequality]]
>
> where $\operatorname{Length}$ is the [[def-length-of-a-curve|length]] and $E$ the [[def-energy-of-a-curve|energy]]. Equality holds if and only if
>
> ![[eq-constant-speed]]
>
> that is, if and only if $\sigma$ has [[def-reparametrisation|constant speed]].

## Proof

> [!note]- Proof (click to expand)
> Apply the Cauchy–Schwarz inequality on $\mathbf{S}^1$, which has total measure $2\pi$, to the pair of functions $|\sigma'|$ and $1$:
> $$
> \left( \int_{\mathbf{S}^1} |\sigma'| \cdot 1 \right)^2 \;\leq\; \left( \int_{\mathbf{S}^1} 1^2 \right) \left( \int_{\mathbf{S}^1} |\sigma'|^2 \right) \;=\; 2\pi \, E(\sigma) .
> $$
> This is the inequality. Equality in Cauchy–Schwarz holds exactly when the two functions are proportional almost everywhere, so exactly when $|\sigma'|$ is almost everywhere equal to some constant $c$. Integrating that identity over $\mathbf{S}^1$ gives $\operatorname{Length}(\sigma) = 2\pi c$, which identifies $c$ as $\operatorname{Length}(\sigma)/(2\pi)$. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **The equality case is why the construction reparametrises.** The min-max scheme is run on energy; the axioms of a [[def-curve-shortening-process|curve shortening process]] are stated in length; the two can be exchanged only where this is an equality. Restoring constant speed after each replacement is restoring that exchange rate, and every estimate that passes from one functional to the other does so at a point where the curve has just been reparametrised.
> - **It is used in both directions.** Downward, to convert a drop in energy into a drop in length; upward, to convert a bound on length into a bound on energy. The second direction needs the equality case, and would be false without it.
> - The inequality alone is soft — it holds for any measure space and any integrable function. What is specific to curves is the identification of the equality case with a geometric condition on the parametrisation.
