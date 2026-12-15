---
title: "Edge coloring and Vizing's theorem"
---

Every vertex of the Petersen graph has three edges, so an edge coloring needs at least three colors. Three colors are not enough. @fig:ecol-opening shows a coloring with four colors, and the fourth color is on two edges only. A search shows that no coloring with four colors does better.

::: figure fig:ecol-opening {fig=d3-ecol-opening width=0.42}
The Petersen graph with an edge coloring by four colors. No two edges at a vertex have the same color. The fourth color is on two edges, and a search shows that one edge is not enough.
:::

D1 defined the [[chromatic-index|chromatic index]] $\chi'(G)$ and stated Vizing's theorem: every graph has $\Delta(G) \le \chi'(G) \le \Delta(G) + 1$. So each graph is in one of two classes, and the second class is the hard one. This chapter proves Vizing's theorem by an algorithm, proves Kőnig's theorem that bipartite graphs are in the first class, and finds graphs in the second class. Multigraphs need more colors, and Shannon's bound tells how many. The chapter ends with Tait's link between edge colorings with three colors and the four color theorem.

## Goals

After this chapter you can:

- translate between edge colorings of $G$ and vertex colorings of its line graph, and derive Menger's theorem for edges from the form for vertices;
- color the edges of a bipartite graph with $\Delta$ colors by alternating paths;
- prove Vizing's theorem with fans and alternating paths, and run the Misra-Gries algorithm;
- show that a graph is in the second class by counting edges or by parity, and prove that the Petersen graph is in it;
- prove Shannon's bound for multigraphs;
- prove Tait's theorem, which turns the four color theorem into a statement about edge colorings of cubic graphs.

## Prerequisites

From D1 you need [[edge-coloring|edge colorings]] and the chromatic index (@def:edge-coloring), the lower bound @eq:col-index-lower, the colorings of complete graphs (@prop:col-round-robin), [[greedy-coloring|greedy coloring]] (@thm:greedy-bound), [[kempe-chain|Kempe chains]] (@def:col-kempe-chain), [[plane-graph|plane graphs]] with their faces, and the four color theorem (@thm:four-color). From Chapter 1 you need Menger's theorem (@thm:kcon-menger). From Chapter 3 you need [[one-factorization|1-factorizations]] and Kőnig's theorem on regular bipartite graphs (@thm:fctr-regular-bipartite). From Chapter 4 you need that the Petersen graph is not Hamiltonian (@thm:ham-petersen).
