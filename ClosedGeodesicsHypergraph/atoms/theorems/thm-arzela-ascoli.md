---
id: 2bd4e0bfb75a
status: cited
type: theorem
cited: true
references:
  - "plain citation: standard, e.g. Rudin, Principles of Mathematical Analysis, Theorem 7.25"
---

# Theorem — Arzelà–Ascoli

Imported, not proved here. Equicontinuous and uniformly bounded families of maps are precompact in the uniform topology. Every extraction of a limit curve in this network is an application of it.

## Statement

> [!theorem] Arzelà–Ascoli
> Let $X$ be compact and let $\mathcal{F}$ be a family of continuous maps $X \to Y$ into a compact metric space which is equicontinuous. Then every sequence in $\mathcal{F}$ has a uniformly convergent subsequence.

## Notes

> [!note]- Notes (click to expand)
> - **The equicontinuity always comes from the same place**: [[lem-morrey-embedding|Morrey's inequality]] turns a bound on [[def-energy-of-a-curve|energy]] into a Hölder bound with a uniform constant. So "bounded energy" is the hypothesis and this theorem is what converts it.
> - Uniform convergence is weaker than the convergence the estimates are stated in, and closing that gap is what the displacement axiom of a [[def-curve-shortening-process|curve shortening process]] is for.
