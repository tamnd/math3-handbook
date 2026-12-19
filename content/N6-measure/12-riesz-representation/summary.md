---
title: Summary
---

- $X$ is a locally compact Hausdorff space. A Radon measure on $X$ is a Borel measure that is finite on compact sets, outer regular on all Borel sets and inner regular on open sets (@def:rmk-radon).
- $C_c(X)$ is the space of the continuous functions with compact support (@def:rmk-cc). Between a compact set $K$ and an open set $U \supseteq K$ there is a function $K \prec f \prec U$, and finite open covers of $K$ carry partitions of unity (@thm:rmk-urysohn-lch, @prop:rmk-partition-unity).
- A positive linear functional on $C_c(X)$ takes nonnegative values on nonnegative functions (@def:rmk-positive-functional). It is bounded on the functions with support in a fixed compact set (@eq:rmk-bound).
- Every positive linear functional is integration against exactly one Radon measure, with $\mu(U) = \sup \{\Lambda f : f \prec U\}$ and $\mu(K) = \inf \{\Lambda f : K \prec f\}$ (@thm:rmk-riesz, @eq:rmk-formulas). @alg:rmk-measure finds the measure of an interval from these formulas.
- If every open set is $\sigma$-compact, as in $\mathbb{R}^n$, every Borel measure that is finite on compact sets is a Radon measure and is inner regular on all Borel sets (@thm:rmk-regular). For a Radon measure, $C_c(X)$ is dense in $L^p(\mu)$ for $1 \le p < \infty$ (@thm:rmk-cc-dense), and a Borel function is continuous after a change on a set of small measure (@prop:rmk-lusin).
- The bounded linear functionals on $C_0(X)$ are the integrals against the signed Radon measures, and $\lVert \Lambda \rVert = |\nu|(X)$ (@thm:rmk-dual). Finite measures converge weakly when the integrals of all bounded continuous functions converge (@def:rmk-weak-convergence), as the Riemann sums do (@prop:rmk-riemann-sums).
- A Haar measure on a locally compact group is a Radon measure invariant under left translation. It exists and is unique up to a constant factor (@thm:rmk-haar). Examples are $m_n$, arc length on $\mathbb{T}$, $dx/x$ on $(0, \infty)$ and $|\det X|^{-n} \, dX$ on $\mathrm{GL}_n(\mathbb{R})$ (@prop:rmk-haar-examples).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $C_c(X)$ | the space of the continuous functions with compact support on $X$ | @sec:rmk-cc |
| $K \prec f$, $f \prec U$ | $f \in C_c(X)$, $0 \le f \le 1$, and $f = 1$ on $K$, or $\operatorname{supp} f \subseteq U$ | @sec:rmk-cc |
| $\Lambda$ | a positive linear functional on $C_c(X)$, or a bounded linear functional on $C_0(X)$ | @sec:rmk-functionals |
| $\lVert f \rVert_X$ | the uniform norm of $f$ on $X$ | @sec:rmk-functionals |
| $C_0(X)$ | the space of the continuous functions on $X$ that vanish at infinity | @sec:rmk-dual |
| $\mathbb{T}$ | the circle group of the complex numbers of modulus 1 | @sec:rmk-haar |
| $\mathrm{GL}_n(\mathbb{R})$ | the invertible real $n$ by $n$ matrices, the general linear group | @sec:rmk-haar |
