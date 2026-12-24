---
title: Summary
---

- A graph is a model: it keeps the things and the links between them and forgets the rest. A multigraph may have several edges between two vertices, and Euler's parity argument settles the bridges of Königsberg.
- A simple graph $G = (V, E)$ is a finite set $V$ of vertices with a set $E$ of 2-subsets of $V$, the edges (@def:simple-graph). The degree of a vertex is the number of its neighbours (@def:degree).
- The handshake lemma: the degrees add up to $2m$ (@thm:handshake), so the number of vertices of odd degree is even (@thm:odd-degree-even). The Havel-Hakimi test decides whether a list is the degree sequence of a graph (@thm:graph-havel-hakimi, @alg:havel-hakimi).
- The special graphs $K_n$, $P_n$, $C_n$, $K_{p,q}$, $Q_d$ and the Petersen graph serve as examples and counterexamples. A graph is bipartite when its vertices split into two sides with each edge between the sides (@def:bipartite-graph).
- A subgraph keeps some vertices and edges (@def:subgraph). The induced subgraph $G[S]$ keeps all edges inside $S$ (@def:induced-subgraph). The complement $\overline{G}$ has exactly the pairs that $G$ does not have, so the degrees become $n - 1 - \deg v$ (@def:complement-graph).
- An isomorphism is a bijection of the vertices that maps edges to edges and non-edges to non-edges (@def:graph-isomorphism). To show that two graphs are not isomorphic, find an invariant that differs (@prop:isomorphism-invariants). There are $2^{\binom{n}{2}}$ labelled graphs on $n$ vertices.
- A program stores a graph by adjacency lists, with $n + 2m$ entries, or by a table with $n^2$ cells. The graph type of `examples/D1/graphs` uses lists (@alg:graph-type). In A1 terms, the powers of the adjacency table count walks.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V(G)$ | the vertex set of a graph $G$ | @sec:simple-graphs |
| $E(G)$ | the edge set of a graph $G$ | @sec:simple-graphs |
| $N(v)$ | the neighbourhood of a vertex $v$, the set of its neighbours | @sec:simple-graphs |
| $\deg(v)$ | the degree of a vertex, the number of edges that contain it | @sec:simple-graphs |
| $\delta(G)$ | the smallest degree of a vertex of a graph $G$ | @sec:simple-graphs |
| $\Delta(G)$ | the largest degree of a vertex of a graph $G$ | @sec:simple-graphs |
| $K_n$ | the complete graph on $n$ vertices | @sec:special-graphs |
| $P_n$ | the path graph with $n$ vertices | @sec:special-graphs |
| $C_n$ | the cycle graph with $n$ vertices | @sec:special-graphs |
| $K_{p,q}$ | the complete bipartite graph with sides of $p$ and $q$ vertices | @sec:special-graphs |
| $Q_d$ | the hypercube of dimension $d$, the graph on the binary words of length $d$ | @sec:special-graphs |
| $G[S]$ | the subgraph of $G$ induced by a set $S$ of vertices | @sec:subgraphs-complements |
| $\overline{G}$ | the complement of a graph $G$ | @sec:subgraphs-complements |
| $G \cong H$ | two graphs are isomorphic | @sec:isomorphism |
