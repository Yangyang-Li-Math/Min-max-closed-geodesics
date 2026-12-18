---
id: 275ea8123c19
type: definition
references:
  - "[[ref-ballmann|Ballmann, Der Satz von Lusternik und Schnirelmann]]"
---

# Definition — The global embedded deformation

The local repair performed over the whole curve, and over a whole family of curves at once. Two things have to be arranged for that: the endpoints must move continuously, and the degenerate slices must be left alone.

## Statement

> [!definition] The global embedded deformation
> Applying [[def-embedded-local-deformation|the embedded local deformation]] over small segments in turn, with the endpoints $a$ and $b$ of each segment chosen to depend continuously on the curve — for instance at equal fractions of its [[def-energy-of-a-curve|energy]] — yields a deformation $\tilde D$ of the space of [[def-embedded-closed-curve|embedded]] [[def-closed-curve|closed curves]]. Applied slice by slice to a [[def-sweepout|sweepout]], it acts trivially on the degenerate point slices and continuously in the parameter, so it carries a sweepout of embedded curves to another one.

## Notes

> [!note]- Notes (click to expand)
> - **Continuity of the endpoints is a choice, not a fact.** The local deformation depends on $a$ and $b$; if they jumped as the curve varied, $\tilde D$ would too. Cutting at equal fractions of energy is one way to make them vary continuously, and any other continuous rule would serve.
> - **The point slices are why the construction survives at the ends of a sweepout.** A collapsed curve has no arc to replace, so the deformation is the identity there — which is what a homotopy of sweepouts requires, since a sweepout's ends must stay points.
> - **The result is a sweepout of embedded curves with strictly smaller maximal energy.** That is the object the topological argument consumes, and every property of it traces back to [[prop-the-local-deformation-keeps-half-the-deficit|the local energy drop]].
