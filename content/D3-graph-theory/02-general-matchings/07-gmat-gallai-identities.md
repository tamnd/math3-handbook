---
title: Edge covers and Gallai's identities
---

A matching asks for many edges with no common end. The dual question asks for few edges that touch every vertex. Gallai showed in 1959 that a maximum matching answers both questions [@gallai1959].

::: definition def:gmat-edge-cover (Edge cover)
Let $G$ be a graph with no isolated vertices. An **edge cover** of $G$ is a set $L$ of edges such that every vertex of $G$ is an end of an edge of $L$. The edge cover number $\beta'(G)$ is the smallest size of an edge cover.
:::

::: lean def:gmat-edge-cover
:::

A graph with an isolated vertex has no edge cover, so the definition excludes it. An edge covers two vertices, so $\beta'(G) \ge n/2$, with equality exactly when $G$ has a perfect matching. The four numbers $\alpha$, $\beta$, $\nu$ and $\beta'$ come in two pairs, one for vertices and one for edges.

::: theorem thm:gmat-gallai-identities (Gallai's identities) {lean="none: Mathlib has the first identity as `isIndepSet_compl_iff_isVertexCover`, but has no matching number or edge cover number for the second"}
For every graph $G$ with $n$ vertices,
$$ \alpha(G) + \beta(G) = n . $$
If $G$ has no isolated vertices, then also
$$ \nu(G) + \beta'(G) = n . $$
:::

::: proof
A set $S$ of vertices is independent exactly when its complement is a vertex cover: an edge with no end in the complement has both ends in $S$. So the largest independent set and the smallest vertex cover have sizes that add up to $n$.

For the second identity, let $M$ be a maximum matching. Each of the $n - 2\nu$ vertices that $M$ misses has an edge, since it is not isolated. Add one such edge for each of them. The result covers every vertex and has $\nu + (n - 2\nu) = n - \nu$ edges, so $\beta' \le n - \nu$.

Conversely, let $L$ be a smallest edge cover. If an edge of $L$ had both ends covered by other edges of $L$, we could remove it. So no path with three edges lies in $L$, and no triangle does either. Each component of the subgraph $(V, L)$ is a star. A forest of stars on $n$ vertices with $\beta'$ edges has $n - \beta'$ components. One edge from each component gives a matching with $n - \beta'$ edges. So $\nu \ge n - \beta'$.
:::

The proof is an algorithm. A maximum matching from @alg:gmat-blossom gives a smallest edge cover in time proportional to $n + m$ more. @fig:gmat-edge-cover shows the step.

::: figure fig:gmat-edge-cover {fig=d3-gmat-edge-cover width=0.45}
A maximum matching $\{05, 26, 34\}$ misses only the vertex 1. The added edge $12$ gives an edge cover with $4 = 7 - 3$ edges, and no 3 edges cover the 7 vertices.
:::

In a bipartite graph Kőnig's theorem joins the two pairs.

::: proposition prop:gmat-konig-edge-cover (Kőnig's theorem for edge covers) {lean="none: rests on the Gallai identities and Kőnig's theorem for matchings"}
If $G$ is bipartite and has no isolated vertices, then $\alpha(G) = \beta'(G)$.
:::

::: proof
By @thm:konig, $\nu(G) = \beta(G)$. By @thm:gmat-gallai-identities, $\alpha = n - \beta = n - \nu = \beta'$.
:::

In words: in a bipartite graph without isolated vertices, the largest set of pairwise nonadjacent vertices has the size of the smallest set of edges that touch all vertices. For the odd cycle $C_5$ the two numbers differ: $\alpha(C_5) = 2$ and $\beta'(C_5) = 3$. The deficiency measures the gap in general: $\beta'(G) = (n + \operatorname{def}(G))/2$ by @thm:gmat-tutte-berge.

::: check chk:gmat-gallai-identities
1. Find $\alpha$, $\beta$, $\nu$ and $\beta'$ for the path $P_5$ with 5 vertices.
2. Why can a smallest edge cover not contain a triangle?
3. Find $\beta'(K_{1,k})$ and check it against @thm:gmat-gallai-identities.
:::
