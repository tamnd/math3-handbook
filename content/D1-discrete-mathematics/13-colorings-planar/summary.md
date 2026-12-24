---
title: Summary
---

- A coloring with $k$ colors gives the vertices colors from $\{1, \dots, k\}$ so that the two ends of each edge differ (@def:coloring). The chromatic number $\chi(G)$ is the least such $k$ (@def:chromatic-number).
- A clique forces $\chi(G) \ge \omega(G)$, and small independent sets force $\chi(G) \ge n / \alpha(G)$ (@prop:col-lower-bounds).
- The greedy algorithm colors the vertices in a fixed order, each with the least free color (@alg:greedy-coloring). It uses at most $\Delta(G) + 1$ colors (@thm:greedy-bound). The order matters (@ex:col-crown).
- A graph is 2-colorable exactly when it is bipartite, and exactly when it has no odd cycle (@thm:col-two-colorable). The cycle $C_n$ has $\chi = 2$ for even $n$ and $\chi = 3$ for odd $n$ (@prop:odd-cycle-chromatic).
- Brooks's theorem: a connected graph that is neither complete nor an odd cycle has $\chi(G) \le \Delta(G)$ (@thm:brooks).
- A plane graph is a graph drawn without crossings, and its drawing divides the plane into faces (@def:plane-graph, @def:face).
- Euler's formula: a connected plane graph has $v - e + f = 2$ (@thm:euler-formula).
- A connected planar graph with $v \ge 3$ has $e \le 3v - 6$, and $e \le 2v - 4$ without triangles (@prop:planar-edge-bound). So $K_5$ and $K_{3,3}$ are not planar (@cor:col-k5-k33), and every planar graph has a vertex of degree at most 5 (@cor:col-degree-five).
- Every planar graph is 5-colorable (@thm:five-color), by induction and one swap of two colors along a Kempe chain (@lem:col-kempe-swap). Four colors suffice too (@thm:four-color), but all known proofs use a computer.
- An edge coloring gives adjacent edges different colors (@def:edge-coloring). The chromatic index satisfies $\Delta \le \chi'(G) \le \Delta + 1$ (@thm:col-vizing), and $\chi'(K_n) = n - 1$ for even $n$, by a round robin (@prop:col-round-robin).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\chi(G)$ | the chromatic number of a graph $G$, the least $k$ for which $G$ has a proper coloring with $k$ colors | @sec:vertex-colorings |
| $\alpha(G)$ | the independence number of a graph $G$, the largest size of an independent set of vertices | @sec:vertex-colorings |
| $\chi'(G)$ | the chromatic index of a graph $G$, the least $k$ for which $G$ has a proper edge coloring with $k$ colors | @sec:edge-colorings |
