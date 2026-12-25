---
title: Tait colorings and the four color theorem
---

In 1880 P. G. Tait turned the four color problem into a problem on edge colorings [@tait1880]. His idea works with the colors written as pairs of bits.

::: definition def:ecol-tait-coloring (Tait coloring)
A **Tait coloring** of a cubic graph is an edge coloring with three colors.
:::

::: lean def:ecol-tait-coloring
:::

A cubic graph has a Tait coloring if and only if it is of class one. So the snarks of @sec:ecol-classes are the cubic graphs without bridges and without a Tait coloring.

## Colors as pairs of bits

We use the four pairs $00, 01, 10, 11$ as colors, and add them bit by bit modulo 2. For example $01 + 11 = 10$. With this sum the four pairs form the [Klein four-group]{.idx}. Three facts are all we need.

1. $a + a = 00$ for every pair $a$, so $a + b = 00$ only when $a = b$.
2. The three pairs other than $00$ add up to $01 + 10 + 11 = 00$.
3. If $a$, $b$ and $c$ are three different pairs, then $a + b$, $b + c$ and $c + a$ are three different pairs other than $00$. Indeed $a + b = b + c$ would give $a = c$.

So the three pairs other than $00$ can serve as the three colors of a Tait coloring, and the four pairs as the four colors of a map.

## Tait's theorem

We use some facts on plane graphs from Chapter 12. In a plane graph, an edge on a cycle has different faces on its two sides, by the Jordan curve theorem (@thm:col-jordan), and a bridge has the same face on both sides. Every simple plane graph with at least three vertices is a spanning subgraph of a plane triangulation, a simple plane graph in which every face is bounded by a triangle. The dual of a plane graph has a vertex in each face and an edge across each edge, and it is a plane multigraph. The dual of a triangulation with at least four vertices is cubic and has no bridges.

::: theorem thm:ecol-tait (Tait's theorem) {lean="none: needs plane graphs and the four color theorem, which Mathlib does not have"}
The four color theorem holds if and only if every cubic plane graph without bridges has a Tait coloring.
:::

::: proof
Suppose that the four color theorem holds, and let $G$ be a cubic plane graph without bridges. Two faces of $G$ are *adjacent* if they share an edge. The dual of $G$ is a plane multigraph whose vertices are the faces of $G$, and two faces are adjacent when the dual has an edge between them. It has no loops, since an edge of $G$ that is not a bridge has two different faces on its sides. By the four color theorem the faces of $G$ get colors in $\{00, 01, 10, 11\}$, with different colors on adjacent faces. Give each edge the sum of the colors of the two faces on its sides. It is not $00$ by fact 1. At a vertex $x$ three edges meet, and three faces $A$, $B$ and $C$ lie around $x$. Any two of them share one of the three edges, so their colors $a$, $b$ and $c$ are different. The three edges get $a + b$, $b + c$ and $c + a$, which are different by fact 3. So this is a Tait coloring.

Conversely, suppose that every cubic plane graph without bridges has a Tait coloring, and let $H$ be a planar graph. We may assume that $H$ is simple, plane and has at least four vertices. Add edges until $H$ is a triangulation $T$. A coloring of $T$ is one of $H$. The dual $G$ of $T$ is cubic and has no bridges, so it has a Tait coloring with the colors $01$, $10$ and $11$. The vertices of $T$ are the faces of $G$, and two vertices of $T$ are adjacent exactly when their faces share an edge of $G$.

The edges of $G$ whose color has first bit 1, the colors $10$ and $11$, form a subgraph $G_1$ in which each vertex has degree 2. So $G_1$ is a union of disjoint cycles, and each cycle is a closed curve in the plane. In the same way the colors $01$ and $11$, with second bit 1, give a union $G_2$ of disjoint cycles. For a face $f$ of $G$ let $b_1(f)$ be the number of cycles of $G_1$ that have $f$ inside, modulo 2, and define $b_2(f)$ from $G_2$ in the same way. Give $f$ the color $b_1(f) b_2(f)$.

Let $f$ and $f'$ share an edge $e$. Draw a short curve from a point of $f$ to a point of $f'$ that crosses $e$ once and meets no other part of $G$. A cycle that does not contain $e$ does not meet the curve, so $f$ and $f'$ lie on the same side of it. A cycle that contains $e$ meets the curve once, so $f$ and $f'$ lie on different sides of it. The edge $e$ lies on one cycle of $G_1$ if the first bit of its color is 1, and on none otherwise, and in the same way for $G_2$. The color of $e$ is not $00$, so at least one of $b_1$ and $b_2$ changes, and $f$ and $f'$ get different colors. This is a coloring of $T$ with four colors.
:::

@fig:ecol-tait shows the first half of the proof on the prism.

::: figure fig:ecol-tait {fig=d3-ecol-tait width=0.45}
The prism, a cubic plane graph without bridges. Its faces carry pairs of bits, with different pairs on faces that share an edge. Each edge has the sum of the pairs on its two sides: $01$ solid, $10$ dashed, $11$ dotted. The three colors meet at every vertex.
:::

The proof works for each graph separately. If a cubic plane graph without bridges has a Tait coloring, its faces have a coloring with four colors, and conversely. So the four color theorem, which K. Appel and W. Haken proved in 1976 with a computer [@appel1977], says that no snark is planar. All known proofs, including the shorter one of N. Robertson, D. Sanders, P. Seymour and R. Thomas [@robertson1997], are proofs of the four color theorem in this form or a close one. None is a direct proof that cubic plane graphs without bridges have Tait colorings.

Tait thought that his theorem would give a short proof. He conjectured that every 3-connected cubic planar graph has a Hamiltonian cycle, and a Hamiltonian cycle gives a Tait coloring at once (@exr:ecol-hamiltonian-tait). W. T. Tutte found a counterexample with 46 vertices in 1946 [@tutte1946], as Chapter 4 told.

::: check chk:ecol-tait
1. Compute $10 + 11$, and check fact 2 by adding the three nonzero pairs.
2. Find a Tait coloring of $K_4$ and of the cube $Q_3$.
3. In the second half of the proof, why is each vertex of $G_1$ of degree 2?
:::
