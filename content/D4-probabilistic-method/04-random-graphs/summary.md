---
title: Summary
---

- $G(n, p)$ takes each pair as an edge with probability $p$, independently, and $G(n, m)$ is uniform on the graphs with $m$ edges. They agree on monotone properties when $m$ is near $pN$.
- One uniform number on each pair couples all $G(n, p)$, so $\mathbb{P}_p(Q)$ grows with $p$ for increasing $Q$. Every nontrivial increasing property has a threshold function.
- A fixed graph $H$ appears at $p = n^{-1/m(H)}$, by the first moment and the variance.
- At $p = (\ln n + c)/n$ the number of isolated vertices tends to the Poisson law with mean $e^{-c}$, and $\mathbb{P}(\text{connected}) \to e^{-e^{-c}}$.
- At $p = c/n$ with $c < 1$, whp every component has at most one cycle and $O(\ln n)$ vertices. The number of $k$-cycles tends to the Poisson law with mean $c^k/(2k)$.
- At $p = c/n$ with $c > 1$, whp one giant component has $(\beta + o(1)) n$ vertices with $1 - \beta = e^{-c\beta}$, and the others have $O(\ln n)$.
- $G(\mathbb{N}, p)$ is the Rado graph with probability 1. Perfect matchings appear at $(\ln n + c)/n$ and Hamilton cycles at $(\ln n + \ln \ln n + c)/n$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $G(n, p)$ | the binomial random graph on $[n]$ with edge probability $p$ | @sec:gnp-opening |
| $G(n, m)$ | the uniform random graph on $[n]$ with $m$ edges | @sec:gnp-opening |
| $\mathbb{P}_p(Q)$ | the probability that $G(n, p)$ has the property $Q$ | @sec:gnp-monotone |
| $e_H$, $v_H$ | the numbers of edges and vertices of a graph $H$ | @sec:gnp-subgraphs |
| $d(H)$ | the density $e_H / v_H$ of a graph $H$ | @sec:gnp-subgraphs |
| $m(H)$ | the maximum density of a subgraph of $H$ | @sec:gnp-subgraphs |
| $X_H$ | the number of copies of $H$ in $G(n, p)$ | @sec:gnp-subgraphs |
| $\beta(c)$ | the root in $(0, 1)$ of $1 - \beta = e^{-c\beta}$, for $c > 1$ | @sec:gnp-giant |
| $G(\mathbb{N}, p)$ | the random graph on the vertices $0, 1, 2, \dots$ | @sec:gnp-beyond |
