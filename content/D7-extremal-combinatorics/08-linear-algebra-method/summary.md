---
title: Summary
---

- For incidence vectors $v_S \cdot v_T = \lvert S \cap T \rvert$ (@eq:ldim-product). A rule on intersections becomes a rule on scalar products over $\mathbb{R}$ or over $\mathbb{F}_p$.
- Sets of odd size in $[n]$ with even intersections: at most $n$ (@thm:ldim-oddtown). Different sets of even size with even intersections: at most $2^{\lfloor n/2 \rfloor}$ (@thm:ldim-eventown).
- Different subsets of $[n]$ with exactly $\lambda \ge 1$ common elements for every two: at most $n$ (@thm:ldim-fisher).
- The edges of $K_n$ do not split into fewer than $n - 1$ bicliques (@thm:ldim-graham-pollak).
- A set in $\mathbb{R}^n$ with only two distances has at most $\binom{n+2}{2}$ points (@thm:ldim-two-distance), and for $n \ge 3$ there is one with $\binom{n+1}{2}$ points (@ex:ldim-pairs).
- A family of $k$-sets in $[n]$ whose intersections have $s$ sizes has at most $\binom ns$ members (@thm:ldim-ray-chaudhuri-wilson). The same bound holds for $s$ classes modulo a prime $p$, if $s \le k$ and the class of $k$ is not one of them (@thm:ldim-frankl-wilson). It fails modulo 6 (@exr:ldim-mod-six).
- Sets of size $p^2 - 1$ in $[p^3]$ give an explicit graph with $N$ vertices and no clique or independent set with more than $t$ vertices, where $\log N$ is about $\frac14 (\log t)^2 / \log \log t$ (@thm:ldim-ramsey, @eq:ldim-ramsey-growth).
- For each $d \ge 1325$ some finite set in $\mathbb{R}^d$ is not a union of $d + 1$ sets of smaller diameter (@thm:ldim-borsuk). The set for $d = 1325$ comes from $p = 13$ and the map $x \mapsto x \otimes x$, and it needs at least 1562 parts.
- $\chi(\mathbb{R}^n) \ge c^n$ for each $c$ with $0 < c < \frac12 (1 + \sqrt 2)$ and all large $n$ (@thm:ldim-chromatic-space).
- If $\lvert A_i \rvert = a$, $\lvert B_i \rvert = b$, $A_i \cap B_i = \emptyset$, and $A_i \cap B_j \ne \emptyset$ for $i < j$, then there are at most $\binom{a+b}{a}$ pairs (@thm:ldim-skew-bollobas). So a weakly $K_r$-saturated graph with $n \ge r$ vertices has at least $\binom n2 - \binom{n-r+2}{2}$ edges, and this number is possible (@cor:ldim-weak-saturation).
- Elimination finds the rank over $\mathbb{F}_p$ (@alg:ldim-rank). It is a lower bound for the rank over $\mathbb{Q}$ of an integer matrix.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $v_S$ | the incidence vector of a set $S \subseteq [n]$ | @sec:ldim-oddtown |
| $x \cdot y$ | the scalar product $\sum_i x_i y_i$ over any field | @sec:ldim-oddtown |
| $U^{\perp}$ | the space of all $y$ with $x \cdot y = 0$ for all $x \in U$ | @sec:ldim-oddtown |
| $J$ | the matrix with all entries 1 | @sec:ldim-oddtown |
| $N_i$ | the inclusion matrix of the $i$-sets and a family | @sec:ldim-intersections |
| $G_p$ | the graph on the $(p^2-1)$-subsets of $[p^3]$ | @sec:ldim-ramsey |
| $x_A$ | the sign vector of a half set $A$ | @sec:ldim-borsuk |
| $x \otimes x$ | the vector of all products $x_i x_j$ | @sec:ldim-borsuk |
| $\chi(\mathbb{R}^n)$ | the chromatic number of space | @sec:ldim-borsuk |
