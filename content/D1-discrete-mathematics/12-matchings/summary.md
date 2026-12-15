---
title: Summary
---

- A matching is a set of edges with no common end, and a perfect matching covers every vertex (@def:matching, @def:perfect-matching). A vertex cover is a set of vertices that touches every edge (@def:vertex-cover). Always $\nu(G) \le \beta(G)$, so a matching and a cover of the same size prove each other optimal (@prop:match-weak-duality).
- Hall's theorem: a bipartite graph with the sides $X$ and $Y$ has a matching that covers $X$ if and only if $\lvert N(S) \rvert \ge \lvert S \rvert$ for every $S \subseteq X$ (@thm:hall). Each $k$-regular bipartite graph with $k \ge 1$ has a perfect matching, and each Latin rectangle extends to a Latin square.
- Kőnig's theorem: in a bipartite graph $\nu(G) = \beta(G)$ (@thm:konig). In a table of zeros and ones, the largest number of ones with no two in a line equals the smallest number of lines that contain all ones.
- An augmenting path is an alternating path between two free vertices (@def:augmenting-path). A switch along it gives a larger matching, and Berge's theorem says that a matching is maximum if and only if it has no augmenting path (@thm:berge).
- For bipartite graphs, @alg:bipartite-matching searches for an augmenting path from each vertex of $X$ in turn, and finds a maximum matching in time proportional to $n (n + m)$. Its last search gives a minimum vertex cover, or a set that fails Hall's condition.
- A stable matching has no pair that prefers each other to their partners (@def:stable-matching). The algorithm of Gale and Shapley finds one after at most $n^2$ proposals (@alg:gale-shapley, @thm:gale-shapley), and it is the best stable matching for the side that proposes.
- Tutte's theorem: a graph has a perfect matching if and only if $\operatorname{odd}(G - S) \le \lvert S \rvert$ for every set $S$ of vertices (@thm:tutte). So each 3-regular graph without bridges has a perfect matching (@thm:match-petersen).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\nu(G)$ | the largest size of a matching of $G$ | @sec:matchings-covers |
| $\beta(G)$ | the smallest size of a vertex cover of $G$ | @sec:matchings-covers |
| $\operatorname{odd}(H)$ | the number of components of $H$ with an odd number of vertices | @sec:tutte-theorem |
