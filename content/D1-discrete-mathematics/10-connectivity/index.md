---
title: Walks, paths and connectivity
---

A maze is a graph. The vertices are the places where a corridor splits or ends, and the edges are the corridors between them. To leave the maze you need a path from where you stand to the exit, and the shortest such path tells you how many corridors you must walk through. A computer finds this path by a search that spreads out from the start one step at a time, in layers, like a wave in water.

This chapter studies how a graph holds together. It starts with walks, the lists of vertices that a traveller passes, and with their special kinds: trails, paths and cycles. A graph is connected when you can get from each vertex to each other vertex, and every graph splits into connected pieces, its components. Two searches find these pieces: breadth-first search, which also finds shortest paths, and depth-first search, which also finds the edges whose loss cuts the graph. @fig:walk-trail-path shows a walk, a trail and a path in one small graph.

::: figure fig:walk-trail-path {fig=d1-walk-trail-path width=0.95}
A walk, a trail and a path in one graph. The numbers on the coloured edges are the steps that use them. The walk $(1, 2, 5, 2, 3)$ goes along the edge $25$ twice. The trail $(6, 1, 2, 3, 4, 5, 2)$ uses no edge twice, but it passes the vertex 2 twice. The path $(6, 5, 4, 3)$ repeats nothing.
:::

Then the chapter returns to the bridges of Königsberg. Euler's theorem says exactly when a connected graph has a walk that uses each edge once, and Hierholzer's algorithm finds such a walk. The question for vertices instead of edges, a cycle through each vertex once, looks similar but is much harder: no fast test is known, and Dirac's theorem gives only a sufficient condition. The chapter ends with a test for bipartite graphs: a graph is bipartite exactly when it has no cycle of odd length.

## Goals

After this chapter you can:

- tell walks, trails, paths and cycles apart, and shorten a walk to a path;
- prove that reachability is an equivalence relation, and find the connected components of a graph;
- run breadth-first search by hand and by program, and prove that it finds the distances;
- run depth-first search, and find the bridges of a graph;
- decide with Euler's theorem whether a graph has an Eulerian trail or circuit, and find one with Hierholzer's algorithm;
- prove Dirac's theorem, and show that a graph has no Hamiltonian cycle in simple cases;
- prove that a graph is bipartite exactly when it has no odd cycle, and find a two-colouring or an odd cycle by a program.

## Prerequisites

You need Chapter 9: graphs, degrees and the handshake lemma (@thm:handshake), subgraphs, bipartite graphs (@def:bipartite-graph) and the graph type of @alg:graph-type. From F1 you need [[equivalence-relation|equivalence relations]] and their [[equivalence-class|classes]] (F1 Chapter 6), proofs by [[proof-by-contradiction|contradiction]], and [[strong-induction|strong induction]] (F1 Chapter 7).
