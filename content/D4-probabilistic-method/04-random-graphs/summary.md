---
title: Summary
---

- $G(n, p)$ takes each pair of $n$ vertices as an edge with probability $p$, independently. $G(n, m)$ is uniform on the graphs with $m$ edges. Given $m$ edges, $G(n, p)$ is $G(n, m)$, and the two models agree on monotone properties when $m$ is near $pN$.
- One uniform number on each pair couples all $G(n, p)$ at once. So $\mathbb{P}_p(Q)$ grows with $p$ for every increasing property $Q$, strictly when $Q$ is nontrivial.
- Every nontrivial increasing property has a threshold function: the union of $k$ independent copies takes $\mathbb{P}$ from $1/2$ to at least $1 - 2^{-k}$.
- A fixed graph $H$ appears at $p = n^{-1/m(H)}$, where $m(H)$ is the largest ratio of edges to vertices of a subgraph. The first moment of the densest subgraph gives the lower side and the variance gives the upper side.
- At $p = (\ln n + c)/n$ the number of isolated vertices tends to the Poisson law with mean $e^{-c}$, and $\mathbb{P}(\text{connected}) \to e^{-e^{-c}}$. Connectivity has a sharp threshold, and its last obstacle is an isolated vertex.
- At $p = c/n$ with $c < 1$, whp every component has at most one cycle and $O(\ln n)$ vertices. For every $c > 0$ the number of $k$-cycles tends to the Poisson law with mean $c^k/(2k)$.
- At $p = c/n$ with $c > 1$, whp one giant component has $(\beta + o(1)) n$ vertices with $1 - \beta = e^{-c\beta}$, and the others have $O(\ln n)$. The exploration of a component is close to a branching process with Poisson offspring.
- The countable random graph $G(\mathbb{N}, p)$ is the Rado graph with probability 1, for every $0 < p < 1$. Perfect matchings appear at $(\ln n + c)/n$ and Hamilton cycles at $(\ln n + \ln \ln n + c)/n$.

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
