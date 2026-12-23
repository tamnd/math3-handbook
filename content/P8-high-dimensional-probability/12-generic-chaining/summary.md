---
title: Summary
---

- An admissible sequence has $1$ point at the level $0$ and at most $2^{2^n}$ points at the level $n$. The number $\gamma_2(T, d)$ is the least possible supremum over $t$ of $\sum_n 2^{n/2} d(t, T_n)$ (@def:gnc-gamma).
- A centred process with sub-Gaussian increments has $\mathbb{E} \sup_t X_t \le 3.5 K \gamma_2(T, d)$ (@thm:gnc-upper). A deviation costs only the diameter (@cor:gnc-tail).
- $\gamma_2(T, d)$ is at most $9$ times the entropy integral (@prop:gnc-dudley). For the points $e_k/\sqrt{1 + \log k}$ it is bounded and the integral is not (@ex:gnc-first-points).
- If $N$ small balls have centres at distances of at least $a$, then the supremum over their union is at least $ca\sqrt{\log N}$ plus the least supremum over one ball (@prop:gnc-growth).
- A functional with the growth condition gives an admissible sequence of partitions, whose sum is at most $C(F(T) + \Delta(T))$ with $C$ depending on the constants of the condition (@thm:gnc-partition).
- For a centred Gaussian process $\mathbb{E} \sup_t X_t$ and $\gamma_2(T, d)$ are equal up to universal constants (@thm:gnc-majorizing).
- A centred process whose increments have a $\psi_2$ norm of at most $K$ times the $L^2$ norm of the increments of a Gaussian process has a supremum of at most $CK$ times the Gaussian one, in the mean (@thm:gnc-comparison). This gives Chevet's inequality for sub-Gaussian matrices (@cor:gnc-chevet).
- For independent isotropic rows with the constant $K$ the mean of $\sup_{x \in T} \big\lvert \lvert Ax \rvert - \sqrt m \lvert x \rvert \big\rvert$ is at most $CK^2 \, \mathbb{E} \sup_{x \in T} \lvert \langle g, x \rangle \rvert$ (@thm:gnc-deviation). The bound for the sample covariance with the effective rank follows (@thm:gnc-effective-rank).
- One probability measure can replace the sequence of sets (@prop:gnc-measure). An ellipsoid has a $\gamma_2$ of the order of the root of the sum of its squared half-axes (@prop:gnc-ellipsoid).
- For random signs a sum of an $\ell^1$ bound and a Gaussian bound is always enough (@thm:gnc-bernoulli), and for random subsets a union bound is (@thm:gnc-selector). These two theorems are stated without proof.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T_n$ | the set of the level $n$ in an admissible sequence | @sec:gnc-gamma |
| $d(t, T_n)$ | the distance of $t$ from the nearest point of $T_n$ | @sec:gnc-gamma |
| $\gamma_2(T, d)$ | the $\gamma_2$ functional of the set $T$ with the distance $d$ | @sec:gnc-gamma |
| $\Delta(A)$ | the diameter of the set $A$ | @sec:gnc-gamma |
| $A_n(t)$ | the part of the partition $\mathcal{A}_n$ that holds $t$ | @sec:gnc-gamma |
| $F(H)$ | the mean supremum over $H$, or a functional with the growth condition | @sec:gnc-growth |
| $c_0$, $r$ | the constants of the growth condition | @sec:gnc-growth |
| $w(T)$ | the Gaussian width of $T$ | @sec:gnc-majorizing |
| $r(T)$ | the largest length $\lvert x \rvert$ in $T$ | @sec:gnc-comparison |
| $R_x$ | the deviation $\lvert Ax \rvert - \sqrt m \lvert x \rvert$ | @sec:gnc-deviation |
| $r(\Sigma)$ | the effective rank, $\operatorname{tr} \Sigma / \lVert \Sigma \rVert$ | @sec:gnc-deviation |
| $b(T)$ | the mean supremum of the Bernoulli process on $T$ | @sec:gnc-measures |
| $X_p$ | the random subset of $X$ with the probability $p$ for each point | @sec:gnc-measures |
