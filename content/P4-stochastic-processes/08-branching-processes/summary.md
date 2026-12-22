---
title: Summary
---

- If $p_1 < 1$, a line either dies out or tends to infinity. It dies out for certain exactly when $m \le 1$ (@thm:brp-criticality).
- The iteration $s \mapsto f(s)$ from $0$ finds the extinction probability $q$. A small step does not mean a small error, but the slope of $f$ at $q$ gives a bound (@alg:brp-extinction, @eq:brp-stop).
- A critical line with $0 < \sigma^2 < \infty$ is alive at time $n$ with probability about $\frac{2}{\sigma^2 n}$. Then its size is about $n$ times an exponential variable with the mean $\frac{\sigma^2}{2}$ (@thm:brp-kolmogorov-critical, @prop:brp-yaglom).
- For $1 < m < \infty$ the ratio $Z_n/m^n$ converges to a limit $W$. If $\mathbb{E}[\xi \log^+ \xi] < \infty$, then $W > 0$ on survival, and otherwise $W = 0$ (@thm:brp-kesten-stigum). The proof uses a tree with a spine, whose members have children by the size-biased law (@lem:brp-spine).
- The total progeny $N$ is the first time at which the walk $S_j - j$ is at $-1$, and $\mathbb{P}(N = n) = \frac1n \mathbb{P}(S_n = n - 1)$ (@prop:brp-dwass). For Poisson offspring this is the Borel law (@cor:brp-borel).
- With several types, let the mean matrix be primitive and the process not singular. Then the largest eigenvalue $\rho$ takes the place of $m$ (@prop:brp-multitype).
- The start of a Reed-Frost epidemic is close to a branching process with the mean $R_0$, with an error of at most $(R_0 + R_0^2) k^2/n$ for the first $k$ cases (@thm:brp-epidemic). So a large outbreak needs $R_0 > 1$, and even then it fails with probability about $q$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\xi$, $p_k$ | the number of children of an individual, and its law | @sec:brp-criticality |
| $Z_n$ | the size of generation $n$ | @sec:brp-opening |
| $f$, $f_n$ | the generating function of $\xi$, and its $n$-th iterate | @sec:brp-criticality |
| $m$ | the mean number of children | @sec:brp-criticality |
| $q$ | the extinction probability | @sec:brp-criticality |
| $W_n$, $W$ | the ratio $Z_n/m^n$ and its limit | @sec:brp-martingale |
| $\hat p_k$ | the size-biased law | @sec:brp-martingale |
| $\mathbb{Q}$ | the law of the tree with a spine | @sec:brp-martingale |
| $S_j$ | the number of children of the first $j$ individuals | @sec:brp-progeny |
| $L_j$ | the length of the list after $j$ steps | @sec:brp-progeny |
| $N$ | the total progeny | @sec:brp-progeny |
| $M$, $\rho$, $u$ | the mean matrix, its largest eigenvalue and an eigenvector | @sec:brp-multitype |
| $T$ | the final size of an epidemic | @sec:brp-epidemics |
| $R_0$ | the basic reproduction number | @sec:brp-epidemics |
