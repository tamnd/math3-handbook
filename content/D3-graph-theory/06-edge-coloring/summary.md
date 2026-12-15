---
title: Summary
---

- An edge coloring of $G$ is a vertex coloring of the line graph $L(G)$, so $\chi'(G) = \chi(L(G))$. Greedy gives $\Delta \le \chi' \le 2\Delta - 1$. Menger's theorem for edges is Menger's theorem for vertices in a line graph.
- Kőnig's theorem: bipartite graphs have $\chi' = \Delta$. An alternating path in two colors frees a color, and bipartiteness keeps the path away from the other end of the edge.
- Vizing's theorem: simple graphs have $\chi' \le \Delta + 1$. The Misra-Gries step colors one more edge with a fan, a path swap and a rotation, and the whole algorithm takes time $O(mn)$.
- A graph is of class one if $\chi' = \Delta$ and of class two if $\chi' = \Delta + 1$. An overfull subgraph with the same largest degree forces class two. The Petersen graph is of class two, and it is the smallest snark. Deciding the class is NP-complete, even for cubic graphs.
- Multigraphs without loops have $\chi' \le \lfloor 3\Delta/2 \rfloor$, by Shannon, and $\chi' \le \Delta + \mu$, by Vizing. The Shannon triangle shows that the first bound is best possible.
- Tait's theorem: the four color theorem holds if and only if every cubic plane graph without bridges has a Tait coloring. The colors are the nonzero pairs of bits, and the colors of two faces add up to the color of the edge between them.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L(G)$ | the line graph of the graph $G$ | @sec:ecol-line-graphs |
| $\mu(G)$ | the multiplicity of the multigraph $G$ | @sec:ecol-multigraphs |
