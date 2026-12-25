---
title: Triangle-free graphs of large chromatic number
---

The clique bound $\chi(G) \ge \omega(G)$ is exact for many graphs, and it is natural to ask whether $\chi(G)$ is always close to $\omega(G)$. The odd cycles $C_5, C_7, \dots$ already show that $\chi = 3$ is possible with $\omega = 2$. This section shows that no bound of the form $\chi(G) \le f(\omega(G))$ holds: there are graphs with no triangle and with any chromatic number. The lengths of the cycles give a convenient scale for such graphs.

::: definition def:vcol-girth (Girth)
The **girth** $g(G)$ of a graph $G$ with a cycle is the length of a shortest cycle of $G$. A forest has girth $\infty$.
:::

::: lean def:vcol-girth
:::

So a graph is triangle-free if and only if its girth is at least 4. The Petersen graph has girth 5, the cube $Q_3$ and $K_{3,3}$ have girth 4, and $K_n$ has girth 3 for $n \ge 3$. The program `Girth` in `examples/D3/coloring` runs a breadth first search from each vertex $s$. A non-tree edge $vw$ closes a cycle of length at most $\operatorname{dist}(s, v) + \operatorname{dist}(s, w) + 1$, and the least of these values over all $s$ and $vw$ is the girth.

## Mycielski's construction

J. Mycielski found in 1955 a construction that raises the chromatic number by one and keeps the graph triangle-free [@mycielski1955]. D1 gave it as @exr:col-mycielski. We now prove its properties.

::: definition def:vcol-mycielskian (Mycielski graph)
Let $G$ be a graph with the vertices $v_1, \dots, v_n$. The **Mycielski graph** $M(G)$ has the vertices $v_1, \dots, v_n$, new vertices $u_1, \dots, u_n$ and one more vertex $w$. Its edges are the edges of $G$, an edge $u_i v_j$ for each edge $v_i v_j$ of $G$, and the edges $u_i w$ for all $i$.
:::

::: lean def:vcol-mycielskian
:::

The vertex $u_i$ is a copy of $v_i$: it has the same neighbours among $v_1, \dots, v_n$ as $v_i$. The copies are pairwise nonadjacent, and the hub $w$ is adjacent to all of them. So $M(G)$ has $2n + 1$ vertices and $3m + n$ edges. @fig:vcol-mycielski draws $M(C_5)$ in three layers.

::: figure fig:vcol-mycielski {fig=d3-vcol-mycielski width=0.6}
The Mycielski graph $M(C_5)$. The bottom row is the cycle $C_5$, the middle row holds the copies $u_i$, each joined to the two neighbours of $v_i$, and the top vertex $w$ is joined to all copies. The colors are those of the first part of the proof of @thm:vcol-mycielski: each $u_i$ has the color of $v_i$, and $w$ has a new color.
:::

::: theorem thm:vcol-mycielski (Mycielski's theorem) {lean="none: Mathlib has no Mycielski graph; the proof for the chromatic number is long"}
Let $G$ be a graph with at least one edge. Then $\chi(M(G)) = \chi(G) + 1$ and $\omega(M(G)) = \omega(G)$. In particular, if $G$ has no triangle, then $M(G)$ has no triangle.
:::

::: proof
Let $k = \chi(G)$, and let $c$ be a proper coloring of $G$ with the colors $1, \dots, k$. Give $v_i$ and $u_i$ the color $c(v_i)$, and give $w$ the color $k + 1$. An edge $u_i v_j$ comes from an edge $v_i v_j$, so $c(v_i) \ne c(v_j)$. The copies are not adjacent to each other, and $w$ has a color of its own. So this is a proper coloring with $k + 1$ colors, and $\chi(M(G)) \le k + 1$.

Suppose that $M(G)$ has a proper coloring $c'$ with $k$ colors. Rename the colors so that $c'(w) = k$. No copy $u_i$ has the color $k$, since all copies are adjacent to $w$. Define a coloring $c''$ of $G$: let $c''(v_i) = c'(u_i)$ if $c'(v_i) = k$, and $c''(v_i) = c'(v_i)$ otherwise. Then $c''$ uses only the colors $1, \dots, k - 1$. We show that $c''$ is proper. Let $v_i v_j$ be an edge of $G$. If neither end had the color $k$ under $c'$, then $c''$ agrees with $c'$ at both ends. Both ends cannot have the color $k$, since $c'$ is proper. If $c'(v_i) = k$ and $c'(v_j) \ne k$, then $c''(v_i) = c'(u_i)$ and $c''(v_j) = c'(v_j)$, and these differ because $u_i v_j$ is an edge of $M(G)$. So $G$ has a proper coloring with $k - 1$ colors, which contradicts $k = \chi(G)$. Hence $\chi(M(G)) = k + 1$.

For the cliques, the graph $M(G)$ contains $G$, so $\omega(M(G)) \ge \omega(G)$. Let $K$ be a clique of $M(G)$. If $w \in K$, then the other vertices of $K$ are copies, which are pairwise nonadjacent, so $\lvert K \rvert \le 2 \le \omega(G)$. If $w \notin K$, then $K$ contains at most one copy $u_i$. If it contains one, then $v_i \notin K$, since $u_i v_i$ is not an edge, and the other vertices of $K$ are neighbours of $v_i$. Replace $u_i$ by $v_i$. The result is a clique of $G$ of the same size. In all cases $\lvert K \rvert \le \omega(G)$.
:::

::: corollary cor:vcol-triangle-free (Triangle-free graphs with many colors) {lean="none: rests on Mycielski's theorem"}
For every $k \ge 2$, there is a triangle-free graph with chromatic number $k$.
:::

::: proof
Start with $K_2$, which has $\chi = 2$ and no triangle, and apply $M$ again and again. By @thm:vcol-mycielski, $k - 2$ steps give a triangle-free graph with $\chi = k$.
:::

The first step gives $M(K_2) = C_5$. The second gives $M(C_5)$, the **Grötzsch graph** of @fig:vcol-opening, with 11 vertices and 20 edges. It is the smallest triangle-free graph with $\chi = 4$, a fact that we do not prove. In general the construction gives $3 \cdot 2^{k-2} - 1$ vertices for $\chi = k$. The tests in `examples/D3/coloring` check @thm:vcol-mycielski on random small graphs and on the Grötzsch graph.

The Mycielski graphs from $M(C_5)$ on have girth 4. In $M(C_5)$ the vertices $v_1, v_2, v_3, u_2$ form a cycle of length 4, because $u_2$ is adjacent to $v_1$ and $v_3$, and each later graph contains the one before. The construction keeps triangles away, and does not keep 4-cycles away. A. A. Zykov found another construction six years earlier [@zykov1949].

::: theorem thm:vcol-zykov (Zykov's construction) {lean="none: the proof for the chromatic number of the construction is long"}
Let $H_1, \dots, H_k$ be disjoint triangle-free graphs with $\chi(H_i) = i$. For each choice of vertices $x_1 \in H_1, \dots, x_k \in H_k$, add a new vertex adjacent to $x_1, \dots, x_k$. The result is triangle-free with chromatic number $k + 1$.
:::

The proof is @exr:vcol-zykov. Both constructions give short cycles of length 4. To get rid of all short cycles at once, the next section uses chance in place of a construction.

::: check chk:vcol-mycielski
1. Draw $M(K_2)$ and check that it is $C_5$.
2. What is $M(K_1)$? Why does @thm:vcol-mycielski assume that $G$ has an edge?
3. How many vertices and edges does $M(M(C_5))$ have?
:::
