---
title: Summary
---

- The Tanner graph of an $m \times n$ matrix joins position $i$ and check $j$ when the entry is not 0. The code has rate at least $1 - m/n$, and at least $1 - c/d$ for a $(c, d)$-regular graph.
- In a $(c, \gamma, \alpha)$ bipartite expander every nonempty set $S$ of at most $\gamma n$ positions has more than $\alpha c|S|$ neighbours.
- For $\alpha \ge 1/2$ such a set has a unique neighbour. So nonzero codewords have weight more than $\gamma n$.
- Random graphs with $c$ edges at each position are expanders with high probability, for some $\gamma > 0$, if $\alpha < 1 - 1/c$.
- For $\alpha \ge 3/4$ the bit flipping algorithm corrects every pattern of at most $\gamma n/2$ errors. With a queue it takes $O(n)$ operations.
- In a $d$-regular graph the number of edges between $S$ and $T$ differs from $d|S||T|/N$ by at most $\lambda \sqrt{|S||T|}$.
- A code on the edges, with an inner code at each vertex, has rate at least $2r_0 - 1$ and relative distance at least $\delta_0(\delta_0 - \lambda/d)$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $C(G)$ | the binary code of the Tanner graph $G$ | @sec:expc-opening |
| $c$, $d$ | the degree of the positions, and the degree of the checks or a bound for it | @sec:expc-ldpc |
| $G_{1000}$ | the random $(5, 10)$-regular graph with 1000 positions and seed 1 | @sec:expc-ldpc |
| $N(S)$ | the set of checks joined to at least one position of $S$ | @sec:expc-expanders |
| $\gamma$, $\alpha$ | the size of the small sets, as a fraction of $n$, and their expansion | @sec:expc-expanders |
| $u$, $v$ | the numbers of unsatisfied checks and of wrong positions | @sec:expc-flipping |
| $\lambda$ | the largest size of an eigenvalue other than the first one, $d$ | @sec:expc-spectral |
| $e(S, T)$ | the number of pairs $(s, t) \in S \times T$ joined by an edge | @sec:expc-spectral |
| $r_0$, $\delta_0$ | the rate and the relative distance of the inner code | @sec:expc-spectral |
