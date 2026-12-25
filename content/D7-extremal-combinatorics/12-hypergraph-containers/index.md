---
title: Hypergraph containers
---

At a meeting of seven people some pairs shake hands, but no three people all shake hands with each other. How many patterns of handshakes are possible? The answer is $133\,501$. For ten people a list of the patterns is already hopeless.

There is another way to hold all these patterns in the hand. We can look for a few larger graphs such that each graph without a triangle is a part of one of them. @fig:hcon-opening does this for five vertices, where three graphs are enough.

::: figure fig:hcon-opening {fig=d7-hcon-opening width=1}
Up to the names of the vertices, there are 14 graphs on five vertices without a triangle. The three graphs with thick lines contain all of them. Each of the other 11 graphs stands in the row of the first thick graph that contains it. The gray lines show the edges of the thick graph that it does not use.
:::

For large $n$ we cannot find so few graphs without a triangle that contain all the others. But we can if we allow the larger graphs to have some triangles, only a few compared with $n^3$. The larger graphs are called containers. Their number is tiny compared with the number of the graphs that they contain.

This chapter proves the hypergraph container theorem, the milestone of this volume. J. Balogh, R. Morris and W. Samotij found it, and so did D. Saxton and A. Thomason. It turns a question on all graphs without a given subgraph into a question on a short list of graphs. We use it to count such graphs, to describe a typical one, and to find the largest ones inside a random graph. The same theorem counts sets of whole numbers without a solution of $x + y = z$.

## Goals

After this chapter you can:

- run the algorithm of D. Kleitman and K. Winston on a graph, and write down the fingerprint and the container of an independent set;
- show that there are at most $2^{Cn^{3/2}}$ graphs on $n$ labeled vertices without a 4-cycle;
- state the container lemma with all its conditions, and prove it in full;
- compute the 2-density of a graph, and use it to choose the numbers in the container lemma;
- show that there are $2^{\operatorname{ex}(n, H) + o(n^2)}$ graphs without $H$, and that almost all graphs without a triangle are nearly bipartite;
- prove the theorem of Conlon and Gowers and of Schacht on the largest $H$-free subgraph of a random graph;
- count the sum-free subsets of $[n]$ up to a factor $2^{o(n)}$.

## Prerequisites

From this volume you need the [[turan-density]] and [[supersaturation]] (@thm:esst-supersaturation), and one lemma on graphs that are far from bipartite (@lem:tstb-far). From D3 you need [[extremal-number|extremal numbers]] (@def:tur-extremal-number). From D4 you need the random graph $G(n, p)$ (@def:gnp-model), and from P1 the bound of Chernoff (@thm:chernoff-bound). Nothing from Chapters 3 to 11 is needed for the main theorems.

All graphs are finite, simple and labeled: two graphs on $[n] = \{1, \dots, n\}$ are equal only if they have the same edges. A graph is $H$-free if it has no subgraph isomorphic to $H$, induced or not. A *copy* of $H$ in $G$ is a subgraph of $G$ that is isomorphic to $H$. We write $v(G)$ and $e(G)$ for the numbers of vertices and edges, and $G[U]$ for the subgraph induced by the set $U$ of vertices. The function $\log$ is the natural logarithm.
