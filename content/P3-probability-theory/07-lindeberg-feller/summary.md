---
title: Summary
---

- The number of cycles of a random permutation of $n$ is a sum of independent indicators with $\mathbb{P}(I_k = 1) = 1/k$ (@prop:lind-cycles). Sums of independent terms with different laws are rows of a triangular array (@def:lind-array).
- Lindeberg's sum $L_n(\varepsilon) = \sum_k \mathbb{E}[X_{n,k}^2 \mathbf{1}\{\lvert X_{n,k} \rvert > \varepsilon\}]$ is the part of the variance above $\varepsilon$ (@def:lind-lindeberg). Lyapunov's condition implies Lindeberg's condition, which implies Feller's condition $\max_k \sigma_{n,k}^2 \to 0$ (@prop:lind-lyapunov-implies). @alg:lind-lindeberg computes $L_n(\varepsilon)$ exactly for discrete laws.
- The Lindeberg-Feller theorem (@thm:lind-lindeberg-feller): Lindeberg's condition gives $S_n \Rightarrow Z$, and under Feller's condition it is also necessary. The proof compares products in the unit disc (@lem:chf-power-gap).
- Lindeberg's replacement (@thm:lind-replacement) changes the terms into normal ones one at a time, and bounds $\lvert \mathbb{E} f(S) - \mathbb{E} f(Z) \rvert$ for $f$ with three bounded derivatives. It gives a second proof (@cor:lind-replacement-clt).
- The cycles satisfy Lindeberg's condition, so $(K_n - \log n)/\sqrt{\log n} \Rightarrow Z$, but the error falls only like $1/\sqrt{\log n}$ (@ex:lind-cycles-clt). One heavy term gives a mixture limit, and rare large values give the limit $0$.
- A Gaussian vector $N(\mu, \Sigma)$ has the characteristic function $e^{i \langle t, \mu \rangle - \langle t, \Sigma t \rangle / 2}$ for a positive semidefinite $\Sigma$ (@def:lind-gaussian-vector). Linear maps keep it Gaussian, a vector is Gaussian when all its projections are normal (@prop:lind-gaussian-linear), and uncorrelated Gaussian coordinates are independent (@prop:lind-uncorrelated-independent).
- The central limit theorem in $\mathbb{R}^d$ (@thm:lind-multivariate) follows from the Cramér-Wold device. It gives the limit $\chi^2(k - 1)$ of Pearson's statistic (@prop:lind-pearson), through the projection $I - q q^{\mathsf T}$.
- The smoothing inequality (@prop:lind-smoothing) bounds $\sup \lvert F - G \rvert$ by an integral of $\lvert \varphi - \gamma \rvert / \lvert t \rvert$ over $[-T, T]$ plus $24m/(\pi T)$. With $T = 4\sqrt{n}/(3\rho)$ it gives the Berry-Esseen theorem with the constant $3$ (@thm:lind-berry-esseen). @alg:lind-berry-esseen computes the exact error for the binomial law.
- Symmetric Pareto sums with the index $\alpha < 2$ need the scale $n^{1/\alpha}$, and they tend to the law with the characteristic function $e^{-c_\alpha \lvert t \rvert^\alpha}$ (@thm:lind-stable). Such stable laws (@def:lind-stable) have no variance (@prop:lind-stable-moments). Infinitely divisible laws are the limits of sums of small independent terms, and the Lévy-Khinchin formula @eq:lind-levy-khinchin describes them.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $X_{n,k}$ | the term $k$ of the row $n$ of a triangular array | @sec:lind-arrays |
| $\sigma_{n,k}^2$ | the variance of $X_{n,k}$ | @sec:lind-arrays |
| $s_n$ | the spread $\sqrt{\operatorname{Var} S_n}$ of a sum before the standardization | @sec:lind-arrays |
| $L_n(\varepsilon)$ | Lindeberg's sum | @sec:lind-condition |
| $K_n$ | the number of cycles of a random permutation of $n$ | @sec:lind-arrays |
| $H_n$ | the harmonic number $\sum_{k \le n} 1/k$ | @sec:lind-arrays |
| $\rho_n$ | Lyapunov's ratio $\sum_k \mathbb{E} \lvert X_{n,k} \rvert^3$ for a standardized array | @sec:lind-berry-esseen |
| $N(\mu, \Sigma)$ | the Gaussian vector with the mean $\mu$ and the covariance $\Sigma$ | @sec:lind-multivariate |
| $d_n$ | the distance $\sup_x \lvert F_n(x) - \Phi(x) \rvert$ | @sec:lind-examples |
| $h_T$, $\omega_T$ | the smoothing density and its characteristic function | @sec:lind-berry-esseen |
| $c_\alpha$ | the constant $\alpha \int_0^\infty (1 - \cos u) u^{-\alpha - 1} \, du$ | @sec:lind-stable |
