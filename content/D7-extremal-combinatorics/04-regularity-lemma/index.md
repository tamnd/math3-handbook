---
title: Szemerédi's regularity lemma
---

The adjacency matrix of a graph is a square table with one row and one column for each vertex. A black cell in row $u$ and column $v$ means that $u$ and $v$ are adjacent. @fig:szrl-opening shows such a table twice, for one graph.

::: figure fig:szrl-opening {fig=d7-szrl-opening width=1}
The adjacency matrix of one graph with 60 vertices and 850 edges. (a) The vertices are in a random order. (b) The same graph after a new order of the rows, and the same order of the columns. The vertices now stand in three groups of 20, and the lines show the limits of the groups.
:::

In the first picture we see noise. In the second picture there are nine blocks, and each block looks like one even shade of gray. Only the order of the vertices has changed. A person far away cannot see single cells, but can describe the picture with a few numbers: three groups, and one shade for each pair of groups.

The graph was made for this picture. The surprise is the theorem of this chapter. The vertices of every graph can be divided into a bounded number of groups such that almost all pairs of groups look like an even gray. The bound depends only on the exactness that we want, and not on the graph or its size. This is Szemerédi's regularity lemma. It turns questions about large graphs into questions about small graphs with weights, and Chapter 5 uses it many times.

## Goals

After this chapter you can:

- decide in small cases whether a pair of vertex sets is $\varepsilon$-regular, and pass to large parts of a regular pair;
- compute the energy of a partition and show that it grows when a partition is not regular;
- prove Szemerédi's regularity lemma, also as a refinement of a given partition and with equal parts;
- build the reduced graph and count the edges that it ignores;
- explain why the number of parts is a tower of twos, and why irregular pairs cannot be avoided;
- prove the weak regularity lemma, which needs far fewer parts;
- prove that five properties of random graphs are equivalent, and test them on Paley graphs;
- run a test of a pair that finds a witness when the pair is not regular.

## Prerequisites

You need [[bipartite-graph|bipartite graphs]] and the handshake lemma (@thm:handshake) from D1. The inequality of Cauchy and Schwarz (@thm:cauchy-schwarz) is used often. @sec:szrl-quasirandom uses the [[graph-spectrum|eigenvalues of a graph]] (@def:gmx-spectrum, @thm:gmx-degree-bounds) and the [[paley-graph|Paley graphs]] (@def:srg-paley-graph) from D3. From P1 we use the inequality of Hoeffding (@thm:hoeffding). Chapters 1 to 3 of this book are not needed.

All graphs are finite, with no loops and no multiple edges. If nothing else is said, $G$ is a graph with the vertex set $V$, and $n = \lvert V \rvert \ge 1$ is the number of its vertices. A partition of $V$ has only nonempty parts. The number $\varepsilon > 0$ says how exact a description is. The theorems on partitions have $0 < \varepsilon \le 1$.
