---
title: Summary
---

- An unbiased estimator is best at $\theta_0$ exactly if it is uncorrelated with every estimator of zero (@thm:unbi-zero-covariance). An unbiased function of a complete sufficient statistic is best for every convex loss (@thm:unbi-convex-loss).
- We find it by an equation, by a conditional mean, or by subtracting an estimator of zero. It can be useless, as $(-2)^X$ is (@ex:unbi-useless).
- Under the information conditions (@def:unbi-regular) derivatives go inside the integral (@lem:unbi-interchange). A statistic loses the mean conditional covariance of the score (@thm:unbi-information-loss).
- The covariance matrix of $T$ is at least $\dot\psi I^{-1} \dot\psi^{\mathsf T}$ (@thm:unbi-cramer-rao). An unknown nuisance parameter reduces the information to $I_{11 \cdot 2}$ (@prop:unbi-nuisance).
- Two laws give a bound without derivatives (@thm:unbi-hcr). For uniform laws the variance is of the order $\frac{1}{n^2}$.
- With a prior there is a bound for all estimators (@thm:unbi-van-trees), and a local one for large $n$ (@cor:unbi-local).
- U-statistics are best unbiased if only a density is assumed (@thm:unbi-u-best). For large $n$ their variance is about $r^2 \zeta_1/n$ (@thm:unbi-u-variance).
- In the balanced random effects model the usual estimators of the variance components are best unbiased (@thm:unbi-variance-components), but one can be negative.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $s_\theta$, $I(\theta)$ | score and information matrix | @sec:unbi-information |
| $I_T(\theta)$ | information in the statistic $T$ | @sec:unbi-information |
| $\tilde s_1$, $I_{11 \cdot 2}$ | efficient score and efficient information | @sec:unbi-cramer-rao |
| $J(w)$ | information in the prior density $w$ | @sec:unbi-van-trees |
| $U_n$, $\zeta_c$ | U-statistic, variance of the kernel with $c$ known arguments | @sec:unbi-u-statistics |
| $\sigma_A^2$, $\sigma^2$ | variance components | @sec:unbi-random-effects |
| $M_B$, $M_W$ | mean squares between and within batches | @sec:unbi-random-effects |
