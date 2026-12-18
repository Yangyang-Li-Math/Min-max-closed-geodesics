---
type: notation
---
# Notation

Every symbol this network uses, with the card that defines it.

## The cast — role letters

Recurring roles have fixed letters, network-wide. Graduation translates a
source's lettering into this cast exactly as it translates terminology; a
card's Notes may record the source's original letters.

| Letter | Role |
|---|---|
| $M$, $(M, g)$ | the manifold under study — a surface, and for the main theorem a two-sphere |
| $\gamma$, $c$, $\sigma$ | closed curves in $M$; $\sigma$ also a sweepout, whose slices are $\sigma(\cdot, t)$ |
| $\alpha$ | a path with endpoints — never a closed curve |
| $t$ | the sweepout parameter; also the curve parameter where no sweepout is in play |
| $L$ | the number of break points, and the Lipschitz bound — the same integer, deliberately |
| $E$, $W$ | energy; width. $W^{1,2}$ with a superscript is always the Sobolev space |

## Terminology

One word per concept. Where a source uses another, the card's Notes record it.

| This network | Not | Why |
|---|---|---|
| embedded | simple | The sources use both for a closed curve without self-intersections — the historical statements say *simple*, the deformation arguments say *embedded*. One word, and it is the one the deformation is built to preserve. The conjecture card keeps *simple* inside its Statement, because that is the wording the question was asked in. |
| piecewise geodesic | piecewise linear | There is no linear structure on $M$; the sources' *linear map from $x$ to $y$* is the minimising geodesic. |

## Ground notions

Declared primitives. They are used without a card, deliberately: each is
standard, none is specific to this argument, and carding them would mean
carding all of Riemannian geometry to reach the first statement that is
actually about closed geodesics.

| Notion | Read as |
|---|---|
| smooth manifold; surface | a surface is a smooth manifold of dimension two |
| Riemannian metric $g$; Riemannian manifold $(M, g)$ | a smoothly varying inner product on the tangent spaces |
| tangent space; $\gamma'$ | the velocity of a curve is a tangent vector |
| Levi-Civita connection $\nabla$ | the unique torsion-free metric connection — the derivative in $\nabla_{\gamma'}\gamma'$ |
| curvature tensor $R$ | the tensor sectional curvature is read off from |
| $\exp_p$ | the exponential map at a point |
| $\rho$ | a conformal factor |
| $\cosh$, $\arctan$, $\ln$, $\pmod$, $\cong$ | standard functions and relations |
| $\subset$, $\supset$, $\hookrightarrow$, $\cap$, $\otimes$ | containment, inclusion of pairs, cap product, tensor product |
| $\ell$, $\equiv$ | letters local to a single proof: an arc length, a naming sign |
| $\iota$, $d\iota$ | an embedding and its differential |
| $\langle\ ,\ \rangle$ | the Euclidean inner product of $\mathbb{R}^N$ |
| $\mathbb{R}^N$, $\mathbb{R}^3$ | Euclidean space with its standard metric |
| homotopy; homotopy class | of maps, and of families of maps |
| Cauchy–Schwarz inequality | on a measure space, together with its equality case |
| spherical law of cosines | on the model surface of constant curvature |
| weak derivative | the derivative the Sobolev norm is written with |

## The table — notation with its defining card

| Notation | Meaning | Card |
|---|---|---|
| closed curve | a map out of the circle — the map, not its image | [[def-closed-curve]] |
| geodesic | $\nabla_{\gamma'}\gamma' = 0$ | [[def-geodesic]] |
| closed geodesic | a closed curve that is a geodesic, smoothly at the closing point | [[def-closed-geodesic]] |
| immersed | $\gamma' \neq 0$ everywhere; self-intersections permitted | [[def-immersed-closed-curve]] |
| embedded | immersed and injective — *simple* in the historical statements | [[def-embedded-closed-curve]] |
| $\mathbf{S}^2$; two-sphere | the round two-sphere; any surface diffeomorphic to it | [[def-two-sphere]] |
| convex surface | the smooth boundary of a compact convex body in $\mathbb{R}^3$ | [[def-convex-surface]] |
| isometric embedding | pulls the ambient metric back to $g$ — infinitesimal, not distance-preserving | [[def-isometric-embedding]] |
| $\operatorname{dist}_M$ | Riemannian distance: the infimum of lengths of paths inside $M$ | [[def-riemannian-distance]] |
| $|x - y|$ | the ambient Euclidean distance, always at most $\operatorname{dist}_M(x,y)$ | [[lem-chord-at-most-intrinsic-distance]] |
| $A$, $A_M$ | second fundamental form of a submanifold | [[def-second-fundamental-form]] |
| $v^\perp$ | the component of a vector normal to the submanifold | [[def-second-fundamental-form]] |
| $K$ | sectional curvature — Gauss curvature on a surface; the sources also write $\mathrm{Riem}_M$ and $\kappa^2$ | [[def-sectional-curvature]] |
| $\operatorname{inj} M$ | injectivity radius | [[def-injectivity-radius]] |
| strictly geodesically convex | unique minimising geodesic between any two points, lying inside | [[def-strictly-geodesically-convex-ball]] |
| normalised | the three ambient bounds fixed once as a choice of scale | [[def-normalised-isometric-embedding]] |
| $\kappa$ | the curvature scale, $\kappa^2 = \max_M \lvert K \rvert$ | [[def-fermi-coordinates]] |
| $(u,v)$, $f(z)$ | Apollonian coordinates and the map defining them | [[def-apollonian-coordinates]] |
| $\Phi_\lambda$, $g_\beta$, $\lambda$ | the puffing transformation, its smoothing, its parameter | [[def-puffing-transformation]] |
| $D_{ab}^*$ | the planar puffing map | [[def-planar-puffing-map]] |
| $D_{ab}$, $\tilde D_{ab}$, $g_{ab}$ | geodesic replacement, the repaired one, the geodesic it inserts | [[def-embedded-local-deformation]] |
| $\tilde D$ | the global embedded deformation | [[def-global-embedded-deformation]] |
| $\tilde\Psi$ | the embedded curve shortening process | [[def-embedded-curve-shortening-process]] |
| $(x,y)$ | Fermi coordinates along a geodesic | [[def-fermi-coordinates]] |
| $\alpha$ | the energy deficit of an arc against the geodesic below it | [[prop-the-local-deformation-keeps-half-the-deficit]] |
| $m$ | the height of an arc above the geodesic below it | [[lem-height-is-bounded-by-the-length-deficit]] |
| $\operatorname{Length}$ | length of a curve | [[def-length-of-a-curve]] |
| $E$ | energy of a curve | [[def-energy-of-a-curve]] |
| $P$ | a reparametrisation of the circle; constant speed means $|\sigma'|$ constant | [[def-reparametrisation]] |
| $W^{1,2}(\mathbf{S}^1, M)$ | the Sobolev space of curves, and the norm distances are taken in — written with double bars, never with a pipe | [[def-sobolev-space-of-curves]] |
| $f$, $h$ | a map into $\mathbb{R}^N$ — a curve, or a difference of two curves | [[lem-morrey-embedding]] |
| $\Lambda$ | the space of piecewise geodesic closed curves with $L$ breaks | [[def-piecewise-geodesic-curve-space]] |
| $G$ | the immersed closed geodesics inside $\Lambda$ | [[def-immersed-closed-geodesics-of-bounded-length]] |
| $\Psi$ | a curve shortening process; and the staggered replacement map | [[def-curve-shortening-process]] |
| $\gamma_e$, $\tilde\gamma_e$, $\tilde\gamma_o$ | the intermediate curves of the four steps | [[def-staggered-geodesic-replacement]] |
| $x_j$ | the $2L$ evenly spaced partition points of the circle | [[def-staggered-geodesic-replacement]] |
| $\Omega$ | the sweepouts of a Riemannian two-sphere | [[def-sweepout]] |
| $\Omega_{\hat\sigma}$ | the sweepouts homotopic to $\hat\sigma$ through sweepouts | [[def-width]] |
| $W$ | the width of a homotopy class of sweepouts | [[def-width]] |
| $\operatorname{dist}$ | distance in the $W^{1,2}$ norm on curves | [[def-curve-shortening-process]] |
| $\phi$ | the modulus in the displacement axiom | [[def-curve-shortening-process]] |
| $C$ | a constant whose value is stated where it is proved | [[eq-replacement-distance-energy]] |
| $\sigma_1$, $\sigma_2$ | a curve and the minimising geodesic replacing it | [[lem-replacement-distance-bounded-by-energy-gap]] |
| $I$ | an interval of the partition of the circle | [[lem-replacement-distance-bounded-by-energy-gap]] |
| tight | of a sequence of sweepouts: almost-maximal slices are almost geodesics | [[def-tight-sweepout-sequence]] |
| $H_i(X, A)$, $H^i(X, A)$ | relative homology and cohomology, always with $\mathbb{Z}_2$ coefficients | [[def-relative-homology]] |
| $\frown$ | cap product | [[def-cap-product]] |
| degree | of a map between closed manifolds of equal dimension | [[def-degree-of-a-map]] |
| deformation retract | a subspace the whole space squeezes onto, fixed throughout | [[def-deformation-retract]] |
| normal bundle; tubular neighbourhood | a collar around a submanifold and the bundle that shapes it | [[def-normal-bundle-and-tubular-neighbourhood]] |
| winding number | of a closed curve in an annulus | [[def-winding-number]] |
| $h_i$ | a partition of unity | [[def-partition-of-unity]] |
| $h(M)$ | the isoperimetric constant of a closed surface | [[def-cheeger-isoperimetric-constant]] |
| $\Sigma M$, $\Sigma^l M$, $\Lambda M$ | unparameterized embedded closed curves, a sublevel set, the parameterized space | [[def-unparameterized-curve-space]] |
| $\Gamma(\mathbf{S}^2)$, $\Delta(\mathbf{S}^2)$, $\Gamma^0(\mathbf{S}^2)$, $\pi$ | round circles, great circles, point circles, and the bundle projection | [[def-round-circle-space]] |
| $\tau$ | the mod two Thom class; $\tau \cap v$ is cap product | [[def-thom-class]] |
| $l(v)$ | the min-max value of a homology class | [[def-relative-minmax-value]] |
| $v_1$, $v_2$, $v_3$ | the three generators of the relative homology | [[lem-thom-isomorphism-for-the-circle-bundle]] |
| $G(l)$ | the embedded closed geodesics of energy $l$ | [[thm-the-deformation-pushes-sublevel-sets-down]] |
| bumpy | all closed geodesics non-degenerate, hence isolated | [[def-bumpy-metric]] |
| $\mathbf{S}^1$, $\mathbf{S}^2$ | the circle; the two-sphere | — |
| $\pi$ | the constant — never a projection or a homotopy group in this network | — |
| $\epsilon$, $\delta$ | a tolerance and the threshold it buys, in that order, always | — |
| $\longrightarrow$ | a map, written long where its source and target are displayed | — |

## Displayed formulas

Equation cards: a formula written once, displayed wherever it is used. A row
here is not a symbol — the symbols belong to the table above — it is an index
of what is written where, so that changing a formula is a change with a known
blast radius.

| Formula | Card | Displayed by |
|---|---|---|
| length of a curve | [[eq-length-of-a-curve]] | [[def-length-of-a-curve]] |
| energy of a curve | [[eq-energy-of-a-curve]] | [[def-energy-of-a-curve]], [[def-width]] |
| length squared against energy | [[eq-length-energy-inequality]] | [[lem-length-squared-at-most-two-pi-energy]] |
| constant speed | [[eq-constant-speed]] | [[lem-length-squared-at-most-two-pi-energy]] |
| Morrey's inequality on the circle | [[eq-morrey-embedding]] | [[lem-morrey-embedding]] |
| Wirtinger's inequality | [[eq-wirtinger-inequality]] | [[lem-wirtinger-inequality]] |
| the normal component is quadratic | [[eq-normal-component-quadratic]] | [[lem-normal-component-is-quadratic]] |
| the Apollonian coordinate map | [[eq-apollonian-map]] | [[def-apollonian-coordinates]] |
| the puffing transformation | [[eq-puffing-transformation]] | [[def-puffing-transformation]] |
| the metric in Fermi coordinates | [[eq-fermi-metric-comparison]] | [[def-fermi-coordinates]] |
| height against the length deficit | [[eq-comparison-triangle-height]] | [[lem-height-is-bounded-by-the-length-deficit]] |
| half the deficit survives | [[eq-energy-drops-by-half-the-deficit]] | [[prop-the-local-deformation-keeps-half-the-deficit]] |
| displacement against the energy gap | [[eq-replacement-distance-energy]] | [[lem-replacement-distance-bounded-by-energy-gap]] |
