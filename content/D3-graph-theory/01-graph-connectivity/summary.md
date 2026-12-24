---
title: Summary
---

- The connectivity $\kappa(G)$ is the least size of a separating set, or $n - 1$ for $K_n$. The edge connectivity $\kappa'(G)$ is the least size of an edge cut. Whitney's inequality says $\kappa \le \kappa' \le \delta$.
- A block is a maximal connected subgraph without a cut vertex. The blocks and cut vertices of a connected graph form a tree, and one depth-first search finds them.
- A graph with at least three vertices is 2-connected if and only if every two vertices lie on a common cycle, and if and only if it has an ear decomposition. Closed ears describe the 2-edge-connected graphs.
- Every 3-connected graph other than $K_4$ has an edge $e$ with $G/e$ 3-connected.
- Menger's theorem: the least size of a set that separates $A$ from $B$ equals the largest number of disjoint $A$-$B$ paths.
- Augmenting paths in the residual graph find the largest number of arc-disjoint directed paths, and a cut of the same size.
- A graph with average degree at least $4k$ has a $(k + 1)$-connected subgraph.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\kappa(G)$ | the connectivity of a graph $G$, the least number of vertices whose removal disconnects $G$ or leaves one vertex | @sec:kcon-separators |
| $\kappa'(G)$ | the edge connectivity of a graph $G$, the least number of edges whose removal disconnects $G$ | @sec:kcon-separators |
| $G/e$ | the graph $G/e$ that the contraction of the edge $e$ of $G$ gives | @sec:kcon-three-connected |
| $\deg^{+}(v)$ | the out-degree of a vertex $v$ of a directed graph, the number of arcs that leave $v$ | @sec:kcon-directed |
| $\deg^{-}(v)$ | the in-degree of a vertex $v$ of a directed graph, the number of arcs that enter $v$ | @sec:kcon-directed |
