---
title: Summary
---

- A randomized algorithm runs on a word RAM that can also draw uniform random numbers (@def:mcut-random-ram). A Las Vegas algorithm is always right, and its running time is random (@def:mcut-las-vegas). A Monte Carlo algorithm has a time bound, and it is right with probability at least $q(n)$ (@def:mcut-monte-carlo).
- A Las Vegas algorithm stopped at twice its mean time is a Monte Carlo algorithm with error at most $1/2$ (@prop:mcut-stop-early). A Monte Carlo algorithm whose answers can be checked becomes a Las Vegas algorithm with mean time at most $(t + t')/q$ (@prop:mcut-check-restart).
- With one-sided error, $k$ independent runs fail with probability at most $(1 - q)^k \le e^{-qk}$, so $\lceil \ln(1/\delta)/q \rceil$ runs give the error $\delta$ (@prop:mcut-amplify).
- The contraction of an edge of a multigraph merges its ends, keeps the parallel edges and removes the loops (@def:mcut-contraction). The contraction algorithm contracts uniformly random edges until two vertices are left (@alg:mcut-contract).
- A contraction never makes the minimum cut smaller, and each vertex has degree at least $\lambda(G)$. So a fixed minimum cut survives with probability at least $\prod_{i=3}^{n} (1 - 2/i) = 2/(n(n - 1))$ (@thm:mcut-karger), and $\lceil \binom{n}{2} \ln n \rceil$ runs find a minimum cut with probability at least $1 - 1/n$.
- The events for different minimum cuts are disjoint, so a connected multigraph has at most $\binom{n}{2}$ minimum cuts, and the cycle $C_n$ has exactly that many (@cor:mcut-count). For $2\alpha = r$ an integer, there are at most $(2^{r-1} - 1)\binom{n}{r}$ $\alpha$-minimum cuts, fewer than $n^{2\alpha}$ (@prop:mcut-near-minimum).
- The Karger-Stein algorithm contracts to $\lceil 1 + n/\sqrt{2} \, \rceil$ vertices twice, recurses on both results and keeps the smaller cut (@alg:mcut-karger-stein). It succeeds with probability at least $1/(\log_2 n + 19)$ in $O(n^2 \log n)$ steps, and $O(\log^2 n)$ runs give the error $1/n$ in $O(n^2 \log^3 n)$ steps (@thm:mcut-karger-stein).
- The algorithm of Kruskal on a uniformly random order of the edges, stopped at two trees, is the contraction algorithm (@prop:mcut-kruskal). With random weights, the cut comes from the minimum spanning tree without its heaviest edge.
- Karger found a minimum cut of a graph with weights in $O(m \log^3 n)$ steps with high probability, by tree packings (@thm:mcut-karger-near-linear, stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lambda(G)$ | the size of a minimum cut of a multigraph $G$, the least number of edges between the two sides of a cut | @sec:mcut-kinds |
| $G/e$ | the multigraph that the contraction of the edge $e$ of $G$ gives, with parallel edges kept and loops removed | @sec:mcut-contraction |
