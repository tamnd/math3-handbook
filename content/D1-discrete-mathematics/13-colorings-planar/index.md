---
title: Colorings and planar graphs
---

Take a map of countries and color it so that two countries with a common border get different colors. How many colors do you need? In 1852 F. Guthrie asked whether four colors suffice for every map. The answer took 124 years and needed a computer. This chapter proves that five colors suffice.

::: figure fig:map-coloring {fig=d1-map-coloring width=0.95}
A map of eleven countries and its graph. (a) The map in four colors; two countries with a common border have different colors. (b) A vertex for each country and an edge for each common border. The country with color 4 touches five others, which form an odd cycle around it, so three colors are not enough.
:::

@fig:map-coloring shows the first step: a map becomes a graph, with a vertex for each country and an edge for each common border. A coloring of the map is then a coloring of the vertices in which the two ends of each edge differ. Colorings make sense for every graph, and they describe many tasks of planning.

## Goals

After this chapter you can:

- find the chromatic number of small graphs, with a coloring for the upper bound and a clique or an odd cycle for the lower bound;
- run the greedy coloring algorithm, prove the bound $\chi(G) \le \Delta(G) + 1$, and explain why the order of the vertices matters;
- prove that a graph is 2-colorable exactly when it has no odd cycle, and state Brooks's theorem;
- prove Euler's formula $v - e + f = 2$ for connected plane graphs by induction on the number of edges;
- use the bound $e \le 3v - 6$ to prove that $K_5$ and $K_{3,3}$ are not planar;
- prove the five color theorem with Kempe chains, and tell the history of the four color theorem;
- color the edges of a complete graph with an even number of vertices by a round robin schedule.

## Prerequisites

You need Chapter 9: [[simple-graph|simple graphs]] (@def:simple-graph), [[vertex-degree|degrees]] (@def:degree), [[subgraph|subgraphs]] (@def:subgraph), [[bipartite-graph|bipartite graphs]] (@def:bipartite-graph) and the handshake count @thm:handshake. You need Chapter 10: paths, cycles and connected graphs (@def:path, @def:cycle, @def:connected), and the odd-cycle test for bipartite graphs (@thm:bipartite-odd-cycle). Section 5 uses trees and their leaves from Chapter 11 (@def:tree, @prop:tree-two-leaves). Section 8 uses matchings from Chapter 12 (@def:matching). From F1 you need [[function|functions]] and [[proof-by-induction|proofs by induction]]. Section 5 states the Jordan curve theorem without proof.
