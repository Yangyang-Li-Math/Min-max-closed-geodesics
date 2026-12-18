---
id: a724bd2a8779
status: proved
type: proposition
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Proposition — The local deformation keeps half the deficit

Half the energy the replacement gains is spent on staying embedded. Half is kept, and that is what the min-max scheme needs.

## Statement

> [!proposition] The local deformation keeps half the deficit
> Let $c_1$ be an arc of $c$ that is not a [[def-geodesic|geodesic]], over $[t_1, t_2]$, with deficit $\alpha = E(c_1) - E(g_{ab}) > 0$. For $\lambda$ small enough and the segment short enough, the [[def-embedded-local-deformation|embedded local deformation]] satisfies
>
> ![[eq-energy-drops-by-half-the-deficit]]

## Proof

> [!note]- Proof (click to expand)
> 1. **The height is controlled by the deficit.** Treating points of $c_1$ as vertices of geodesic triangles over the base $g_{ab}$, [[lem-height-is-bounded-by-the-length-deficit|the height bound]] gives $m^2 \leq 2 (L(c_1)^2 - L(g_{ab})^2)$. Cauchy–Schwarz bounds the squared length by the energy, $L(c_1)^2 \leq (t_2 - t_1) E(c_1)$, with equality for the constant speed geodesic over the same interval, so
> $$
> m^2 \;\leq\; 2 (t_2 - t_1) \big( E(c_1) - E(g_{ab}) \big) \;=\; 2 (t_2 - t_1)\, \alpha .
> $$
> 2. **The metric distortion is controlled by the height.** In [[def-fermi-coordinates|Fermi coordinates]] the true and Euclidean energies differ by at most the ratio of the two bounds, and for small $m$
> $$
> \frac{\cosh^2(\kappa m)}{\cos^2(\kappa m)} \;\leq\; 1 + 12 \kappa^2 m^2 .
> $$
> 3. **Chain the three factors against the gain.** Writing $E_e$ for the Euclidean energy in the chart and using [[lem-puffing-costs-a-bounded-factor-of-energy|the puffing penalty]],
> $$
> \begin{aligned}
> E(\tilde D_{ab}(c)) &\leq \cosh^2(\kappa m) \, E_e(\tilde D_{ab}(c))
>   \;\leq\; (1 + 3\lambda^2)\, \cosh^2(\kappa m)\, E_e(D_{ab}(c)) \\
> &\leq (1 + 3\lambda^2) \, \frac{\cosh^2(\kappa m)}{\cos^2(\kappa m)} \, E(D_{ab}(c))
>   \;\leq\; (1 + 3\lambda^2)(1 + 12\kappa^2 m^2)\, E(D_{ab}(c)) .
> \end{aligned}
> $$
> Both correction factors are bounded by quantities that tend to zero with $\lambda$ and with $m$, and step 1 makes $m$ small when $\alpha$ is; choosing $\lambda$ small enough given $\alpha$ makes the total correction at most $\alpha/2$. Since $E(D_{ab}(c)) = E(c) - \alpha$, the claim follows. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **The order of choices is the argument.** The deficit $\alpha$ is a property of the curve and is fixed first; the height $m$ is then bounded by it; and only afterwards is $\lambda$ chosen. Choosing $\lambda$ first would leave a penalty that no deficit is guaranteed to cover.
> - **The factor of one half is arbitrary and the fact that a fixed fraction survives is not.** Any constant strictly between zero and one would do, and what the min-max scheme uses is only that the surviving fraction does not depend on the curve.
> - **This is the whole price of embeddedness.** The unrepaired construction gains $\alpha$; this one gains $\alpha/2$. Every subsequent estimate is the old one with a factor of two, and no step of the min-max scheme notices.
