---
title: Summary
---

- Signs replace the law: the mean of $\sup_f (P_N f - Pf)$ is at most twice the Rademacher complexity (@thm:vcu-symmetrization), and the largest error is near its mean (@prop:vcu-tail).
- Half-lines have the VC dimension $1$, rectangles $4$, half-spaces of $\mathbb{R}^n$ have $n + 1$ (@prop:vcu-half-spaces), and compact convex sets of the plane $\infty$.
- A class of dimension $d$ cuts at most $\sum_{k \le d} \binom Nk$ sets out of $N$ points (@thm:vcu-sauer), because it shatters at least as many sets as it has members (@lem:vcu-pajor).
- The mean of the largest error is at most $2 \sqrt{2 \log(2\Pi(N))/N}$ for every law (@thm:vcu-uniform). One rate for all laws exists exactly for a finite dimension (@thm:vcu-characterization).
- A class of finite dimension has covering numbers that grow only like a power of $1/\varepsilon$, with one bound for all laws (@thm:vcu-covering).
- A Lipschitz function does not increase a Rademacher average by more than its constant (@thm:vcu-contraction). For linear functions the bound $BR/\sqrt N$ has no dimension (@prop:vcu-linear-functions).
- The best member on the sample is nearly the best for the law (@prop:vcu-learning), and few points meet all large sets (@prop:vcu-net).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P_N$ | the empirical measure of the sample $X_1, \ldots, X_N$ | @sec:vcu-opening |
| $Pf$ | the integral of $f$ with respect to the law $P$ | @sec:vcu-opening |
| $\varepsilon_i$ | independent random signs, independent of the sample | @sec:vcu-symmetrization |
| $r(T)$ | the Rademacher average of the set $T \subset \mathbb{R}^N$, with the factor $\frac1N$ | @sec:vcu-symmetrization |
| $R_N(\mathcal{F})$ | the Rademacher complexity of $\mathcal{F}$, the mean of $r(\mathcal{F}(X))$ | @sec:vcu-symmetrization |
| $\Pi(N)$ | the growth function, the largest number of patterns of the class on $N$ points | @sec:vcu-dimension |
| $c(N)$ | the number of subsets that half-planes cut out of $N$ points in general position | @sec:vcu-sauer |
| $d_P(A, A')$ | the distance of two sets in $L^2(P)$, the root of the probability of their symmetric difference | @sec:vcu-covering |
