---
title: "List coloring and Thomassen's five choosability theorem"
---

The graph $K_{3,3}$ is bipartite, so two colors are enough to color it. Now let each vertex choose its color from a list of its own. In @fig:lcol-opening each vertex has a list of two colors, and the six vertices cannot all choose. Two colors on every list are less than two colors in total.

::: figure fig:lcol-opening {fig=d3-lcol-opening width=0.42}
The graph $K_{3,3}$ with a list of two colors at each vertex. Both sides carry the lists $\{1, 2\}$, $\{1, 3\}$ and $\{2, 3\}$. No choice of a color from each list gives different colors to the ends of every edge.
:::

This chapter studies colorings from lists. The least list size that always works is the choice number $\operatorname{ch}(G)$. It is at least the chromatic number, and it can be much larger: some bipartite graphs need lists of any size we like. The main result is Thomassen's theorem that every planar graph has a coloring from lists of size five. Lists of size four are not enough, by a planar graph of Voigt. The chapter ends with Galvin's theorem on lists at the edges of a bipartite graph, whose proof uses the stable matchings of D1.

## Goals

After this chapter you can:

- define list colorings and the choice number, and bound it by $\chi$ and by $\operatorname{col}$;
- show that a given graph is not $k$-choosable by building lists, and prove that the gap between $\operatorname{ch}$ and $\chi$ has no bound;
- prove that even cycles are 2-choosable, and reduce a graph to its core;
- prove the list form of Brooks's theorem for 2-connected graphs;
- prove Thomassen's theorem by induction on near-triangulations, and run it as an algorithm;
- check Voigt's example of a planar graph that is not 4-choosable;
- color a graph from lists with a kernel-perfect orientation, and prove Galvin's theorem with stable matchings.

## Prerequisites

From D1 you need [[coloring|colorings]] and the chromatic number, and [[greedy-coloring|greedy coloring]] (@thm:greedy-bound). You also need [[plane-graph|plane graphs]] with their faces (@def:plane-graph, @def:face), the edge bounds for planar graphs (@prop:planar-edge-bound), the five color theorem (@thm:five-color), Hall's theorem (@thm:hall) and [[stable-matching|stable matchings]] with the algorithm of Gale and Shapley (@def:stable-matching, @thm:gale-shapley). From Chapter 1 you need [[graph-block|blocks]] (@def:kcon-block) and [[directed-graph|directed graphs]] with out-degrees (@def:kcon-directed-graph). From Chapter 5 you need the coloring number $\operatorname{col}(G)$ (@def:vcol-degenerate) and Brooks's theorem (@thm:vcol-brooks). From Chapter 6 you need the line graph (@def:ecol-line-graph) and Kőnig's theorem on edge colorings (@thm:ecol-konig).
