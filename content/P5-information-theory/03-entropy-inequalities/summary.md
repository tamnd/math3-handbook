---
title: Summary
---

- The function $S \mapsto H(X_S)$ is 0 at the empty set, does not decrease, and is submodular (@thm:shea-submodular).
- Han's inequality: $(n - 1) H(X_1, \ldots, X_n) \le \sum_i H(X_{\setminus i})$ (@thm:shea-han). The mean entropy per variable of $k$ variables does not increase in $k$, and with all other variables known it does not decrease (@thm:shea-han-averages).
- Shearer's inequality: if each index lies in at least $t$ of the sets $S_j$, then $t H(X) \le \sum_j H(X_{S_j})$ (@thm:shea-shearer). There is a form with weights (@cor:shea-weighted).
- A uniform random element turns this into a count: $|A|^t \le \prod_j |A_{S_j}|$ (@cor:shea-projections).
- A graph with $m$ edges has at most $\frac{\sqrt2}3 m^{3/2}$ triangles (@prop:shea-triangles) and at most $(2m)^{\rho(F)}$ homomorphisms from $F$ (@thm:shea-friedgut-kahn).
- A bipartite graph with $N$ vertices of degree $d$ has at most $(2^{d+1} - 1)^{N/(2d)}$ independent sets (@thm:shea-kahn).
- A bipartite graph with the row degrees $r_i$ has at most $\prod_i (r_i!)^{1/r_i}$ perfect matchings (@thm:shea-bregman). The proof reveals the rows in a random order.
- For independent $X, Y, Z$ in an abelian group, $H(X - Z) + H(Y) \le H(X - Y) + H(Y - Z)$ (@thm:shea-ruzsa). This is the triangle inequality of the entropic Ruzsa distance (@prop:shea-ruzsa-distance).
- For four variables there are inequalities that do not follow from submodularity (@thm:shea-zhang-yeung, @prop:shea-not-entropic).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $X_S$ | the list of the variables $X_i$ with $i \in S$ | @sec:shea-submodular |
| $X_{\setminus i}$ | the list of all variables except $X_i$ | @sec:shea-han |
| $h_k$, $g_k$ | the mean entropy per variable of $k$ variables, without and with the others as a condition | @sec:shea-han |
| $A_S$ | the projection of a set $A$ of vectors on the coordinates in $S$ | @sec:shea-shearer |
| $\hom(F, G)$ | the number of maps from the vertices of $F$ to the vertices of $G$ that send edges to edges | @sec:shea-triangles |
| $\rho(F)$ | the least total weight of a fractional edge cover of $F$ | @sec:shea-triangles |
| $i(G)$ | the number of independent sets of $G$ | @sec:shea-kahn |
| $N(v)$ | the set of the neighbours of $v$ | @sec:shea-kahn |
| $q_v$ | the chance that no neighbour of $v$ is in the random set | @sec:shea-kahn |
| $N_i(\sigma, \tau)$ | the number of free columns of row $i$ at its turn | @sec:shea-bregman |
| $d(X, Y)$ | the entropic Ruzsa distance | @sec:shea-sums |
