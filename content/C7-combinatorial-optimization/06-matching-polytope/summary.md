---
title: Summary
---

- With only $x \ge 0$ and the equations of the vertices a linear program can choose halves. An odd cut separates such a point from all perfect matchings (@def:mpol-perfect).
- The doubly stochastic matrices are the mixtures of the permutation matrices (@thm:mpol-birkhoff). For a bipartite graph the inequalities of the vertices describe all matchings (@thm:mpol-bipartite).
- With the odd cuts the equations describe the perfect matchings of each graph (@thm:mpol-edmonds). One proof uses the algorithm of Chapter 5, the other one glues two mixtures at a tight cut.
<<<<<<< HEAD
- With the blossom inequalities, the inequalities of the vertices describe all matchings (@thm:mpol-matching-polytope). For integer weights the dual program has an integer optimal solution (@thm:mpol-cunningham-marsh).
=======
- With the blossom inequalities they describe all matchings (@thm:mpol-matching-polytope). For integer weights the dual program has an integer optimal solution (@thm:mpol-cunningham-marsh).
>>>>>>> origin/main
- For $K_n$ with even $n \ge 6$ each $x_e \ge 0$ and each odd cut with at least three vertices on both sides is a facet (@thm:mpol-facets).
- The points above mixtures of $T$-joins are given by the $T$-cuts (@thm:mpol-t-join).
- A Gomory-Hu tree has a smallest odd cut among its $n - 1$ cuts (@thm:mpol-padberg-rao, @alg:mpol-odd-cut).
- The smallest size of an extended formulation is the nonnegative rank of the slack matrix (@thm:mpol-yannakakis).
- A linear program with a few added cuts finds a cheapest perfect matching. Random weights isolate one matching (@sec:mpol-computing).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{PM}(G)$ | the perfect matching polytope of $G$ | @sec:mpol-opening |
| $D_n$ | the set of the doubly stochastic $n \times n$ matrices | @sec:mpol-bipartite |
| $\operatorname{M}(G)$ | the matching polytope of $G$ | @sec:mpol-bipartite |
| $Q(G)$ | the solutions of the system of Edmonds | @sec:mpol-edmonds |
| $E[U]$ | the set of the edges with both ends in $U$ | @sec:mpol-matching |
| $\widehat{G}$ | two copies of $G$ with an edge between each two twins | @sec:mpol-matching |
| $R(G, T)$ | the points $x \ge 0$ with at least 1 on each $T$-cut | @sec:mpol-t-join |
| $\operatorname{xc}(P)$ | the extension complexity of $P$ | @sec:mpol-extension |
| $S$ | the slack matrix | @sec:mpol-extension |
| $\operatorname{rk}_+(S)$ | the nonnegative rank of $S$ | @sec:mpol-extension |
