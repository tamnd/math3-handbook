---
title: Summary
---

- $z(m, n; s, t)$ is the largest number of ones in an $m$ by $n$ matrix without an $s$ by $t$ block of ones (@def:zara-function). For wide matrices $z(m, n; 2, 2) = n + \binom{m}{2}$ (@prop:zara-wide).
- Kővári, Sós and Turán: $z(m, n; s, t) \le (t - 1)^{1/s} m \, n^{1 - 1/s} + (s - 1) n$ for all $m, n, s, t \ge 1$ (@thm:zara-kst-matrix). Since $2 \operatorname{ex}(n, K_{s,t}) \le z(n, n; s, t)$, this gives the bound for graphs (@prop:zara-graphs).
- Reiman: $z(n, n; 2, 2) \le \frac{n}{2} (1 + \sqrt{4n - 3})$, with equality exactly for the incidence matrices of projective planes (@thm:zara-reiman).
- For an odd prime $p$ the norm graph has $p^3 - p^2$ vertices of degree $p^2 - 1$ or $p^2 - 2$, and three vertices have at most 2 common neighbors (@thm:zara-norm-graph). So $\operatorname{ex}(n, K_{3,3})$ has the order $n^{5/3}$ (@cor:zara-k33).
- A cycle with a chord has paths of every length between two parts of its vertices, unless the parts are the classes of a bipartite graph (@lem:zara-ab-paths).
- Bondy and Simonovits: for $k \ge 2$ a graph on $n$ vertices without $C_{2k}$ has fewer than $8k \, n^{1 + 1/k}$ edges (@thm:zara-bondy-simonovits).
- The points of $\mathbb{F}_p^k$ and the lines with a direction $(1, z, \dots, z^{k-1})$ give a graph with $2p^k$ vertices and $p^{k+1}$ edges. It has no $C_{2j}$ for $j \in \{2, 3, 5\}$ with $j \le k$ (@thm:zara-wenger). So the exponent $1 + 1/k$ is right for $k = 2, 3, 5$ (@cor:zara-three-orders).
- A graph with at least two edges has the exponent 2 if it is not bipartite and 1 if it is a forest. For all other graphs the order is between two powers of $n$ with exponents strictly between 1 and 2 (@prop:zara-exponents).
- A unit distance graph has no $K_{2,3}$, so $u(n) \le n^{3/2}$ (@prop:zara-unit). Crossings give $u(n) \le 5 n^{4/3}$ (@exr:zara-unit-four-thirds).
- A search with sorted rows, classes of equal columns and a bound for the missing rows finds $z(n, n; 2, 2)$ for small $n$ (@alg:zara-search).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $z(m, n; s, t)$ | the largest number of ones in an $m$ by $n$ matrix without an $s$ by $t$ block of ones | @sec:zara-opening |
| $\mathbb{F}_p[\sqrt d]$ | the field of the elements $x + y \sqrt d$ with $x, y \in \mathbb{F}_p$, for a nonresidue $d$ | @sec:zara-norm-graph |
| $\bar X$ | the conjugate $x - y \sqrt d$ of $X = x + y \sqrt d$ | @sec:zara-norm-graph |
| $N(X)$ | the norm $X \bar X = x^2 - d y^2$ of $X = x + y \sqrt d$ | @sec:zara-norm-graph |
| $\theta_{k,\ell}$ | the theta graph with $\ell$ paths of length $k$ between two vertices | @sec:zara-even-cycles |
| $\gamma(z)$ | the direction $(1, z, \dots, z^{k-1})$ in $\mathbb{F}_p^k$ | @sec:zara-wenger |
| $W_k(p)$ | the graph of the points of $\mathbb{F}_p^k$ and the lines with a direction $\gamma(z)$ | @sec:zara-wenger |
| $u(P)$ | the number of pairs of points of $P$ at distance 1 | @sec:zara-unit-distances |
| $u(n)$ | the largest value of $u(P)$ for $n$ points in the plane | @sec:zara-unit-distances |
