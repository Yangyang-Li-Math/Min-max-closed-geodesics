---
id: 56d7375f7766
status: proved
type: lemma
references:
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Lemma — Wirtinger's inequality

Control of a function by its derivative, once it is pinned to zero at both ends. It is what converts every energy estimate in the construction into a distance estimate.

## Statement

> [!lemma] Wirtinger's inequality
> Let $L > 0$ and let $f$ be $W^{1,2}$ on $[0, \pi L]$ with $f(0) = f(\pi L) = 0$. Then
>
> ![[eq-wirtinger-inequality]]
>
> with equality if and only if $f(t) = a \sin(t/L)$ for a constant $a$.

## Proof

> [!note]- Proof (click to expand)
> The functions $\sin(nt/L)$, $n \geq 1$, are an orthogonal basis of the $W^{1,2}$ functions on $[0, \pi L]$ vanishing at both ends. Writing $f = \sum_{n \geq 1} a_n \sin(nt/L)$,
> $$
> \int_0^{\pi L} f^2 = \frac{\pi L}{2} \sum_{n \geq 1} a_n^2 ,
> \qquad
> \int_0^{\pi L} (f')^2 = \frac{\pi L}{2} \sum_{n \geq 1} \frac{n^2}{L^2} \, a_n^2 .
> $$
> Since $n^2 \geq 1$ for every term, the second sum is at least $L^{-2}$ times the first, which is the inequality. Equality forces $a_n = 0$ for all $n \geq 2$, leaving $f(t) = a_1 \sin(t/L)$. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **The hypothesis is what fixes the constant.** Vanishing at both ends of an interval of length $\pi L$ is exactly what makes $L^2$ sharp; on a shorter interval the constant improves, and with no boundary condition the inequality is false, since a non-zero constant function has zero derivative.
> - **Where the boundary condition comes from in the argument.** It is never available for free. Each application first subtracts something: a difference of two curves that agree at a break point, or a difference of a curve and its reparametrisation at the one point the reparametrisation fixes. Arranging that a comparison vanishes somewhere is the recurring move, and this lemma is the reason for it.
> - **A misprint in the sources.** They state the inequality as $\int_0^L f^2 \leq L^2 \int_0^L (f')^2$ "provided $f(0) = f(\pi L) = 0$", which is inconsistent: the hypothesis is about the interval $[0, \pi L]$ and the integrals are over $[0, L]$. The equality case they record, $f(t) = a\sin(t/L)$, vanishes at $0$ and $\pi L$ and settles which reading is meant — the interval is $[0, \pi L]$, as stated here. With the limits as printed the constant would be wrong by a factor of $\pi^2$.
