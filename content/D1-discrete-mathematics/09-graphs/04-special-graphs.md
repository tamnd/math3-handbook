---
title: Special graphs
---

Some graphs come up so often that they have names. This section introduces six families and one single graph, shown in @fig:graph-gallery. For each we count the vertices and the edges and find the degrees. They are the test cases for the theorems of the next chapters.

::: figure fig:graph-gallery {fig=d1-graph-gallery width=1.0}
Six graphs with names. The complete graph $K_5$ has all 10 pairs as edges. The cycle $C_6$ and the path $P_4$ are rings and rows of vertices. The complete bipartite graph $K_{3,3}$ joins each vertex of one side to each of the other. The cube $Q_3$ has 8 corners and 12 edges. The Petersen graph has 10 vertices and 15 edges.
:::

## Complete graphs, paths and cycles

::: definition def:graph-complete-path-cycle (Complete graphs, paths, cycles)
Let $n \ge 1$.

1. The **complete graph** $K_n$ has $n$ vertices and every pair of them as an edge.
2. The **path** $P_n$ has the vertices $v_1, \dots, v_n$ and the edges $v_1 v_2, v_2 v_3, \dots, v_{n-1} v_n$.
3. For $n \ge 3$, the **cycle** $C_n$ is the path $P_n$ with one more edge, $v_n v_1$.
:::

::: lean def:graph-complete-path-cycle
:::

The graph $K_n$ has $\binom{n}{2}$ edges and is $(n - 1)$-regular. The path $P_n$ has $n - 1$ edges; its two end vertices have degree 1 and the others degree 2, when $n \ge 3$. The cycle $C_n$ has $n$ edges and is 2-regular. A cycle needs $n \ge 3$: with two vertices the edge $v_2 v_1$ would be the edge $v_1 v_2$ a second time. The graph with $n$ vertices and no edges is the [empty graph]{.idx}.

Some books count a path by its edges and write $P_n$ for the path with $n$ edges and $n + 1$ vertices. In this volume the index is always the number of vertices. The length of a path, its number of edges, comes in Chapter 10.

## Bipartite graphs

::: definition def:bipartite-graph (Bipartite graph)
A graph $G = (V, E)$ is **bipartite** when $V$ is the union of two disjoint sets $X$ and $Y$ such that each edge has one end in $X$ and one end in $Y$. The pair $(X, Y)$ is a [bipartition]{.idx} of $G$, and $X$ and $Y$ are its [sides]{.idx}.
:::

::: lean def:bipartite-graph
:::

No edge of a bipartite graph has both ends on the same side. The graph of workers and jobs in @sec:graphs-as-models is bipartite, with the workers on one side and the jobs on the other. The path $P_n$ is bipartite: put the vertices with odd index in $X$ and those with even index in $Y$. The cycle $C_n$ is bipartite when $n$ is even and not when $n$ is odd. Chapter 10 proves the general rule: a graph is bipartite exactly when it has no cycle of odd length.

::: definition def:graph-complete-bipartite (Complete bipartite graph)
For $p, q \ge 1$, the **complete bipartite graph** $K_{p,q}$ has two disjoint sides $X$ with $p$ vertices and $Y$ with $q$ vertices, and all $pq$ pairs $xy$ with $x \in X$ and $y \in Y$ as edges.
:::

::: lean def:graph-complete-bipartite
:::

The vertices of $X$ have degree $q$ and those of $Y$ have degree $p$. The graph $K_{1,q}$ is a [star]{.idx}. The graph $K_{3,3}$ is the graph of an old puzzle: join three houses to three wells, each house to each well, with no two paths that cross. Chapter 13 proves that this cannot be done in the plane.

::: proposition prop:graph-bipartite-sides (Degrees on the two sides)
Let $G$ be a bipartite graph with sides $X$ and $Y$. Then
$$ \sum_{x \in X} \deg(x) = \sum_{y \in Y} \deg(y) = \lvert E \rvert . $$
In particular, if $G$ is $k$-regular with $k \ge 1$, then $\lvert X \rvert = \lvert Y \rvert$.
:::

::: proof
Each edge has exactly one end in $X$. So the pairs $(x, e)$ with $x \in X$ and $x \in e$ are in bijection with the edges, and their number is $\lvert E \rvert$; counted by vertices it is the sum of the degrees in $X$. The same holds for $Y$. If $G$ is $k$-regular, the two sums are $k \lvert X \rvert$ and $k \lvert Y \rvert$, and since $k \ge 1$ we can divide by $k$.
:::

::: lean prop:graph-bipartite-sides
:::

## Hypercubes and the Petersen graph

::: definition def:graph-hypercube (Hypercube)
For $d \ge 1$, the **hypercube** $Q_d$ has as vertices the $2^d$ binary words of length $d$, and two words are adjacent when they differ in exactly one place.
:::

::: lean def:graph-hypercube
:::

The cube $Q_3$ of @fig:graph-gallery has the words $000, 001, \dots, 111$ at its corners, with one place of the word for each direction in space. Each word has exactly $d$ neighbours, one for each place that we can change, so $Q_d$ is $d$-regular, and by @thm:handshake it has $d \, 2^d / 2 = d \, 2^{d-1}$ edges. The hypercube is bipartite: let $X$ be the words with an even number of 1s and $Y$ those with an odd number. A change in one place changes the number of 1s by one, so each edge joins $X$ and $Y$. Computers in a network are sometimes joined as the vertices of $Q_d$, so that each one has only $d$ links and each message needs at most $d$ steps.

::: definition def:graph-petersen (Petersen graph)
The **Petersen graph** has as vertices the 2-subsets of $\{1, 2, 3, 4, 5\}$, and two of them are adjacent when they are disjoint.
:::

::: lean def:graph-petersen
:::

There are $\binom{5}{2} = 10$ vertices. A 2-subset $\{a, b\}$ is disjoint from the $\binom{3}{2} = 3$ subsets of the other three elements, so the graph is 3-regular, with 15 edges. The drawing of @fig:graph-gallery shows it as an outer cycle of five vertices, an inner star of five, and five spokes. For example the outer cycle can be $12, 34, 51, 23, 45$, each disjoint from the next. The inner vertices are $35, 52, 24, 41, 13$, each joined to the outer vertex that is disjoint from it. The Petersen graph has no triangle and no cycle of length 4. Many conjectures about graphs fail first on it, and it appears in Chapters 10 and 13 as a counterexample.

::: example ex:graph-k4-q3 (Counting edges in three ways)
The graph $K_4$ has $\binom{4}{2} = 6$ edges. By the handshake lemma it has $4 \cdot 3 / 2 = 6$. It is also the graph of the tetrahedron, with 4 corners and 6 edges. The graph $Q_3$ has $3 \cdot 2^2 = 12$ edges, the 12 edges of a cube, and $K_{3,3}$ has $3 \cdot 3 = 9$.
:::

::: check chk:graph-special
1. How many edges do $K_{10}$, $C_{10}$, $P_{10}$ and $K_{4,6}$ have?
2. Is $K_3$ bipartite? Is $K_{1,5}$? Is $Q_1$?
3. In the Petersen graph, which vertices are the neighbours of $\{1, 2\}$? Which neighbours do $\{1, 2\}$ and $\{1, 3\}$ have in common?
:::
