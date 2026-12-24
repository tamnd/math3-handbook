---
title: Summary
---

- If $X \ge 0$ and $\operatorname{Var} X = o((\mathbb{E} X)^2)$, then $\mathbb{P}(X = 0) \le \operatorname{Var} X / (\mathbb{E} X)^2 \to 0$, and $X / \mathbb{E} X \to 1$ in probability. For a count of events, $\operatorname{Var} X \le \mu + \Delta$.
- The Paley-Zygmund inequality $\mathbb{P}(X > \theta \, \mathbb{E} X) \ge (1 - \theta)^2 (\mathbb{E} X)^2 / \mathbb{E}[X^2]$ works when the variance is of the order of the square of the mean. It gives $\mathbb{P}(F \ge 1) \ge 1/2$ for the fixed points of a random permutation.
- For each $g(N) \to \infty$, for almost all $n \le N$ the number $\omega(n)$ of distinct prime factors lies within $g(N) \sqrt{\ln \ln N}$ of $\ln \ln N$ (Hardy and Ramanujan, with Turán's proof). Erdős and Kac proved a normal law.
- A set of $k$ integers in $[n]$ with distinct subset sums has $n \ge (2^{k + 1} - 3)/(3 \sqrt{3k})$, by Chebyshev's inequality for a random subset sum.
- The threshold for a copy of $K_4$ in $G(n, p)$ is $n^{-2/3}$.
- The clique number of $G(n, 1/2)$ takes one of two consecutive values whp, either $k_0 - 1$ and $k_0$, or $k_0$ and $k_0 + 1$. Here $k_0 = 2 \log_2 n - 2 \log_2 \log_2 n + O(1)$, and for most $n$ the clique number is $k_0$ whp.
- For $K_4$ with a pendant edge and $p = n^{-a}$, $2/3 < a < 5/7$, the mean number of copies tends to infinity, but there is no copy whp.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $i \sim j$ | the indices $i$ and $j$ may give dependent events | @sec:smm-opening |
| $\mu$ | the sum of the probabilities of the events $A_i$, the mean of their count | @sec:smm-opening |
| $\Delta$ | the sum of $\mathbb{P}(A_i \cap A_j)$ over the ordered pairs with $i \sim j$ | @sec:smm-opening |
| $\Omega(n)$ | the number of prime factors of $n$, counted with multiplicity | @sec:smm-hardy-ramanujan |
| $X_H$ | the number of copies of a graph $H$ in $G(n, p)$ | @sec:smm-k4 |
| $a_H$ | the number of automorphisms of a graph $H$ | @sec:smm-k4 |
| $X_k$ | the number of cliques of size $k$ in $G(n, 1/2)$ | @sec:smm-clique |
| $f(k)$ | the mean number of cliques of size $k$ in $G(n, 1/2)$ | @sec:smm-clique |
| $k_0$ | the largest $k$ with $f(k)$ at least 1 | @sec:smm-clique |
| $\omega(G)$ | the clique number of a graph $G$ | @sec:smm-clique |
