---
title: Summary
---

- A dominated model has a countable mixture $P^*$ of its laws with the same null sets (@lem:smod-halmos-savage).
- $T$ is sufficient if one kernel gives the law of $X$ given $T$ for all $\theta$ (@def:smod-sufficient). Then $T$ and a random number make a new sample (@prop:smod-simulate).
- For densities this means $p_\theta = g_\theta(T) \, h$ (@thm:smod-factorization).
- Ratios of densities give a minimal sufficient statistic, and each dominated model on a Borel set of $\mathbb{R}^m$ has one (@thm:smod-minimal-ratio, @prop:smod-minimal-exists).
- In an exponential family $\nabla A(\eta) = E_\eta T$ and $\nabla^2 A(\eta) = \operatorname{Cov}_\eta T$, and with full rank the mean map is one-to-one inside $\Xi$ (@thm:smod-cumulants).
- An open set of parameters makes $T$ complete (@thm:smod-full-rank-complete). For all laws with a density the ordered sample is complete (@thm:smod-order-complete).
- A sufficient and boundedly complete statistic is minimal (@thm:smod-bahadur), and it is independent of every ancillary statistic (@thm:smod-basu).
- Given $T$, the law of $U$ has one parameter $\theta$ and no $\zeta$ (@thm:smod-conditional-family).
- The maximum likelihood estimate exists exactly when $\bar t$ lies inside the convex support, and it solves $\nabla A(\eta) = \bar t$ (@prop:smod-mle).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P^*$ | the mixture $\sum_j 2^{-j} P_{\theta_j}$ | @sec:smod-models |
| $P_\theta^T$ | the law of $T$ under $P_\theta$ | @sec:smod-sufficiency |
| $\kappa(t, B)$ | the law of $X$ given $T = t$ | @sec:smod-sufficiency |
| $X_{(i)}$ | the value number $i$ in the ordered sample | @sec:smod-sufficiency |
| $\Xi$, $\Xi^\circ$ | the natural parameter space and its interior | @sec:smod-exponential |
| $A(\eta)$ | the log-normalizer | @sec:smod-exponential |
| $K$ | the convex support of $T$ | @sec:smod-computing |
