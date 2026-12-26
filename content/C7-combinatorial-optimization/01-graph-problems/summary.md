---
title: Summary
---

- An instance of a combinatorial optimization problem has a finite ground set, a family of feasible sets that a rule gives, and costs (@def:gopt-problem). The family can be empty, and the costs can be negative.
- In a strongly polynomial algorithm the number of the steps does not depend on the size of the costs, and all numbers stay short (@def:gopt-strongly-polynomial). Elimination is one, because each entry is a quotient of two subdeterminants (@thm:gopt-gauss).
- A question has a good characterization if "yes" and "no" both have short certificates (@def:gopt-good-characterization). A rational system $Ax \le b$ has either a short solution or a short vector of Farkas (@prop:gopt-lp-certificate).
- A routine for the optimal value gives an optimal solution with $\lvert E \rvert + 1$ calls: raise one cost after the other by 1, and keep a raise if the value stays (@thm:gopt-self-reduction).
- A ratio compares the answer with the optimal value on every instance (@def:gopt-ratio). The ends of a maximal matching are a vertex cover with ratio 2 (@thm:gopt-vertex-cover-two).
- A relaxation allows more and costs no more, so its value bounds the optimal value (@def:gopt-relaxation).
- Matchings of largest weight and perfect matchings of smallest cost translate into each other (@prop:gopt-matching-transform). Shortest closed walks are shortest tours of the metric closure (@prop:gopt-metric-closure).
- The knapsack problem has a fully polynomial time approximation scheme with $O(n^3/\varepsilon)$ arithmetic steps, by rounded values and a table over the values (@def:gopt-fptas, @thm:gopt-knapsack-fptas).
- Complete search (@alg:gopt-brute-force) is a judge for fast algorithms on small instances.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{opt}$ | the optimal value of an instance | @sec:gopt-instance |
| $c(F)$ | the sum of the costs $c(e)$ of the elements $e$ of $F$ | @sec:gopt-instance |
| $\delta(U)$ | the set of the edges with exactly one end in $U$ | @sec:gopt-instance |
| $\nu(G)$ | the largest size of a matching of $G$ | @sec:gopt-characterization |
| $\beta(G)$ | the smallest size of a vertex cover of $G$ | @sec:gopt-characterization |
| $d(u, v)$ | the smallest cost of a path from $u$ to $v$ | @sec:gopt-transform |
| $L(i, p)$ | the least weight of a set of the first $i$ things with the value $p$ | @sec:gopt-knapsack |
