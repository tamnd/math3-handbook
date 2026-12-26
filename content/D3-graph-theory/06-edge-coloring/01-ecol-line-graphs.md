---
title: Edge colorings and line graphs
---

D1 defined an edge coloring of $G$ with $k$ colors as a function from the edges to $\{1, \dots, k\}$ in which two edges with a common end get different colors (@def:edge-coloring). Each color class is a matching. The chromatic index $\chi'(G)$ is the least $k$ for which such a coloring exists. In this chapter graphs are simple, except in @sec:ecol-multigraphs, which allows multiple edges.

## The line graph

An edge coloring of $G$ is a vertex coloring of another graph.

::: definition def:ecol-line-graph (Line graph)
Let $G$ be a graph with at least one edge. The **line graph** $L(G)$ is the graph whose vertices are the edges of $G$, in which two vertices are adjacent when the two edges have a common end.
:::

::: lean def:ecol-line-graph
:::

@fig:ecol-line-graph shows the bull graph and its line graph. The bull has a triangle, and its line graph has a triangle too. Each vertex $v$ of $G$ gives a clique in $L(G)$, formed by the $d(v)$ edges at $v$. An edge $uv$ of $G$ has $d(u) + d(v) - 2$ neighbours in $L(G)$, since each other edge at $u$ or at $v$ shares an end with it, and no edge shares both ends with it.

::: figure fig:ecol-line-graph {fig=d3-ecol-line-graph width=0.8}
The bull graph $G$ and its line graph $L(G)$. The vertices of $L(G)$ carry the colors of the edges of $G$, and the coloring of $L(G)$ is proper because the edge coloring of $G$ is.
:::

::: theorem thm:ecol-line-chromatic (Edge colorings are colorings of the line graph)
Let $G$ be a graph with at least one edge. A function on the edges of $G$ is an edge coloring of $G$ if and only if it is a proper vertex coloring of $L(G)$. So $\chi'(G) = \chi(L(G))$.
:::

::: proof
Both conditions say that two edges with a common end get different colors.
:::

::: lean thm:ecol-line-chromatic
:::

So the results of D1 and Chapter 5 on vertex colorings apply to line graphs. The first one is the greedy bound.

::: proposition prop:ecol-greedy-bound (The greedy bound for edges) {lean="none: this library has only the lower bound, not the greedy upper bound"}
Every graph $G$ with at least one edge has $\Delta(G) \le \chi'(G) \le 2\Delta(G) - 1$.
:::

::: proof
The $\Delta(G)$ edges at a vertex of largest degree form a clique in $L(G)$, so they need different colors. For the upper bound, each vertex $uv$ of $L(G)$ has degree $d(u) + d(v) - 2 \le 2\Delta(G) - 2$. By @thm:greedy-bound, greedy coloring of $L(G)$ uses at most $\Delta(L(G)) + 1 \le 2\Delta(G) - 1$ colors.
:::

The upper bound is far from the truth. A clique of $L(G)$ is a set of edges that pairwise share an end. Such a set lies at one vertex or forms a triangle, as you show in @exr:ecol-line-k4. So $\omega(L(G)) = \Delta(G)$ when $\Delta(G) \ge 3$. Vizing's theorem then says that a line graph $H$ has $\chi(H) \le \omega(H) + 1$. For general graphs, Chapter 5 showed that $\chi$ can be far above $\omega$.

The line graph has $m$ vertices and up to $\sum_v \binom{d(v)}{2}$ edges. So for programs we color the edges of $G$ directly, as in `examples/D3/edgecolor`, and use `LineGraph` only for tests.

## Menger's theorem for edges

Chapter 1 proved Menger's theorem for edges (@thm:kcon-menger-edge), and @exr:kcon-line-graph asked for a second proof from the form for vertices. Here is that proof.

::: proposition prop:ecol-menger-edge (Menger for edges from Menger for vertices) {lean="none: needs the line graph and Menger's theorem, and Menger's theorem is not in Mathlib"}
Let $x$ and $y$ be two different vertices of $G$. Let $G'$ be $G$ with two new vertices $x'$ and $y'$ and two new edges $a = x'x$ and $b = yy'$. Then:

1. a set $F$ of edges of $G$ meets every path from $x$ to $y$ in $G$ if and only if $F$ separates $a$ from $b$ in $L(G')$;
2. there are $k$ edge-disjoint paths from $x$ to $y$ in $G$ if and only if there are $k$ internally disjoint paths from $a$ to $b$ in $L(G')$.

So @thm:kcon-menger, applied to $a$ and $b$ in $L(G')$, gives @thm:kcon-menger-edge.
:::

::: proof
The vertices $a$ and $b$ are not adjacent in $L(G')$, since $x \ne y$. A path $x = w_0, w_1, \dots, w_r = y$ in $G$ with the edges $e_i = w_{i-1} w_i$ gives the path $a, e_1, \dots, e_r, b$ in $L(G')$, since consecutive edges share an end. Conversely, let $a, f_1, \dots, f_s, b$ be a path in $L(G')$. Then $f_1$ contains $x$, $f_s$ contains $y$, and consecutive edges share an end. So the edges $f_1, \dots, f_s$ form a connected subgraph of $G$ that contains $x$ and $y$, and this subgraph contains a path from $x$ to $y$.

Part 1 follows: a path from $x$ to $y$ that avoids $F$ gives a path from $a$ to $b$ that avoids $F$, and conversely. For part 2, edge-disjoint paths in $G$ give paths in $L(G')$ with disjoint sets of inner vertices. Conversely, internally disjoint paths in $L(G')$ use disjoint sets of edges of $G$, and the paths in $G$ that they contain are edge-disjoint. A separating set of $L(G')$ does not contain $a$ or $b$, so it is a set of edges of $G$. The least size of such a set is the least number of edges that separate $x$ from $y$ by part 1. By part 2 of @thm:kcon-menger it equals the largest number of edge-disjoint paths from $x$ to $y$.
:::

::: check chk:ecol-line-graphs
1. Draw $L(K_{1,4})$ and $L(P_5)$, where $P_5$ is the path with five vertices.
2. A graph has degrees $3, 3, 2, 2, 2$ and six edges. How many edges does its line graph have?
3. Why does $L(G')$ in @prop:ecol-menger-edge need the new edges $a$ and $b$, instead of the edges at $x$ and $y$?
:::
