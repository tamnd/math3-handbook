---
title: Szemerédi's regularity lemma
---

A graph can be given by its adjacency matrix: a square table with one row and one column for each vertex, in which a black cell in row $u$ and column $v$ means that $u$ and $v$ are adjacent. @fig:szrl-opening shows such a table for a graph with 60 vertices and 850 edges, twice.

::: figure fig:szrl-opening {fig=d7-szrl-opening width=1}
The adjacency matrix of one graph with 60 vertices and 850 edges. (a) The vertices are in a random order. (b) The same graph after a new order of the rows, and the same order of the columns. The vertices now stand in three groups of 20, and the lines show the limits of the groups.
:::

In the first picture we see noise. In the second picture there are nine blocks, and each block looks like a field of one even shade of gray. Nothing about the graph has changed, only the order of its vertices. A person who stands far away cannot see single cells, but can describe the picture with a few numbers: three groups, and one shade for each pair of groups.

The graph was made for this picture, so the success is no surprise. The surprise is the theorem of this chapter. Every graph has such an order: its vertices can be divided into a bounded number of groups such that almost all pairs of groups look like an even gray. The bound depends only on the exactness that we want, and not on the graph or its number of vertices. This is Szemerédi's regularity lemma. It turns questions about large graphs into questions about small graphs with weights, and Chapter 5 uses it many times.

## Goals

After this chapter you can:

- compute the density of a pair of vertex sets and decide in small cases whether the pair is $\varepsilon$-regular;
- pass from a regular pair to large parts of it, and find the vertices with a typical degree;
- compute the energy of a partition and show that it grows when a partition is not regular;
- prove Szemerédi's regularity lemma, its form that refines a given partition, and its form with parts of equal size;
- build the reduced graph of a regular partition and count the edges that it ignores;
- explain why the number of parts is a tower of twos, and why irregular pairs cannot be avoided;
- prove the weak regularity lemma, which needs far fewer parts;
- prove that five properties of random graphs are equivalent, and test them on Paley graphs;
- run a test of a pair that finds a witness when the pair is not regular.

## Prerequisites

You need graphs, [[bipartite-graph|bipartite graphs]] and the handshake lemma (@thm:handshake) from D1, and the inequality of Cauchy and Schwarz (@thm:cauchy-schwarz). @sec:szrl-quasirandom uses the [[graph-spectrum|eigenvalues of a graph]] (@def:gmx-spectrum, @thm:gmx-degree-bounds) and the [[paley-graph|Paley graphs]] (@def:srg-paley-graph) from D3. From P1 the exercises use the inequality of Hoeffding (@thm:hoeffding). Chapters 1 to 3 of this book are not needed.

All graphs are finite, with no loops and no multiple edges. If nothing else is said, $G$ is a graph with the vertex set $V$, and $n = \lvert V \rvert \ge 1$ is the number of its vertices. A partition of $V$ has only nonempty parts. The number $\varepsilon$ says how exact a description is, and $0 < \varepsilon \le 1$ always holds.
