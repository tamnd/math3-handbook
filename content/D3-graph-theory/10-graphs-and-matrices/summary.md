---
title: Summary
---

- The spectrum of a graph gives $n$, $m$ and the number of triangles, but not the graph: $K_{1,4}$ and $C_4 + K_1$ are cospectral.
- Cauchy-Binet: $\det(MN) = \sum_S \det M_S \det N^S$. With $L_v = B_v^{\mathsf T}B_v$ it proves the matrix-tree theorem: $\tau(G)$ is every cofactor of $L$, and $\tau(G) = \mu_2 \cdots \mu_n/n$. This gives $\tau(K_n) = n^{n-2}$ and $\tau(Q_3) = 384$.
- For a directed graph, $\tau_r(D) = \det L^{+}_r$. BEST: $\operatorname{ec}(D) = \tau_r(D)\prod_v(\deg^{+}(v) - 1)!$ for a connected balanced $D$. There are $(k!)^{k^{n-1}}/k^n$ de Bruijn sequences.
- Tutte: $\det T(G) \ne 0$ if and only if $G$ has a perfect matching. With Schwartz-Zippel, random values modulo a prime $q$ test for a perfect matching with error at most $n/q$. The rank of $T(G)$ is $2\nu(G)$. Kasteleyn counted the domino tilings of a rectangle.
- $\bar d \le \lambda_1 \le \Delta$. For connected $G$ the Perron vector is positive and $\lambda_1$ is simple. Bipartite graphs have symmetric spectra. There are more distinct eigenvalues than the diameter. Induced subgraphs interlace.
- Wilf: $\chi \le 1 + \lambda_1$. Hoffman: $\chi \ge 1 - \lambda_1/\lambda_n$. Ratio bound: $\alpha \le n(-\lambda_n)/(k - \lambda_n)$ for $k$-regular $G$. For the Petersen graph, $\alpha = 4$ and $\chi = 3$.
- The algebraic connectivity $\mu_2$ is positive exactly for connected graphs, and $\mu_2 \le \kappa$ for graphs that are not complete. A Fiedler vector gives a spectral cut, and Cheeger's inequality ties $\mu_2$ to bottlenecks.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lambda_i$ | the $i$-th largest eigenvalue of the adjacency matrix of a graph | @sec:gmx-matrices |
| $\mu_i$ | the $i$-th smallest eigenvalue of the Laplacian matrix of a graph | @sec:gmx-matrices |
| $\tau(G)$ | the number of spanning trees of a graph | @sec:gmx-matrix-tree |
| $\tau_r(D)$ | the number of arborescences of $D$ that converge to $r$ | @sec:gmx-best |
| $\operatorname{ec}(D)$ | the number of Euler circuits of a directed graph | @sec:gmx-best |
| $T(G)$ | the Tutte matrix of a graph $G$, with the variable $x_{ij}$ at $(i, j)$ and $-x_{ij}$ at $(j, i)$ for each edge $ij$ | @sec:gmx-tutte-matrix |
