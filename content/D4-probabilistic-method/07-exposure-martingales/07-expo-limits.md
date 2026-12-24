---
title: Where martingales stop
---

The bounded differences inequality bounds the spread of a function around its mean. It does not say where the mean is. For $\chi(G(n, 1/2))$ it gives a window of the size $\sqrt{n}$, while the value is near $n/(2 \log_2 n)$. To find the value, Bollobás [@bollobas1988] used the exposure martingale of $Y$, the largest number of edge disjoint cliques of a size $k$ near $2 \log_2 n$. $Y$ is edge Lipschitz, so once $\mathbb{E} Y$ is large, the probability of no clique of size $k$ is at most $e^{-n^{2 - o(1)}}$. The lower bound for $\mathbb{E} Y$ needs a bound for a lower tail, the subject of Chapter 9 on Janson's inequality.

A second limit is the worst case Lipschitz constant. The number of triangles can change by as much as $n - 2$ when one edge changes, but in a sparse graph a typical edge lies in few triangles. Kim and Vu [@kimvu2000] proved concentration for polynomials of independent variables in terms of the mean effects of the variables, and their bound applies to subgraph counts in sparse random graphs.

The chapter did not cover the entropy method, the Efron-Stein and Poincaré inequalities, logarithmic Sobolev inequalities, or Gaussian concentration. P8, High-Dimensional Probability, treats these, with Talagrand's inequality in a general product space [@talagrand1995].

::: check chk:expo-limits
1. For $n = 10^6$, compare the half width $\sqrt{n}$ of the window for $\chi(G(n, 1/2))$ with $n/(2 \log_2 n)$.
2. In $G(n, p)$ with $p = n^{-1/2}$, how many triangles contain a given edge on average, and what is the worst case?
:::
