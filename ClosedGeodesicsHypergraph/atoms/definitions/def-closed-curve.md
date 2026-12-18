---
id: 6e4b8124a866
type: definition
---

# Definition — Closed curve

The object everything here is about. Two things about it are easy to get wrong, and both are settled by the definition being a map out of the circle.

## Statement

> [!definition] Closed curve
> Let $M$ be a smooth manifold. A *closed curve* in $M$ is a continuous map
> $$
> \gamma : \mathbf{S}^1 \longrightarrow M .
> $$
> It is called $C^k$, Lipschitz, or $W^{1,2}$ according as the map is.

## Notes

> [!note]- Notes (click to expand)
> - **A curve is the map, not the image.** If $c$ is a closed curve, then $t \mapsto c(2t)$ is a *different* closed curve with the same image. The distinction is not pedantry here: an existence statement that produces a closed geodesic has produced nothing new if what it produces is a double cover of one already known, and separating those two outcomes is a real step of the argument.
> - **"Closed" is about the domain, not about the image.** It says the curve has no endpoints — the domain is a circle, so the curve returns to where it started with no distinguished starting point. It does not say the image is a closed subset of $M$. (It happens to be, since the circle is compact, but that is a consequence and not the meaning.)
> - **No regularity is built in.** The definition asks only for continuity, and each use adds what it needs: the min-max construction works with $W^{1,2}$ curves, the shortening map with piecewise geodesic ones, and only the geodesics that come out at the end are smooth. Fixing the regularity here would rule out most of the objects the argument passes through.
