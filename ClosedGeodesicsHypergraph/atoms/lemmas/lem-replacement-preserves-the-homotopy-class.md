---
id: e093581a5c42
status: proved
type: lemma
references:
  - "[[ref-colding-minicozzi|Colding & Minicozzi, A course in minimal surfaces]]"
---

# Lemma — Replacement preserves the homotopy class of a sweepout

Applying the construction slice by slice must return a sweepout in the same class, or the min-max value it is being compared against is a different number. Both homotopies are explicit, and both have to survive the degenerate slices.

## Statement

> [!lemma] Replacement preserves the homotopy class of a sweepout
> Let $\gamma$ be a [[def-sweepout|sweepout]] with $\max_t E(\gamma(\cdot, t)) \leq L$, and let $\gamma_e$ and $\tilde\gamma_e$ be given by applying the first two steps of [[def-staggered-geodesic-replacement|staggered geodesic replacement]] to each slice. Then $\gamma$, $\gamma_e$ and $\tilde\gamma_e$ are homotopic through sweepouts.

## Proof

> [!note]- Proof (click to expand)
> **From $\gamma$ to $\gamma_e$.** For points at distance at most $4\pi$ let $H(x,y) : [0,1] \to M$ be the minimising [[def-geodesic|geodesic]] from $x$ to $y$, which exists and is unique because the balls in question are [[def-strictly-geodesically-convex-ball|strictly geodesically convex]]. Then
> $$
> F(x, t, s) \;=\; H\big( \gamma(x,t), \, \gamma_e(x,t) \big)(s)
> $$
> is a homotopy with $F(\cdot,\cdot,0) = \gamma$ and $F(\cdot,\cdot,1) = \gamma_e$.
>
> **From $\gamma_e$ to $\tilde\gamma_e$.** For each $t$ with $\operatorname{Length}(\gamma_e(\cdot,t)) > 0$ write $\gamma_e(\cdot,t) = \tilde\gamma_e(\cdot,t) \circ P_t$, with $P_t$ a monotone [[def-reparametrisation|reparametrisation]] of the circle fixing $x_0$. It is continuous, and continuous in $t$ by [[lem-replacement-map-is-continuous|the continuity of the replacement map]]. Since $x \mapsto (1-s) P_t(x) + s x$ is a homotopy from $P_t$ to the identity,
> $$
> G(x, t, s) \;=\; \tilde\gamma_e\big( (1-s) P_t(x) + s x, \; t \big)
> $$
> is a homotopy with $G(\cdot,\cdot,0) = \gamma_e$ and $G(\cdot,\cdot,1) = \tilde\gamma_e$. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **The degenerate slices are where a careless homotopy breaks.** At a slice of length zero the reparametrisation $P_t$ is not defined — there is no arclength to reparametrise by. The second homotopy is written so that it does not need $P_t$ to exist there: $G$ is defined by evaluating $\tilde\gamma_e$, which is the constant map at such a $t$, and the formula returns that constant whatever is substituted for $P_t(x)$. Writing the homotopy the other way round, as a path in the space of reparametrisations, would not extend.
> - **This is the only place the sweepout's endpoints matter to the construction.** Everywhere else a sweepout is treated slice by slice; here the two collapsed ends are the obstruction, and handling them is what makes the whole family, rather than each of its slices, land in the right class.
