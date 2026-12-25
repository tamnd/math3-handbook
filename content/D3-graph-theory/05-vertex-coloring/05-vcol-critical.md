---
title: Critical graphs
---

Remove edges and vertices from a graph with $\chi(G) = k$ as long as the chromatic number stays $k$. The result has a rigid structure, and many proofs about colorings start with it. G. A. Dirac began the study of these graphs in 1952 [@dirac1952b].

::: definition def:vcol-critical (Critical graph)
Let $k \ge 1$. A graph $G$ is $k$-critical, a **critical graph** with $k$ colors, if $\chi(G) = k$ and $\chi(H) < k$ for every proper subgraph $H$ of $G$.
:::

::: lean def:vcol-critical
:::

The 1-critical graph is $K_1$, and the 2-critical graph is $K_2$. A 3-critical graph contains an odd cycle by @thm:col-two-colorable, so it is an odd cycle. For $k \ge 4$ no such list is known. The graph $K_k$ is $k$-critical, and @fig:vcol-critical shows three 4-critical graphs.

::: figure fig:vcol-critical {fig=d3-vcol-critical width=1.0}
Three 4-critical graphs: (a) $K_4$, (b) the wheel $W_5$ and (c) the wheel $W_7$, each with a coloring by four colors. A search through all colorings shows that each graph has $\chi = 4$ and that each loses this property when any one edge is removed.
:::

Every odd wheel $W_{2r+1}$ is 4-critical. Its rim is an odd cycle that needs three colors, and the hub sees all of them. If we remove a spoke at a rim vertex $v$, we color the rim with three colors so that only $v$ has the color 3, and then give the hub the color 3. If we remove a rim edge, the rim becomes a path with two colors, and the hub gets the third color.

A $k$-critical graph is connected, since otherwise one component would need $k$ colors (@exr:vcol-critical-connected). Every graph $G$ with $\chi(G) = k$ contains a $k$-critical subgraph: among the subgraphs with chromatic number $k$, take one with the fewest vertices plus edges. So a bound on $\chi$ that holds for critical graphs holds for all graphs.

## Least degree and separating cliques

::: theorem thm:vcol-critical-degree (Critical graphs have large least degree)
Every $k$-critical graph $G$ has $\delta(G) \ge k - 1$.
:::

::: proof
Suppose that a vertex $v$ has degree at most $k - 2$. The graph $G - v$ is a proper subgraph, so it has a proper coloring with $k - 1$ colors. The neighbours of $v$ use at most $k - 2$ of these colors, so one color is free for $v$. This colors $G$ with $k - 1$ colors, which is impossible.
:::

::: lean thm:vcol-critical-degree
:::

A set $S$ of vertices [separates]{.idx} a connected graph $G$ if $G - S$ is not connected. A [separating clique]{.idx} is a separating set that is a clique. A cut vertex is a separating clique of size 1.

::: proposition prop:vcol-critical-no-cut (No separating clique) {lean="none: Mathlib has no critical graphs; to glue colorings over a clique is long"}
A $k$-critical graph has no separating clique. In particular, a $k$-critical graph with $k \ge 3$ is 2-connected.
:::

::: proof
Let $S$ be a clique of a $k$-critical graph $G$ such that $G - S$ is not connected. Split the components of $G - S$ into two nonempty groups with the vertex sets $A$ and $B$. Let $G_1 = G[A \cup S]$ and $G_2 = G[B \cup S]$. Each $G_i$ misses a vertex of $G$, so it has a proper coloring $c_i$ with $k - 1$ colors. The vertices of $S$ are pairwise adjacent, so they get different colors under $c_1$ and under $c_2$. Rename the colors of $c_2$ so that $c_2(s) = c_1(s)$ for every $s \in S$. No edge of $G$ joins $A$ to $B$, so $c_1$ and $c_2$ together give a proper coloring of $G$ with $k - 1$ colors. This is impossible.

For the second claim, a cut vertex is a separating clique of size 1.
:::

## Edge connectivity

A $k$-critical graph is also hard to cut by edges [@dirac1952b]. The proof joins two colorings across a cut, and Kőnig's theorem matches their colors.

::: theorem thm:vcol-dirac-edge-connected (Dirac's theorem on edge connectivity) {lean="none: needs critical graphs and edge cuts; the proof is long"}
Every $k$-critical graph with $k \ge 2$ is $(k - 1)$-edge-connected.
:::

::: proof
Let $G$ be $k$-critical, and suppose that a set $F$ of at most $k - 2$ edges disconnects $G$. Let $X$ be the vertex set of a component of $G - F$ and $Y = V(G) \setminus X$. Both are nonempty, and every edge between $X$ and $Y$ lies in $F$. The graphs $G[X]$ and $G[Y]$ are proper subgraphs, so they have proper colorings with the colors $1, \dots, k - 1$. Let $X_1, \dots, X_{k-1}$ and $Y_1, \dots, Y_{k-1}$ be their color classes, some of them perhaps empty.

We want a permutation $\pi$ of the colors such that no edge of $F$ joins $X_i$ to $Y_{\pi(i)}$. Then the color $i$ on $X_i$ and the color $i$ on $Y_{\pi(i)}$ give a proper coloring of $G$ with $k - 1$ colors, a contradiction. Let $H$ be the bipartite graph with the sides $\{X_1, \dots, X_{k-1}\}$ and $\{Y_1, \dots, Y_{k-1}\}$, with $X_i$ adjacent to $Y_j$ when no edge of $F$ joins $X_i$ to $Y_j$. We need a perfect matching of $H$.

Each edge of $F$ rules out at most one pair $(X_i, Y_j)$, so at most $k - 2$ pairs are not edges of $H$. Suppose that $H$ has no perfect matching. By Kőnig's theorem (@thm:konig), $H$ has a vertex cover with $a$ vertices on the $X$ side and $b$ on the $Y$ side, where $a + b \le k - 2$. The $k - 1 - a \ge 1$ classes $X_i$ outside the cover and the $k - 1 - b \ge 1$ classes $Y_j$ outside the cover have no edge of $H$ between them. So at least
$$ (k - 1 - a)(k - 1 - b) \ge (k - 1 - a) + (k - 1 - b) - 1 = 2k - 3 - (a + b) \ge k - 1 $$
pairs are not edges of $H$. Here we used $st \ge s + t - 1$ for $s, t \ge 1$, which is $(s - 1)(t - 1) \ge 0$. This contradicts the bound $k - 2$.
:::

The bound is exact for $K_k$, which is $(k - 1)$-edge-connected and not $k$-edge-connected.

## The structure of critical graphs

We state two more theorems without proof. The first is about the vertices of the least degree $k - 1$. A [Gallai tree]{.idx} is a connected graph in which every block is a complete graph or an odd cycle.

::: theorem thm:vcol-gallai-low (Gallai's theorem on the low vertices) {lean="none: needs Gallai trees and list coloring; the proof is long"}
Let $G$ be $k$-critical with $k \ge 4$, and let $L$ be the set of the vertices of degree $k - 1$. Then every component of $G[L]$ is a Gallai tree.
:::

T. Gallai proved this in 1963 [@gallai1963]. The blocks are those of Brooks's theorem.

The second theorem builds all graphs with $\chi \ge k$. Let $G_1$ and $G_2$ be disjoint graphs, with an edge $x_1 y_1$ of $G_1$ and an edge $x_2 y_2$ of $G_2$. The [Hajós join]{.idx} of $G_1$ and $G_2$ removes the two edges, merges $x_1$ and $x_2$ into one vertex, and adds the edge $y_1 y_2$. @fig:vcol-hajos shows the join of two copies of $K_4$.

::: figure fig:vcol-hajos {fig=d3-vcol-hajos width=0.8}
The Hajós join of two copies of $K_4$. (a) The copies share the vertex $x$, and the dashed edges $x y_1$ and $x y_2$ are removed. (b) The new edge $y_1 y_2$ completes the join. The result is the Moser spindle, with 7 vertices and 11 edges. It is 4-critical.
:::

::: proposition prop:vcol-hajos-join (The join keeps $k$ colors) {lean="none: Mathlib has no Hajós join; the proof is long"}
If $\chi(G_1) \ge k$ and $\chi(G_2) \ge k$, then their Hajós join $G$ has $\chi(G) \ge k$.
:::

::: proof
Suppose that $G$ has a proper coloring $c$ with $k - 1$ colors, and let $x$ be the merged vertex. The restriction of $c$ to the part that comes from $G_1$ is a proper coloring of $G_1 - x_1 y_1$. If $c(x) \ne c(y_1)$, it would be a proper coloring of $G_1$ with $k - 1$ colors. So $c(x) = c(y_1)$. In the same way, $c(x) = c(y_2)$. Then $c(y_1) = c(y_2)$, but $y_1 y_2$ is an edge.
:::

::: theorem thm:vcol-hajos (Hajós's theorem) {lean="none: Hajós's theorem is not in Mathlib; the proof is long"}
A graph has chromatic number at least $k$ if and only if it contains a subgraph that can be built from copies of $K_k$ by Hajós joins and by merging two nonadjacent vertices into one.
:::

G. Hajós proved this in 1961 [@hajos1961]. The direction "if" follows from @prop:vcol-hajos-join, since merging two nonadjacent vertices cannot lower $\chi$. The direction "only if" is the hard part.

::: check chk:vcol-critical
1. Show that $C_5$ with one more vertex adjacent to two consecutive vertices of the cycle is not 3-critical.
2. Which graphs are 3-critical and 3-regular?
3. Why does the Moser spindle have $\chi = 4$? Use @prop:vcol-hajos-join.
:::
