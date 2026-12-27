---
title: Summary
---

- $Q_n$ is contiguous to $P_n$ if $P_n(A_n) \to 0$ implies $Q_n(A_n) \to 0$ (@def:cgla-contiguous). For samples from near laws the number $n H^2$ decides if they separate (@prop:cgla-products).
- Le Cam's first lemma: contiguity holds if and only if each limit law of $dQ_n/dP_n$ under $P_n$ has the mean $1$ (@thm:cgla-first-lemma). For a limit $N(\mu, \sigma^2)$ of the logarithm this means $\mu = -\frac12 \sigma^2$ (@cor:cgla-log-normal).
- Le Cam's third lemma gives the limit law under $Q_n$ from the joint limit law under $P_n$ (@thm:cgla-third-lemma). In the normal case the mean moves by the covariance with the logarithm of the ratio (@cor:cgla-shift).
- One derivative of $\sqrt{p_\theta}$ in $L^2$ gives local asymptotic normality (@thm:cgla-lan).
- The slope of a test gives its power near the hypothesis (@thm:cgla-slope) and its sample size (@lem:cgla-sample-sizes). This gives the efficiencies of the sign test and Wilcoxon's tests (@thm:cgla-wilcoxon).
- Chi-squared statistics have a noncentral limit law (@prop:cgla-noncentral).
- Limit laws of a statistic under all local alternatives are the laws of one randomized rule for one observation from $N(h, I^{-1})$ (@thm:cgla-representation).
- For a one-sided hypothesis no test that keeps the level $\alpha$ near $\theta_0$ has a larger limit power than the one-sided Wald test (@thm:cgla-power-bound).
- At the end of a uniform law the rate is $n$, and the limit experiment is exponential (@prop:cgla-uniform).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $z_\alpha$ | $\Phi^{-1}(1 - \alpha)$ | @sec:cgla-opening |
| $s_{\theta_0}$ | derivative in quadratic mean | @sec:cgla-dqm |
| $\Delta_n$ | $n^{-1/2} \sum_i s(X_i)$ | @sec:cgla-lan |
| $L_h$ | limit law under $\theta_0 + h/\sqrt n$ | @sec:cgla-representation |
| $\kappa(x, \cdot)$ | kernel of a randomized rule | @sec:cgla-representation |
