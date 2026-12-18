---
id: 161ff4a4d46b
status: proved
type: lemma
---

# Lemma — The chord is at most the intrinsic distance

One of the two inequalities between the ambient distance and the intrinsic one. It holds always and for free; the other direction does not, and has to be assumed.

## Statement

> [!lemma] The chord is at most the intrinsic distance
> Let $M \subset \mathbb{R}^N$ carry the metric induced by the inclusion, an [[def-isometric-embedding|isometric embedding]]. Then for all $x, y \in M$,
> $$
> |x - y| \;\leq\; \operatorname{dist}_M(x, y) ,
> $$
> where $\operatorname{dist}_M$ is the [[def-riemannian-distance|Riemannian distance]].

## Proof

> [!note]- Proof (click to expand)
> Let $\alpha$ be a piecewise smooth path in $M$ from $x$ to $y$. Because the embedding is isometric, the length of $\alpha$ measured in $M$ and measured in $\mathbb{R}^N$ are the same number. Viewed in $\mathbb{R}^N$, $\alpha$ is a path from $x$ to $y$, and the straight segment is the shortest such path, so
> $$
> |x - y| \;\leq\; \operatorname{Length}(\alpha) .
> $$
> Taking the infimum over $\alpha$ gives the claim. $\square$

## Notes

> [!note]- Notes (click to expand)
> - **The reverse direction is false in general**, at every scale and by any factor: a long thin neck joining two points that are close in $\mathbb{R}^N$ makes $\operatorname{dist}_M / |x-y|$ as large as one likes. This is why the third condition of [[def-normalised-isometric-embedding|the normalisation]] assumes a reverse bound — $\operatorname{dist}_M(x,y) \leq 2|x-y|$ for $|x-y| \leq 1$ — rather than proving one. It is a genuine constraint on the embedding, unlike the inequality proved here.
> - **What the pair buys.** Together the two say that at unit scale the intrinsic and ambient distances agree up to a factor of two. Every estimate in the shortening argument is written with whichever of the two is convenient, and this is the licence for reading it as a statement about the other.
