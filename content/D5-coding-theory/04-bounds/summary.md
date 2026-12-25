---
title: Summary
---

- $A_q(n, d)$ is the largest size of a code of length $n$ over $q$ letters with all distances at least $d$. For odd $d$, $A_2(n, d) = A_2(n + 1, d + 1)$.
- Singleton: $A_q(n, d) \le q^{n - d + 1}$. The codes with equality are the MDS codes. A linear code is MDS exactly when any $k$ columns of a generator matrix are independent, and then its dual is MDS too, for $k \le n - 1$.
- Hamming: $A_q(n, d) \, V_q(n, t) \le q^n$ with $t = \lfloor (d - 1)/2 \rfloor$. The codes with equality are the perfect codes.
- Plotkin: $A_q(n, d) \le d/(d - \theta n)$ for $d > \theta n$. By shortening it also limits the rate for smaller $d$.
- Gilbert-Varshamov: $A_q(n, d) \ge q^n/V_q(n, d - 1)$, by a greedy choice. The choice of columns of $H$ and a random linear code give linear codes with nearly the same size.
- For $0 < \delta < \theta$ the best rate of long codes lies between $1 - h_q(\delta)$ and the smallest of $1 - \delta$, $1 - h_q(\delta/2)$ and $1 - \delta/\theta$. Better upper bounds are known, and for binary codes the true value is open.
- Random linear codes are asymptotically good. The Hamming codes and the simplex codes are not.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A_q(n, d)$ | the largest size of a code of length $n$ with all distances at least $d$ | @sec:cbd-opening |
| $\theta$ | the number $1 - 1/q$ | @sec:cbd-plotkin |
| $\alpha_q(\delta)$ | the best rate of long codes with relative distance at least $\delta$ | @sec:cbd-asymptotic |
| $H_r$ | a matrix with one column from each line of $\mathbb{F}_q^r$ | @sec:cbd-explicit |
