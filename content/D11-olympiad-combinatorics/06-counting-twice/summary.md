---
title: Summary
---

- To count a set twice, write it as the 1s of a table and add the rows and the columns. The rows of the incidence matrix of a set system give the sizes of the sets, and the columns give the number of sets through each point (@eq:dbc-rows-columns). Pairs of 1s in a row count the pairs of points inside the sets (@eq:dbc-pairs).
- A regular set system with $m$ sets of $k$ points on $n$ points, $r$ sets through each point and $\lambda$ sets through each pair has $nr = mk$, $\lambda \binom{n}{2} = m \binom{k}{2}$ and $\lambda (n - 1) = r (k - 1)$ (@prop:dbc-design). When these give fractions, the system does not exist, as for committees of four among ten people (@ex:dbc-committees).
- With a fixed total, a sum of $\binom{x_i}{2}$ is least when the $x_i$ are equal (@lem:dbc-convex). This turns a count of pairs into a bound. Among $b = 2m + 1$ judges each contestant gives at least $m^2$ agreeing pairs, and so $k/a \ge (b - 1)/(2b)$ (@prop:dbc-judges).
- A table may hold weights. The pairs of a permutation and a fixed point number $n \cdot (n - 1)! = n!$, so $\sum_k k \, p_n(k) = n!$ (@prop:dbc-fixed-points), and a random permutation has one fixed point on average. Linearity of expectation is the same exchange of sums.
- In a graph, the cherries counted by middles and by ends give $\sum_v \binom{\deg(v)}{2} = \sum_{\{u, w\}} \lvert N(u) \cap N(w) \rvert$ (@eq:dbc-cherries). With no triangle, $\deg(u) + \deg(v) \le n$ on each edge and $e \le n^2/4$ (@ex:dbc-mantel). With no 4-cycle, each pair has at most one common neighbour, and $e \le \frac{n}{4} (1 + \sqrt{4n - 3})$ (@prop:dbc-no-c4).
- A set of size $k$ lies on $k! \, (n - k)!$ of the $n!$ maximal chains, and a chain holds at most one set of an antichain. So $\sum_{A} 1/\binom{n}{\lvert A \rvert} \le 1$ for an antichain (@thm:dbc-lym), which gives Sperner's bound $\binom{n}{\lfloor n/2 \rfloor}$.
- A $k$-set is an arc of $k! \, (n - k)!$ of the $(n - 1)!$ cyclic orders, and for $n \ge 2k$ an intersecting family holds at most $k$ arcs of one cyclic order (@lem:dbc-katona). So an intersecting family of $k$-sets has at most $\binom{n - 1}{k - 1}$ sets (@thm:dbc-ekr).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $p_n(k)$ | the number of permutations of $1, \dots, n$ with exactly $k$ fixed points | @sec:dbc-weights |
