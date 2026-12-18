---
id: 962539cf00ec
type: definition
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Definition — The space of round circles on the two-sphere

The finite-dimensional model the infinite-dimensional space collapses onto. Its topology is the whole source of the number three.

## Statement

> [!definition] The space of round circles on the two-sphere
> Inside $\Sigma \mathbf{S}^2$ let $\Gamma(\mathbf{S}^2)$ be the *[[def-geodesic|geodesic]] circles* — the non-empty intersections of $\mathbf{S}^2$ with affine planes — and let $\Delta(\mathbf{S}^2) \subset \Gamma(\mathbf{S}^2)$ be the great circles. Sending a great circle to its normal line through the origin identifies $\Delta(\mathbf{S}^2) \cong \mathbb{RP}^2$, and assigning to each circle its unique parallel great circle gives
> $$
> \pi : \Gamma(\mathbf{S}^2) \longrightarrow \Delta(\mathbf{S}^2) ,
> $$
> which is the disc bundle of the canonical line bundle over $\mathbb{RP}^2$. Write $\Gamma^0(\mathbf{S}^2)$ for the point circles, those of length zero.

## Notes

```geometry
id: circles
src: assets/parallel-circles-and-the-fibre.svg
title: A family of parallel circles, and the fibre it is
placement: both
```

The two readings of one object. On the left, the [circles parallel to a fixed great circle](geom://circles/parallel-circles) sweep the sphere out, beginning and ending at [a point](geom://circles/point-circles). On the right, the same family is [a fibre](geom://circles/fibre) of the projection $\pi$ over [one point of the base](geom://circles/base-point) — and [the two descriptions are the same thing](geom://circles/the-family-is-a-fibre). Its two ends being point circles is why the homology that counts these families has to be taken relative to them.

> [!note]- Notes (click to expand)
> - **The fibre is an interval and the base is a projective plane.** A circle parallel to a fixed great circle is determined by its signed distance from it, and the sign flips with the choice of normal direction — which is exactly why the bundle is the canonical one over $\mathbb{RP}^2$ and not a product. The non-orientability is not incidental; it is what makes the mod two Thom class non-trivial and so what produces the classes.
> - **$\Gamma^0$ is the boundary of the disc bundle**, where the fibre coordinate is extremal and the circle has collapsed. The relative homology of the pair is where the argument lives.
> - **Nothing here is about a metric.** These are the round circles of the standard sphere, used as a model space; the metric under study enters only through the energy defined on it.
