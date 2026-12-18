---
id: 543ced412a18
type: definition
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Definition — The embedded curve shortening process

The unrepaired construction with its replacements swapped out. Same four steps, same partition; only what happens on each interval has changed.

## Statement

> [!definition] The embedded curve shortening process
> Substituting [[def-global-embedded-deformation|the global embedded deformation]] $\tilde D$ for the plain [[def-geodesic|geodesic]] replacements in the first and third steps of [[def-staggered-geodesic-replacement|staggered geodesic replacement]] gives a map
> $$
> \tilde\Psi : \Lambda \longrightarrow \Lambda
> $$
> on [[def-piecewise-geodesic-curve-space|the space of piecewise geodesic closed curves]], which carries [[def-embedded-closed-curve|embedded]] curves to embedded curves.

## Notes

> [!note]- Notes (click to expand)
> - **Only the replacement changed.** The staggering, the partition, the reparametrisations and the whole min-max scheme built on the map are untouched; what was swapped is the answer to "what goes on this interval".
> - **The cost is a factor of two in one estimate**, since the local step now keeps half the deficit instead of all of it. Every constant downstream absorbs it and no structure does.
