---
title: Subdivisions and minors
---

A graph that contains a nonplanar graph is nonplanar. "Contains" can mean three things: as a subgraph, as a subdivision, or as a minor. This section compares them for $K_5$ and $K_{3,3}$.

## Subdivisions

::: definition def:kur-subdivision (Subdivision and topological minor)
A **subdivision** of a graph $H$ replaces each edge $uv$ of $H$ by a path from $u$ to $v$. The inner vertices of the paths are new, and different paths have no inner vertex in common. The vertices of $H$ are the [branch vertices]{.idx} of the subdivision. A graph $H$ is a **topological minor** of $G$ if $G$ has a subgraph that is a subdivision of $H$.
:::

::: lean def:kur-subdivision
:::

A path of length 1 is allowed, so $H$ is a subdivision of itself. A drawing of a subdivision of $H$ is a drawing of $H$, if we read each path as one arc. So a graph with a nonplanar topological minor is not planar. A [Kuratowski subgraph]{.idx} of $G$ is a subgraph that is a subdivision of $K_5$ or of $K_{3,3}$. @fig:kur-subdivision shows one in the Petersen graph.

::: figure fig:kur-subdivision {fig=d3-kur-subdivision width=0.42}
A Kuratowski subgraph of the Petersen graph, in bold. The branch vertices of one part of $K_{3,3}$ are the dots, and those of the other part are the squares. The bold paths have one or two edges. The hollow vertex and its three dotted edges are not used.
:::

A subdivision of $H$ has the degrees of $H$ at the branch vertices and degree 2 at the other vertices. The Petersen graph is cubic, so it has no subdivision of $K_5$, whose branch vertices need degree 4.

## Minors

::: definition def:kur-minor (Minor)
A graph $H$ is a **minor** of $G$ if $G$ has disjoint sets $V_h$ of vertices, one for each vertex $h$ of $H$, with two properties. Each $G[V_h]$ is connected, and for each edge $hk$ of $H$ some edge of $G$ joins $V_h$ to $V_k$. The sets $V_h$ are the [branch sets]{.idx}.
:::

::: lean def:kur-minor
:::

Contract all edges inside each branch set, delete the other vertices, and delete the edges that $H$ does not need. The result is $H$. Conversely, a sequence of deletions and contractions (@def:kcon-contraction) gives a minor, whose branch sets are the sets of vertices that merged. A minor of a minor is a minor: take the union of the branch sets.

A subdivision of $H$ in $G$ gives $H$ as a minor. For a branch set take a branch vertex together with the inner vertices of the paths that start at it, except one inner vertex of each path with an inner vertex. So a topological minor is a minor. The converse fails. @fig:kur-minor contracts the five spokes of the Petersen graph to get $K_5$, but the Petersen graph has no subdivision of $K_5$.

::: figure fig:kur-minor {fig=d3-kur-minor width=0.42}
The Petersen graph with the five branch sets of a $K_5$ minor, one color for each. Each branch set is a spoke, which joins an outer vertex to an inner vertex. Every two branch sets are joined by an edge of the outer cycle or of the inner pentagram.
:::

A family of graphs is **minor-closed** if it contains every minor of each of its graphs.

::: theorem thm:kur-minor-closed (Planar graphs are minor-closed) {lean="none: needs graph minors and planarity, which Mathlib does not have"}
Every minor of a planar graph is planar.
:::

::: proof
A drawing of $G$ contains a drawing of $G - v$ and of $G - e$. So by the remark after @def:kur-minor it is enough to draw $G/e$ for an edge $e = xy$ of a plane graph $G$. Let $A$ be the arc of $e$. Points close enough to $A$ form a thin band around $A$ that meets only the edges at $x$ and at $y$, each in a short piece near its end. Delete $A$. Each edge $yz$ with $z \ne x$ now ends at the point where it enters the band. Continue it inside the band, along $A$, to $x$, and keep the continuations at different distances from $A$, in the order of the edges around $y$. They do not cross, and the vertex $x$ now plays the role of the new vertex of $G/e$. Where two edges now join $x$ to the same vertex, delete one of them.
:::

For two graphs with maximum degree 3 the two notions agree. The proof uses the following lemma on three vertices in a connected graph.

::: lemma lem:kur-tripod (Three vertices in a connected graph) {lean="none: Mathlib has no internally disjoint paths; the proof is long"}
Let $D$ be a connected graph and $a, b, c$ vertices of $D$. Then $D$ has a vertex $z$ and three paths from $z$ to $a$, $b$ and $c$ that meet only at $z$. A path may have length 0.
:::

::: proof
Take a path $P$ from $a$ to $b$ in $D$, and a shortest path $Q$ from $c$ to a vertex of $P$. Let $z$ be the end of $Q$ on $P$. The two parts of $P$ from $z$ to $a$ and to $b$, and $Q$ from $z$ to $c$, meet only at $z$, since $Q$ has only $z$ on $P$.
:::

::: theorem thm:kur-k5-k33-minor (Minors and subdivisions of the Kuratowski graphs) {lean="none: needs graph minors and subdivisions, which Mathlib does not have"}
1. If $K_{3,3}$ is a minor of $G$, then $G$ has a subdivision of $K_{3,3}$.
2. If $K_5$ is a minor of $G$, then $G$ has a subdivision of $K_5$ or of $K_{3,3}$.

So $G$ has a $K_5$ or $K_{3,3}$ minor if and only if $G$ has a Kuratowski subgraph.
:::

::: proof
1. Let $V_h$ be the branch sets. For each edge $hk$ of $K_{3,3}$ choose one edge of $G$ from $V_h$ to $V_k$. Each $V_h$ meets three chosen edges, at vertices $a$, $b$ and $c$ of $V_h$, not always distinct. @lem:kur-tripod in $G[V_h]$ gives a vertex $z_h$ with three paths to $a$, $b$ and $c$ that meet only at $z_h$. The vertices $z_h$, the paths and the chosen edges form a subdivision of $K_{3,3}$ with the branch vertices $z_h$.

2. Choose edges between the branch sets as before. Now each $V_h$ meets four chosen edges, at $a, b, c, d$. @lem:kur-tripod gives a vertex $z$ with paths to $a$, $b$ and $c$ in $G[V_h]$ that meet only at $z$. Take a shortest path $Q$ from $d$ to a vertex $y$ of these three paths. If $y = z$, four paths go from $z$ to $a, b, c, d$ and meet only at $z$; call $V_h$ a star. If all five branch sets are stars, we get a subdivision of $K_5$ as in part 1.

Otherwise some $V_v$ is not a star, and $y \ne z$ lies on one of the three paths, say on the path to $c$. Put $x = z$, and let $R$ be the part of that path from $x$ to $y$. Then two paths go from $x$ to $a$ and $b$, two paths go from $y$ to $c$ and $d$, and these paths and $R$ meet only at their ends. Let $a_1, a_2$ be the two branch sets that the chosen edges at the side of $x$ reach, and $b_1, b_2$ those at the side of $y$. In each of $V_{a_1}, V_{a_2}, V_{b_1}, V_{b_2}$, @lem:kur-tripod gives a center with three paths: in $V_{a_i}$ to the chosen edges toward $V_v$, $V_{b_1}$ and $V_{b_2}$, and in $V_{b_i}$ to those toward $V_v$, $V_{a_1}$ and $V_{a_2}$. This is a subdivision of $K_{3,3}$ with the parts $\{x, b_1, b_2\}$ and $\{y, a_1, a_2\}$, where $b_i$ and $a_i$ mean the centers. The path $R$ gives the edge from $x$ to $y$.

The last claim follows, since a Kuratowski subgraph gives a minor by the remarks above.
:::

::: lemma lem:kur-contraction (Contraction keeps Kuratowski subgraphs) {lean="none: needs edge contraction and subdivisions, which Mathlib does not have"}
If $G/e$ has a Kuratowski subgraph, then so does $G$.
:::

::: proof
By @thm:kur-k5-k33-minor the graph $G/e$ has $K_5$ or $K_{3,3}$ as a minor. A minor of $G/e$ is a minor of $G$. So $G$ has the same minor, and @thm:kur-k5-k33-minor gives a Kuratowski subgraph of $G$.
:::

::: check chk:kur-minors
1. Is $K_4$ a minor of the cube $Q_3$? Is it a topological minor?
2. Which graph do you get from the cycle $C_6$ when you contract two opposite edges?
3. Why does a subdivision of $K_5$ have at least five vertices of degree 4?
:::
