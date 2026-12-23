---
title: Summary
---

- A Sperner family in $\mathcal{P}([n])$ satisfies $\sum_F 1/\binom{n}{\lvert F \rvert} \le 1$ (@thm:sset-lym). So it has at most $\binom{n}{\lfloor n/2 \rfloor}$ members, and equality holds only for a level of the largest size (@thm:sset-sperner).
- $\mathcal{P}([n])$ splits into $\binom{n}{\lfloor n/2 \rfloor}$ symmetric chains (@thm:sset-symmetric-chains). The same induction shows that at most this number of sums of $n$ vectors of length at least 1 lie in an open ball of diameter 1 (@thm:sset-littlewood-offord).
- For $n \ge 2k$ an intersecting family of $k$-sets has at most $\binom{n-1}{k-1}$ members, and for $n > 2k$ only the stars reach this number (@thm:sset-ekr). The proof looks at arcs on a circle.
- Without a common element the bound for $n > 2k$ is $\binom{n-1}{k-1} - \binom{n-k-1}{k-1} + 1$ (@thm:sset-hilton-milner). The proof uses shifts (@def:sset-shift) and induction on $k$.
- For families with at least $t$ common elements in every two members, the answer is the best of the families $\mathcal{F}_r$ (@thm:sset-ahlswede-khachatrian, without proof).
- Every $m \ge 1$ has exactly one cascade $\binom{a_k}{k} + \dots + \binom{a_s}{s}$ (@prop:sset-cascade). The shadow of the first $m$ sets of size $k$ in colex order has $\partial_k(m)$ sets (@prop:sset-first-sets), and no family of $m$ sets has a smaller shadow (@thm:sset-kruskal-katona).
- If $m = \binom{x}{k}$ with real $x \ge k$, the shadow has at least $\binom{x}{k-1}$ sets (@cor:sset-lovasz-form). This gives a second proof of the bound for intersecting families.
- A family of subsets of $[n]$ shatters at least as many sets as it has members. More than $\sum_{i<d} \binom{n}{i}$ members force a shattered set with $d$ elements (@thm:sset-sauer-shelah).
- A nonempty set $\mathcal{A}$ of vertices of the cube has at most $\frac{1}{2} \lvert \mathcal{A} \rvert \log_2 \lvert \mathcal{A} \rvert$ edges inside (@thm:sset-edge-isoperimetry). Subcubes reach the bound.
- A few operations on bits give the next set in colex order (@alg:sset-colex).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $[n]$ | the set $\{1, 2, \dots, n\}$ | @sec:sset-opening |
| $\binom{[n]}{k}$ | the family of all $k$-sets in $[n]$ | @sec:sset-opening |
| $S_{ij}(\mathcal{F})$ | the shift of $\mathcal{F}$ that replaces $j$ by $i$ | @sec:sset-intersecting |
| $\partial \mathcal{F}$ | the shadow of a family of $k$-sets | @sec:sset-shadows |
| $\partial_k(m)$ | the size of the shadow of the first $m$ sets of size $k$ | @sec:sset-shadows |
| $D_x(\mathcal{F})$ | the down-shift of $\mathcal{F}$ at $x$ | @sec:sset-traces |
| $e(\mathcal{A})$ | the number of edges of the cube with both ends in $\mathcal{A}$ | @sec:sset-traces |
| $N(\mathcal{A})$ | the set $\mathcal{A}$ with all neighbors of its members | @sec:sset-traces |
