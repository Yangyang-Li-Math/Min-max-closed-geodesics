---
id: 3e66a6f551da
type: definition
---

# Definition — Isometric embedding

The word means the metric tensor is preserved, not that distances are. Nothing in this argument works without the ambient picture, and nothing in it would be correct if the two readings were confused.

## Statement

> [!definition] Isometric embedding
> Let $(M, g)$ be a Riemannian manifold. An embedding $\iota : M \to \mathbb{R}^N$ is *isometric* if it pulls the Euclidean metric back to $g$: for every $p \in M$ and all $v, w \in T_p M$,
> $$
> \langle \, d\iota_p(v), \, d\iota_p(w) \, \rangle \;=\; g_p(v, w) .
> $$
> $M$ is then identified with its image, and $|x - y|$ written for the Euclidean distance between two of its points.

## Notes

> [!note]- Notes (click to expand)
> - **Isometric is infinitesimal.** The condition is on tangent vectors, so it preserves the lengths of curves and hence the [[def-riemannian-distance|intrinsic distance]] — but it does not preserve distance to the ambient space. The straight segment between two points of $M$ leaves $M$, so it is not a competitor for the infimum defining $\operatorname{dist}_M$, and the two numbers differ. An isometric embedding is almost never an isometry of metric spaces; the same adjective is doing two different jobs in the literature, and only the infinitesimal one is meant here.
> - **Existence is not an issue.** Every Riemannian manifold admits an isometric embedding into some $\mathbb{R}^N$, by Nash's theorem, and a compact one into a fixed dimension. That is what makes [[def-normalised-isometric-embedding|the normalisation]] something that can always be arranged rather than a hypothesis singling out a class of manifolds.
> - **The embedding carries data the metric does not.** The [[def-second-fundamental-form|second fundamental form]] is a property of $\iota$, not of $g$: two isometric embeddings of the same Riemannian manifold can have very different $\sup |A|$. So a bound on $|A|$ constrains the chosen embedding, and choosing it well is part of the normalisation.
> - **Why an extrinsic picture at all.** Every estimate in the shortening argument differentiates a curve twice and integrates the result. In $\mathbb{R}^N$ that is ordinary calculus, and the only thing that has to be said about $M$ is how far its geodesics accelerate away from straight lines — one number. Written intrinsically the same estimates would carry Christoffel symbols through every line.
