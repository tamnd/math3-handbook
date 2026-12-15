---
title: Colorings and planar graphs
---

Take a map of countries and color it so that two countries with a common border get different colors. How many colors do you need? In 1852 F. Guthrie colored a map of the counties of England and found that four colors were enough. He asked whether four colors suffice for every map. The question took 124 years to answer, and the answer needed a computer. This chapter proves that five colors suffice, and it builds the tools for that proof.

::: figure fig:map-coloring {fig=d1-map-coloring width=0.95}
A map of eleven countries and its graph. (a) The map in four colors; two countries with a common border have different colors. (b) A vertex for each country and an edge for each common border. The country with color 4 touches five others, which form an odd cycle around it, so three colors are not enough.
:::

@fig:map-coloring shows the first step: a map becomes a graph. Each country is a vertex, and an edge joins two countries with a common border. A coloring of the map is then a coloring of the vertices of the graph in which the two ends of each edge differ. Colorings make sense for every graph, and they describe many tasks of planning. The exams of a school must go into time slots so that no student has two exams at once. The radio stations of a region need frequencies so that close stations do not disturb each other. In each case the colors are the slots, and the question is how few colors you need.

The first half of the chapter treats colorings of all graphs. We define the chromatic number, the least number of colors, and bound it from below by cliques and from above by a greedy algorithm. Graphs with two colors are the bipartite graphs, and odd cycles are the obstacle. Brooks's theorem, stated without proof, improves the greedy bound by one in almost all cases. The second half treats the graphs of maps, the planar graphs. Euler's formula $v - e + f = 2$ controls their numbers of edges and faces. It shows that $K_5$ and $K_{3,3}$ are not planar, and that each planar graph has a vertex of small degree. From there a short induction gives six colors, and a swap of colors along Kempe chains gives five. The chapter ends with colorings of edges, the schedule of a tournament.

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

You need Chapter 9: [[simple-graph|simple graphs]] (@def:simple-graph), [[vertex-degree|degrees]] (@def:degree), [[subgraph|subgraphs]] (@def:subgraph), [[bipartite-graph|bipartite graphs]] (@def:bipartite-graph) and the handshake count @thm:handshake. You need Chapter 10: paths, cycles and connected graphs (@def:path, @def:cycle, @def:connected), and the theorem that a graph is bipartite exactly when it has no odd cycle (@thm:bipartite-odd-cycle). Section 5 uses trees and their leaves from Chapter 11 (@def:tree, @prop:tree-two-leaves). Section 8 uses matchings from Chapter 12 (@def:matching). From F1 you need [[function|functions]] and [[proof-by-induction|proofs by induction]]. Section 5 uses a fact about curves in the plane, the Jordan curve theorem, which we state and do not prove.
