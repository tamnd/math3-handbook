---
title: Summary
---

- The value $L$ of a linear program bounds the optimum, and so does each feasible solution of its dual. A proof of the ratio $\rho$ compares the cost with one of these numbers (@eq:lpro-pattern).
- The corners of the vertex cover program have the entries 0, $\frac12$ and 1. Rounding up gives the ratio 2 (@thm:lpro-half-integral).
- Some cheapest cover contains all vertices with the value 1 and none with the value 0. So only the part with halves is left (@thm:lpro-nemhauser-trotter).
- Greedy set cover pays at most $H_k L$. Its prices divided by $H_k$ are a feasible dual solution (@thm:lpro-greedy-set-cover).
- A fair coin is good for long clauses, and the program as a coin is good for short ones. The better of both reaches $\frac34 L$ (@thm:lpro-max-sat).
- Conditional expected values replace the coin by a computation that is never worse than the mean (@prop:lpro-derandomize).
- The primal-dual method raises dual variables, buys what is paid, and removes what is not needed. For vertex covers it needs linear time (@thm:lpro-vertex-cover), and for shortest paths it is Dijkstra's algorithm (@prop:lpro-dijkstra).
- Growing moats give a Steiner forest with the ratio $2 - \frac2k$ (@thm:lpro-steiner-forest). The proof counts degrees in a forest (@lem:lpro-degrees).
- In a metric, clients pay for places, and places with a common payer do not open together. The ratio is 3 (@thm:lpro-facility-location).
- A corner of a program with few rows has few fractions. This gives the ratio 2 for jobs on machines (@thm:lpro-scheduling).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L$ | the value of the linear program that belongs to a problem | @sec:lpro-opening |
| $\operatorname{opt}$ | the optimal value of an instance, here the cost of a best solution | @sec:lpro-opening |
| $f$, $k$ | the largest number of sets with a common element, the largest size of a set | @sec:lpro-set-cover |
| $H_k$ | the harmonic number $1 + \frac12 + \dots + \frac1k$ | @sec:lpro-set-cover |
| $\mathbb{E}(p)$ | the expected weight of the true clauses for the probabilities $p$ | @sec:lpro-random |
| $\delta(U)$ | the set of the edges with exactly one end in $U$ | @sec:lpro-primal-dual |
| $y_U$ | the dual variable of the cut $\delta(U)$, the width of a moat | @sec:lpro-primal-dual |
| $k$ | in Section 10.6: the number of different ends | @sec:lpro-steiner |
| $\alpha_j$, $\beta_{ij}$ | what the client $j$ pays, and its share for the place $i$ | @sec:lpro-facility |
| $T^*$ | the smallest integer for which the program for jobs has a solution | @sec:lpro-corner |
