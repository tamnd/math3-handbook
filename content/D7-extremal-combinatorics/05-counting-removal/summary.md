---
title: Summary
---

- A set of triples such that no 6 points contain 3 of them is, up to $\frac{n}{4}$ triples, linear. Its triples are the triangles of a graph in which each edge is in exactly one triangle (@lem:rmvl-linear and @prop:rmvl-triangles).
- A set $A$ of residues modulo an odd $m$ without three terms in progression gives $m \lvert A \rvert$ such triples on $3m$ points (@prop:rmvl-construction).
- Three regular pairs with densities at least $2 \varepsilon$ contain many triangles, and nearly as many as a random graph if $\varepsilon$ is small compared with the densities (@lem:rmvl-triangle-counting). For a general graph $H$ the count differs from the random one by at most $\varepsilon \, e(H)$ times the number of all tuples (@thm:rmvl-counting).
- Regular pairs contain a copy of $H$ if $\varepsilon$ is small compared with $d^{\Delta(H)}$, and this holds also for large $H$ (@lem:rmvl-embedding).
- A graph with at most $\delta n^h$ copies of $H$ can be made $H$-free by the deletion of at most $\varepsilon n^2$ edges (@thm:rmvl-triangle-removal for triangles, @thm:rmvl-graph-removal for all $H$). The number $\delta$ cannot be a power of $\varepsilon$ (@ex:rmvl-power).
- $f(n; 6, 3) = o(n^2)$ (@thm:rmvl-ruzsa-szemeredi), but Behrend's sets give more than $n^{2 - \gamma}$ triples for each $\gamma > 0$ and all large $n$ (@prop:rmvl-lower).
- Dense subsets of the grid contain corners (@thm:rmvl-corners), and this gives Roth's theorem $r_3(n) = o(n)$ (@cor:rmvl-roth).
- An $H$-free graph with nearly $t_r(n)$ edges, where $\chi(H) = r + 1$, is near $T_r(n)$ (@thm:rmvl-stability).
- $\operatorname{ex}(n, H) = t_r(n)$ holds for all large $n$ if and only if $H$ has a critical edge (@thm:rmvl-critical). Odd cycles and wheels with an odd rim are examples.
- A fixed number of random vertices separates triangle-free graphs from graphs that are $\varepsilon$-far from triangle-free (@thm:rmvl-tester). The number of edges can also be tested, but only with two-sided error (@prop:rmvl-sample and @exr:rmvl-edge-test).
- A search that uses the smaller values finds $r_3(n)$ for $n \le 24$, for example $r_3(9) = 5$ and $r_3(24) = 10$ (@alg:rmvl-progression-free).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f(n; v, e)$ | the largest number of triples on $n$ points such that no set of at most $v$ points contains $e$ of them | @sec:rmvl-opening |
| $G_S$ | the graph of the triples of $S$ | @sec:rmvl-opening |
| $r_3(n)$ | the size of the largest subset of $\{1, \dots, n\}$ with no three terms in progression | @sec:rmvl-ruzsa-szemeredi |
| $[n]^2$ | the grid of the points $(x, y)$ with $1 \le x, y \le n$ | @sec:rmvl-corners |
| $K_r^+(t)$ | the graph $K_r(t)$ with one more edge inside one part | @sec:rmvl-critical |
