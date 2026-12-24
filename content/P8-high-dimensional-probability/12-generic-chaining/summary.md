---
title: Summary
---

- $\gamma_2(T, d)$ is the least supremum over $t$ of $\sum_n 2^{n/2} d(t, T_n)$ for increasing sets with $\lvert T_0 \rvert = 1$ and $\lvert T_n \rvert \le 2^{2^n}$ (@def:gnc-gamma).
- A centred process with sub-Gaussian increments has $\mathbb{E} \sup_t X_t \le 3.5 K \gamma_2(T, d)$ (@thm:gnc-upper). With an exception of probability at most $2e^{-u^2}$, all differences are at most $9K(\gamma_2(T, d) + u \Delta(T))$ (@cor:gnc-tail).
- $\gamma_2(T, d)$ is at most $9$ times the entropy integral (@prop:gnc-dudley). For the points $e_k/\sqrt{1 + \log k}$ it is bounded and the integral is not (@ex:gnc-first-points).
- $N$ sets in balls of radius $a/r$ with centres at distances of at least $a$ add $ca\sqrt{\log N}$ to the least supremum over one of the sets (@prop:gnc-growth). From this condition a greedy cut gives an admissible sequence of partitions (@thm:gnc-partition).
- For a centred Gaussian process $\mathbb{E} \sup_t X_t$ and $\gamma_2(T, d)$ are equal up to universal constants (@thm:gnc-majorizing).
- Let the increments of a centred process have $\psi_2$ norms of at most $K$ times the $L^2$ norms of the increments of a Gaussian process. Then its mean supremum is at most $CK$ times the Gaussian one (@thm:gnc-comparison).
- For independent isotropic rows with $\lVert \langle A_i, x \rangle \rVert_{\psi_2} \le K \lvert x \rvert$, the mean of $\sup_{x \in T} \big\lvert \lvert Ax \rvert - \sqrt m \lvert x \rvert \big\rvert$ is at most $CK^2 \, \mathbb{E} \sup_{x \in T} \lvert \langle g, x \rangle \rvert$ (@thm:gnc-deviation). The bound for the sample covariance with the effective rank follows (@thm:gnc-effective-rank).
- An ellipsoid has a $\gamma_2$ of the order of the root of the sum of its squared half-axes (@prop:gnc-ellipsoid).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T_n$ | the set of the level $n$ in an admissible sequence | @sec:gnc-gamma |
| $\gamma_2(T, d)$ | the $\gamma_2$ functional | @sec:gnc-gamma |
| $\Delta(A)$ | the diameter of the set $A$ | @sec:gnc-gamma |
| $A_n(t)$ | the part of the partition $\mathcal{A}_n$ that holds $t$ | @sec:gnc-gamma |
| $F(H)$ | the mean supremum over $H$, or a functional with the growth condition | @sec:gnc-growth |
| $w(T)$, $r(T)$ | the Gaussian width and the largest length in $T$ | @sec:gnc-comparison |
| $R_x$ | the deviation $\lvert Ax \rvert - \sqrt m \lvert x \rvert$ | @sec:gnc-deviation |
| $r(\Sigma)$ | the effective rank, $\operatorname{tr} \Sigma / \lVert \Sigma \rVert$ | @sec:gnc-deviation |
| $b(T)$ | the mean supremum of the Bernoulli process on $T$ | @sec:gnc-measures |
