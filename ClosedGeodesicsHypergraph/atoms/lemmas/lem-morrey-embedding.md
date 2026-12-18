---
id: d1ec8c5eb72e
status: proved
type: lemma
references:
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Lemma — Morrey's inequality on the circle

A bound on how far a curve can move between two parameters, in terms of its energy alone. It is the reason a set of curves with bounded energy is equicontinuous, and it is invoked at every point where a limit is extracted.

## Statement

> [!lemma] Morrey's inequality on the circle
> For $f \in W^{1,2}(\mathbf{S}^1, \mathbb{R}^N)$ and $x, y \in \mathbf{S}^1$,
>
> ![[eq-morrey-embedding]]
>
> the middle integral being taken along either arc from $x$ to $y$ and $|x - y|$ its length.

## Proof

> [!note]- Proof (click to expand)
> The first inequality is the fundamental theorem of calculus followed by the triangle inequality: $f(y) - f(x) = \int_x^y f'$, so $|f(x) - f(y)| \leq \int_x^y |f'|$.
>
> The second is the Cauchy–Schwarz inequality applied on the arc from $x$ to $y$, whose length is $|x-y|$, to the pair $|f'|$ and $1$:
> $$
> \left( \int_x^y |f'| \cdot 1 \right)^2 \;\leq\; |x - y| \int_x^y |f'|^2 \;\leq\; |x-y| \int_{\mathbf{S}^1} |f'|^2 ,
> $$
> the last step because the integrand is non-negative and the arc is contained in the circle. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **What it buys is Hölder continuity of exponent one half**, with a constant depending only on the [[def-energy-of-a-curve|energy]]. So a family of curves of bounded energy is equicontinuous, and Arzelà–Ascoli applies to it — which is where every compactness argument in the construction starts.
> - **It is an estimate on oscillation, not on size.** It bounds $|f(x) - f(y)|$ and says nothing about $|f(x)|$; recovering a bound on the curve itself needs the other half of the [[def-sobolev-space-of-curves|Sobolev norm]].
> - The inequality is stated for maps into $\mathbb{R}^N$ rather than into $M$, because it is applied to *differences* of two curves, which leave $M$.
