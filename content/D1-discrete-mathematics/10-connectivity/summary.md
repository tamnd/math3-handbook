---
title: Summary
---

- A walk follows edges from vertex to vertex. A trail repeats no edge, a path repeats no vertex, and a cycle is a closed walk of length at least 3 that repeats only its first vertex (@def:walk, @def:trail, @def:path, @def:cycle). Every walk from $u$ to $v$ contains a path from $u$ to $v$ (@prop:walk-contains-path).
- Reachability is an equivalence relation, and its classes are the components of the graph (@def:connected, @def:connected-component). A graph with $n$ vertices and $m$ edges has at least $n - m$ components.
- The distance $d(u, v)$ is the length of a shortest path (@def:graph-distance). Breadth-first search uses a queue and finds all distances from one vertex in time proportional to $n + m$ (@alg:bfs, @thm:bfs-distance).
- Depth-first search follows one route as far as it can before it turns back (@alg:dfs). Each edge not in its tree joins a vertex to an ancestor, and this property finds the bridges (@def:bridge).
- A connected multigraph has an Eulerian circuit exactly when all degrees are even, and an Eulerian trail exactly when at most two degrees are odd (@thm:euler-trail). Hierholzer's algorithm splices closed trails into one circuit (@alg:hierholzer).
- A Hamiltonian cycle visits each vertex once (@def:hamiltonian-cycle). No fast test is known. A graph with $n \ge 3$ vertices and all degrees at least $n/2$ is Hamiltonian (@thm:dirac).
- A graph is bipartite exactly when it has no odd cycle (@thm:bipartite-odd-cycle). Breadth-first search finds the two sides or an odd cycle.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $d(u, v)$ | the distance between two vertices of a graph, the length of a shortest path | @sec:breadth-first-search |
