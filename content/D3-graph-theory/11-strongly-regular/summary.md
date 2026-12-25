---
title: Summary
---

- A strongly regular graph with the parameters $(n, k, a, c)$ is $k$-regular, adjacent vertices have $a$ common neighbours, and nonadjacent ones have $c$. Examples are $C_5$, the Petersen graph $(10, 3, 0, 1)$, the rook's graphs, $T(m)$, the Clebsch graph and the complements of all of these.
- A double count gives $k(k - a - 1) = (n - k - 1)c$.
- The definition is the matrix equation $A^2 = kI + aA + c(J - I - A)$. A connected strongly regular graph has exactly three eigenvalues: $k$ once, and the roots $r$ and $s$ of $x^2 - (a - c)x - (k - c) = 0$. Their multiplicities $f$ and $g$ follow from $1 + f + g = n$ and $k + fr + gs = 0$.
- Since $f$ and $g$ are integers, either the graph is a conference graph $(4c + 1, 2c, c - 1, c)$, or $r$ and $s$ are integers. The Krein conditions and the absolute bound rule out more parameter sets.
- The Paley graph $P(p)$, for a prime $p \equiv 1 \pmod 4$, joins $x$ and $y$ when $x - y$ is a nonzero square. It is self-complementary and a conference graph.
- A graph of maximum degree $k$ and diameter 2 has at most $k^2 + 1$ vertices. The Moore graphs reach this bound and are strongly regular with $(k^2 + 1, k, 0, 1)$. By Hoffman and Singleton, $k \in \{2, 3, 7, 57\}$. The Petersen graph is the only one with $k = 3$.
- Friendship theorem: a finite graph in which every two vertices have exactly one common neighbour is a windmill. Without a centre, the graph would be strongly regular with $a = c = 1$, and the multiplicities would not be integers.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T(m)$ | the triangular graph $T(m)$, the line graph of the complete graph $K_m$ | @sec:srg-definition |
| $P(p)$ | the Paley graph $P(p)$ of a prime $p$ with $p \equiv 1 \pmod 4$ | @sec:srg-paley |
