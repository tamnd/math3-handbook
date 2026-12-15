---
title: Exercises
---

::: exercise exr:gmat-tutte-small {level=1 compute=true}
Find $\nu$, the deficiency and a barrier of each graph, and check your answers with `Max`, `GallaiEdmonds` and `Odd` of `examples/D3/blossom`.

1. The star $K_{1,4}$.
2. The path $P_7$ with 7 vertices.
3. Two triangles joined by one edge.
4. The graph of @fig:gmat-opening.
5. The complete bipartite graph $K_{2,5}$.
:::

::: exercise exr:gmat-find-barrier {level=1}
The tree $T$ is the path $a\,b\,c\,d\,e$ with an extra leaf $f$ at $b$ and an extra leaf $g$ at $d$. Find $\nu(T)$ and a barrier of $T$. Then show that $\emptyset$, $\{a_1\}$ and $\{a_1, a_2\}$ are all barriers of the graph of @fig:gmat-gallai-edmonds.
:::

::: exercise exr:gmat-ge-path-star {level=1}
Find the sets $D$, $A$ and $C$ of the path $P_n$ for $n$ even and for $n$ odd, and of the star $K_{1,k}$ for $k \ge 2$.
:::

::: exercise exr:gmat-tree-unique {level=2}
Prove that a tree has at most one perfect matching.
:::

::: exercise exr:gmat-petersen-minus {level=2}
Let $P$ be the Petersen graph. Prove that $P - v$ has a matching with 4 edges for each vertex $v$, and that $P - u - v$ has a perfect matching for any two vertices $u$ and $v$.
:::

::: exercise exr:gmat-edge-through {level=2}
Let $G$ be 3-regular without bridges, and let $xy$ be an edge of $G$. Prove that some perfect matching of $G$ contains $xy$. Apply @thm:gmat-tutte to $G - x - y$, and follow the proof of @cor:gmat-petersen-again.
:::

::: exercise exr:gmat-blossom-run {level=2}
Run @alg:gmat-blossom by hand on the graph with the vertices $1, \dots, 9$ and the edges $12$, $23$, $34$, $37$, $45$, $56$, $67$, $48$ and $89$. Start from the matching $\{45, 67, 89\}$. Keep the queue first in, first out, and let each vertex scan its neighbours in increasing order. Record each new odd vertex, each shrink and each augmentation. At the end give the barrier $A$ and check @eq:gmat-tutte-berge with it.
:::

::: exercise exr:gmat-cube-gallai {level=2}
Find $\alpha$, $\beta$, $\nu$ and $\beta'$ for the cube $Q_3$ and for the Petersen graph, and check @thm:gmat-gallai-identities.
:::

::: exercise exr:gmat-factor-critical-condition {level=2}
Prove that a graph $G$ is factor-critical if and only if $\operatorname{odd}(G - S) \le \lvert S \rvert - 1$ for every nonempty set $S$ of vertices.
:::

::: exercise exr:gmat-tutte-berge-from-tutte {level=3}
Complete the proof of @thm:gmat-tutte-berge. Let $d = \operatorname{def}(G)$, and let $G'$ be $G$ with $d$ new vertices, each adjacent to all other vertices. Prove that $G'$ satisfies the condition of @thm:gmat-tutte.
:::

::: exercise exr:gmat-factor-critical-ears {level=3}
Let $H$ be factor-critical, and let $P$ be an ear or a closed ear of $H$ with an odd number of edges. Prove that $H \cup P$ is factor-critical. This completes the proof of @thm:gmat-factor-critical-ears.
:::

::: exercise exr:gmat-stability {level=3}
Prove @lem:gmat-stability. For $D(G - a) \subseteq D(G)$, take $v \in D(G - a)$, a maximum matching $M'$ of $G - a$ that misses $v$, a vertex $b \in D(G)$ adjacent to $a$, and a maximum matching $N$ of $G$ that misses $b$. Study the component of $M' \mathbin{\triangle} N$ that contains $b$.
:::

::: exercise exr:gmat-dulmage-mendelsohn {level=3}
Let $G$ be bipartite with the sides $X$ and $Y$, and with the sets $D$, $A$ and $C$.

1. Prove that $D$ is an independent set.
2. Prove that $A \cup (C \cap X)$ is a vertex cover with $\nu(G)$ vertices. Deduce Kőnig's theorem (@thm:konig).
:::

::: exercise exr:gmat-nested-blossoms {level=3}
Prove that the vertices that @alg:gmat-blossom shrinks into one vertex induce a factor-critical subgraph of $G$, even when the blossom contains other blossoms [@edmonds1965]. Compare with part 1 of @thm:gmat-gallai-edmonds.
:::

::: exercise exr:gmat-tutte-matrix {level=4}
Let $G$ have the vertices $1, \dots, n$. Its Tutte matrix $T$ has $T_{ij} = x_{ij}$ and $T_{ji} = -x_{ij}$ for each edge $ij$ with $i < j$, with a new variable $x_{ij}$ for each edge, and $T_{ij} = 0$ otherwise. Prove that $\det T$ is not the zero polynomial if and only if $G$ has a perfect matching [@tutte1947]. Pair each permutation with an odd cycle with the permutation that runs one odd cycle backward.
:::

::: exercise exr:gmat-anderson {level=4}
Prove @thm:gmat-tutte from Hall's theorem, as Anderson did [@anderson1971]. Let $G$ satisfy Tutte's condition, and let $S$ be a largest set with $\operatorname{odd}(G - S) = \lvert S \rvert$. Prove that $G - S$ has no even components, that each odd component is factor-critical, and that Hall's condition holds between $S$ and the odd components.
:::

::: exercise exr:gmat-blocks {level=4}
Prove that a graph is factor-critical if and only if it is connected and each of its blocks is factor-critical [@lovasz1986].
:::
