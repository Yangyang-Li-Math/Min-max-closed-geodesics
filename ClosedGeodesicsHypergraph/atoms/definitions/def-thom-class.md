---
id: 17c7abf0d7bb
type: definition
---

# Definition — The mod two Thom class

The cohomology class of the disc bundle relative to its boundary that generates everything, and the operation that steps down the ladder of homology classes.

## Statement

> [!definition] The mod two Thom class
> For the disc bundle $\pi : \Gamma(\mathbf{S}^2) \to \Delta(\mathbf{S}^2)$ of [[def-round-circle-space|round circles]], the *mod two Thom class* is the generator
> $$
> \tau \in H^1\big( \Gamma(\mathbf{S}^2), \, \Gamma^0(\mathbf{S}^2); \, \mathbb{Z}_2 \big) ,
> $$
> and [[def-cap-product|cap product]] with it is the map $v \mapsto \tau \cap v$ on [[def-relative-homology|relative homology]], lowering degree by one.

## Notes

> [!note]- Notes (click to expand)
> - **Coefficients are $\mathbb{Z}_2$ because the bundle is not orientable**, and that is also why the count is a count of unoriented curves. Over $\mathbb{Z}$ the Thom class would not exist and the argument would have nothing to cap with.
> - **The cap product is a device for extracting a lower class from a cycle.** That is the only property used: given a cycle representing $v_{k+1}$, capping with $\tau$ produces one representing $v_k$, supported inside the first. Everything about the ordering and the separation of the min-max values comes from that containment.
