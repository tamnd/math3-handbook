---
title: "Link: genus and smooth surfaces"
---

G3 classifies the compact surfaces in $\mathbb{R}^3$ by their genus, with smooth tools. This section compares that theorem with @thm:cw-classification. The rest of the volume does not depend on it.

## Genus, handles and words {#sec:cw-link-genus link=G3}

A compact connected surface $S$ in $\mathbb{R}^3$ in the sense of G3 is a closed surface in the sense of @sec:cw-surfaces. It is Hausdorff and second countable as a subspace of $\mathbb{R}^3$, and its charts make it locally Euclidean. G3 triangulates it with smooth curvilinear triangles (@def:ggb-triangulation), and @thm:ggb-triangulations-exist says that such a triangulation exists. This is the smooth form of @thm:cw-rado.

A triangulation in the sense of G3 is a family of words in the sense of @def:cw-polygon-word. Give each edge a letter and a direction, and read the three edges of each triangle round its boundary. Each edge lies in exactly two triangles, so each letter occurs twice. Let $W$ be the family of words. The triangles are closed discs with three sides, and they glue to a continuous bijection $X_W \to S$. A continuous bijection from a compact space onto a Hausdorff space is a homeomorphism, so $X_W \cong S$. Condition 2 of @def:ggb-triangulation makes the triangulation strict, as in the paragraph before @fig:cw-triangulation.

G3 works on an oriented surface, with the Gauss map $\mathbf{N}$. Let each triangle carry its positively oriented boundary. G3 shows that two triangles with a common edge run through it in opposite directions. So each letter of $W$ occurs once with the exponent $+1$ and once with $-1$, and $W$ is orientable. A compact surface in $\mathbb{R}^3$ is always orientable [@samelson1969]. By @cor:cw-distinct-surfaces, $S$ is homeomorphic to $S^2$ or to some $M_g$. The surfaces $N_h$ do not occur in $\mathbb{R}^3$. Panel (e) of @fig:cw-surface-list shows the Klein bottle as a tube that passes through itself for this reason.

The two volumes measure the surface by the same number. G3 defines $\chi(S) = V - E + F$ for a smooth triangulation (@def:ggb-euler-characteristic), and @thm:ggb-chi-invariant shows that it does not depend on the triangulation or on a diffeomorphism. Since $X_W \cong S$, the number of G3 is $\chi(W)$, which @cor:cw-distinct-surfaces calls $\chi(S)$. G3 notes that $\chi(S)$ does not change under homeomorphisms that are only continuous, and leaves the proof to this volume. @cor:cw-distinct-surfaces gives that proof. It needs no homology: the rank of the abelianization of $\pi_1(S)$ is $2 - \chi(S)$ for an orientable $S$.

G3 defines the genus by handles (@def:ggb-genus). The surface $S$ has genus $g$ if it contains $g$ disjoint handles whose removal leaves the sphere with $2g$ holes. @prop:ggb-genus-chi shows that such an $S$ has $\chi(S) = 2 - 2g$. So the genus of G3 is the genus $g$ of $M_g$ in @sec:cw-classification, and a surface of genus $g$ in $\mathbb{R}^3$ is homeomorphic to $M_g$. G3 also counts that a handle costs $2$ in $\chi$, with a tube of six triangles. In words this is @prop:cw-sum-words: the block $c d c^{-1} d^{-1}$ adds two letters and no vertex class, so $\chi$ drops by $2$.

@thm:ggb-classification says more than this volume proves. It gives a diffeomorphism, which is stronger than a homeomorphism. From @cor:cw-distinct-surfaces, two surfaces in $\mathbb{R}^3$ with the same genus are homeomorphic. To make the homeomorphism smooth needs the theory of smooth structures on surfaces, which neither volume gives. In the other direction, @thm:cw-classification covers all closed surfaces, also those that are not smooth and those that do not lie in $\mathbb{R}^3$.

The seven-vertex torus of @fig:ggb-seven-vertex is the triangulation of @fig:cw-triangulation. Both use the triangles $\{ i, i + 1, i + 3 \}$ and $\{ i, i + 2, i + 3 \}$ modulo $7$. G3 draws them on a strip of the triangular lattice, and @fig:cw-triangulation draws them on the square $a b a^{-1} b^{-1}$. Its vertex count $7$ is the least for a strict triangulation of the torus, by @exr:ggb-rado1925.
