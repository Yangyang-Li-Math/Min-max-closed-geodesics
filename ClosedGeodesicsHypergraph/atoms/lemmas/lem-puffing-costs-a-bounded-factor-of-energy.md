---
id: ffdb294635e9
status: proved
type: lemma
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Lemma — Puffing costs a bounded factor of energy

Clearing the tube is not free, but the bill is a multiplicative constant that can be made as close to one as wanted. That is what lets it be paid out of the energy the replacement gains.

## Statement

> [!lemma] Puffing costs a bounded factor of energy
> The [[def-planar-puffing-map|planar puffing map]] increases the Euclidean [[def-energy-of-a-curve|energy]] of a curve by at most a factor $(1 + 3\lambda^2)$:
> $$
> E\big( D_{ab}^*(c) \big) \;\leq\; (1 + 3\lambda^2) \, E(c) .
> $$

## Proof

> [!note]- Proof (click to expand)
> The chart is conformal, so the Euclidean metric is $\rho^2 (du^2 + dv^2)$ with
> $$
> \rho^2 \;=\; \frac{|z-a|^2 |z-b|^2}{|a-b|^2} \;=\; \frac{|a-b|^2 e^{2u}}{\big( 1 + e^{2u} + 2 e^u \cos v \big)^2} .
> $$
> The cost therefore splits into the change of $\rho$ and the change of coordinate speed, and the two are estimated separately.
>
> 1. **Coordinate speed does not increase.** $|\Phi_\lambda'| \leq 1$ everywhere, so $(u')^2 + (\Phi_\lambda'(v) v')^2 \leq (u')^2 + (v')^2$.
> 2. **The conformal factor changes only where $v$ moved.** If $v$ is moved then $\Phi_\lambda(v)$ lands in $(\lambda/2, \lambda]$ or $[2\pi - \lambda, 2\pi - \lambda/2)$, so $\cos \Phi_\lambda(v) \geq \cos\lambda$. Taking $|p - a| \leq |p - b|$ without loss of generality, so that $e^u \leq 1$,
> $$
> \frac{|q-a|^2}{|p-a|^2} \;=\; \frac{1 + e^{2u} + 2e^u \cos v}{1 + e^{2u} + 2e^u \cos \Phi_\lambda(v)} \;\leq\; \frac{1 + e^{2u} + 2e^u}{1 + e^{2u} + 2e^u \cos\lambda} \;\leq\; \frac{1}{\cos^2 \lambda} ,
> $$
> where $q = D_{ab}^*(p)$. Hence lengths are stretched by at most $1/\cos\lambda \leq 1 + \lambda^2$.
> 3. **Combine.** Energy is quadratic in length, so $E(D_{ab}^*(c)) \leq (1+\lambda^2)^2 E(c) \leq (1 + 3\lambda^2) E(c)$. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **The penalty is second order in $\lambda$ and the gain is not.** Replacing a non-geodesic arc by the straight segment produces a fixed deficit $\alpha > 0$ that does not depend on $\lambda$ at all; the penalty is $3\lambda^2$ times the energy. So $\lambda$ can be chosen after $\alpha$ is known, and the net change is still a strict decrease. That ordering — deficit first, then $\lambda$ — is the whole argument.
> - **Nothing here is about the surface.** The lemma is a computation in the plane with an explicit conformal factor. Everything geometric happens in the transfer.
