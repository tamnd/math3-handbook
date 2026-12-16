---
title: Summary
---

- A disjoint-set structure keeps a partition under MakeSet, Find and Union (@def:ufd-disjoint-sets). Linked lists that relabel the shorter list cost $O(m + n \log n)$ (@prop:ufd-lists).
- A forest with union by rank (@def:ufd-rank, @alg:ufd-union) has ranks that grow along paths, roots of rank $r$ with at least $2^r$ nodes, and ranks at most $\log_2 n$ (@prop:ufd-rank-properties). At most $n/2^r$ nodes have the rank $r$ (@lem:ufd-rank-count). A find without compression costs $O(\log n)$.
- Path compression (@alg:ufd-find) hangs each node of a find path below the root. With the iterated logarithm $\log^{*}$ (@def:ufd-log-star) and blocks of ranks, $m$ operations cost $O(m \log^{*} n)$ (@thm:ufd-log-star).
- Ackermann's function $A_0(j) = j + 1$, $A_k(j) = A_{k-1}^{(j+1)}(j)$ (@def:ufd-ackermann) has $A_1(j) = 2j + 1$, $A_2(j) = 2^{j+1}(j + 1) - 1$, $A_3(1) = 2047$ and $A_4(1) > 2^{2048}$ (@prop:ufd-ackermann-values). Its inverse $\alpha(n)$ (@def:ufd-inverse-ackermann) is at most 4 for $n \le 2^{2048}$ (@prop:ufd-alpha-small).
- The level and the iteration of a node (@def:ufd-level) give the potential $(\alpha(n) - \mathrm{level}(x)) \, \mathrm{rank}(x) - \mathrm{iter}(x)$, which never grows at a non-root (@lem:ufd-potential-drop). A link costs at most $\alpha(n) + 1$ and a find at most $\alpha(n) + 2$, amortized, so $m$ operations cost $O(m \, \alpha(n))$ (@thm:ufd-alpha).
- Path halving (@alg:ufd-halving) and path splitting keep the bound. Pointer algorithms and the cell probe model need $\Omega(m \, \alpha(m, n))$ (@thm:ufd-lower-bound).
- Union-find runs Kruskal's algorithm in $O(m \log m)$, the offline least common ancestors in $O((n + q) \, \alpha(n))$ (@alg:ufd-offline-lca, @thm:ufd-lca), and percolation on a grid (@alg:ufd-percolation).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\log^{*} x$ | the iterated logarithm, the number of times $\log_2$ brings $x$ down to at most 1 | @sec:ufd-log-star |
| $A_k(j)$ | Ackermann's function, $A_0(j) = j + 1$ and $A_k(j) = A_{k-1}^{(j+1)}(j)$ | @sec:ufd-ackermann |
| $\alpha(n)$ | the inverse Ackermann function, the least $k$ with $A_k(1) \geq n$ | @sec:ufd-ackermann |
