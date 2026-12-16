---
title: 'Graph algorithms: strong components, topological order and shortest paths'
---

Each chapter of this volume uses some earlier chapters. @fig:gra-opening draws the twelve chapters as the vertices of a directed graph, with an arc from $i$ to $j$ when Chapter $j$ uses Chapter $i$. A reader must read the chapters in an order in which each arc goes forward. The order $1, 2, \dots, 12$ is one such order, but it is not the only one. The graph has 24 arcs and 7200 good orders, and a program finds one of them in time proportional to the size of the graph. The longest chain of arcs, $1, 2, 4, 6, 8, 11, 12$, has seven chapters, so no plan can read Chapter 12 before six other chapters.

::: figure fig:gra-opening {fig=d12-gra-opening width=0.95}
The twelve chapters of this volume in the order $1, 2, 3, 4, 10, 5, 6, 7, 8, 9, 11, 12$, which Kahn's algorithm (@alg:gra-kahn) gives. An arc from $i$ to $j$ means that Chapter $j$ uses Chapter $i$, and every arc goes from left to right. The arcs of the longest chain $1, 2, 4, 6, 8, 11, 12$ are in the accent colour.
:::

This chapter treats directed graphs. Each arc has a direction, and a path must follow the directions. Depth-first search gives each vertex two times, and these times hold most of the information that the chapter needs. They decide whether the graph has a cycle, they give an order in which every arc goes forward, and two searches find the strong components, the classes of vertices that reach each other. Then the arcs get weights, which may be negative. The algorithm of Bellman and Ford finds the shortest paths from one vertex in $O(n(n + m))$ steps and detects cycles of negative weight. The algorithm of Floyd and Warshall finds all shortest paths in $O(n^3)$ steps, and Johnson's method does the same with $n$ runs of Dijkstra's algorithm. Last, systems of inequalities $x_j - x_i \le b$ turn into shortest paths.

The Go package `examples/D12/graphs` holds a type `Digraph` with lists of weighted arcs and all algorithms of the chapter. Chapters 9, 11 and 12 use it.

## Goals

After this chapter you can:

- store a directed graph with lists of arcs, and find the vertices that a vertex reaches by breadth-first search;
- give the discovery and finish times of a depth-first search, prove the parenthesis lemma and the white-path theorem, and classify the arcs;
- decide whether a directed graph has a cycle, and find an order of its vertices in which every arc goes forward, by finish times or by Kahn's algorithm;
- count the paths and find the longest paths of an acyclic graph in $O(n + m)$ steps;
- find the strong components with the algorithm of Kosaraju and Sharir and prove it correct, run Tarjan's algorithm, and decide 2-satisfiability with them;
- find the shortest paths from one vertex with negative arcs by the Bellman-Ford algorithm, and detect a cycle of negative weight;
- find all shortest paths by the Floyd-Warshall algorithm or by Johnson's reweighting, and the transitive closure by Warshall's algorithm;
- solve a system of difference constraints, or show that it has no solution.

## Prerequisites

From D1 you need [[walk|walks]] and paths (@def:walk, @def:path, @prop:walk-contains-path), [[adjacency-list|adjacency lists]], breadth-first search (@alg:bfs, @thm:bfs-distance), depth-first search (@alg:dfs, @prop:conn-dfs-ancestor) and Dijkstra's algorithm (@alg:dijkstra, @thm:dijkstra-correct). From F1 you need [[equivalence-relation|equivalence relations]] (@def:equivalence-relation) and [[partial-order|partial orders]]. From Chapter 1 you need the word RAM (@def:amz-word-ram) and loop invariants (@sec:amz-invariants), and from Chapter 4 the binary heap with DecreaseKey (@alg:dst-decrease-key, @prop:dst-heap-ops).
