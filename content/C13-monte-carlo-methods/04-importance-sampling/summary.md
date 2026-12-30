---
title: Summary
---

- The importance sampling estimator $\hat{\theta}_n = \frac{1}{n}\sum_i w(X_i) f(X_i)$ with $w = \pi/q$ is unbiased when $q > 0$ wherever $f\pi \ne 0$, and its variance is $\sigma_q^2/n$ (@prop:imps-unbiased). For $f \ge 0$ the density $q^* = f\pi/\pi(f)$ gives the variance 0 (@prop:imps-zero-variance).
- With unnormalized weights, the self-normalized estimator is consistent, and $\sqrt{n}(\tilde{\theta}_n - \theta)$ tends to $\mathcal{N}(0, \tau^2)$ (@thm:imps-self-normalized). Its bias is of order $1/n$ (@prop:imps-bias).
- The sample size must be about $e^L$, with $L = H(\pi \mid q)$: more samples suffice, and fewer samples fail when $\log w(Y)$ stays close to its mean (@thm:imps-chatterjee-diaconis).
- The effective sample size satisfies $\mathrm{ESS}_n/n \to 1/(1 + \chi^2(\pi \| q))$ (@prop:imps-ess-limit). It cannot see a region that $q$ never visits.
- The tilt with the mean $a$ is logarithmically efficient for $\mathbb{P}(S_n \ge na)$ (@thm:imps-log-efficiency). Siegmund's estimator $e^{-\gamma S_\tau}$ of a ruin probability has a relative variance at most $e^{2\gamma b} - 1$ for all $u$ (@thm:imps-siegmund).
- A defensive mixture bounds the weights by $1/a$ (@prop:imps-defensive). Multiple importance sampling is unbiased (@prop:imps-mis-unbiased), and the balance heuristic is close to the best weighting (@thm:imps-balance-heuristic).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $q$ | the proposal density | @sec:imps-estimator |
| $w = \pi/q$ | the importance weight | @sec:imps-estimator |
| $w_u$ | the weight up to a constant | @sec:imps-self-normalized |
| $\sigma_q^2$ | the variance of one term $w(X)f(X)$ under $q$ | @sec:imps-estimator |
| $\tilde{\theta}_n$ | the self-normalized estimator | @sec:imps-self-normalized |
| $\tau^2$ | the limit variance of the self-normalized estimator | @sec:imps-self-normalized |
| $L$ | the relative entropy $H(\pi \mid q)$ | @sec:imps-sample-size |
| $\mathrm{ESS}_n$ | the effective sample size | @sec:imps-ess |
| $\chi^2(\pi \| q)$ | the chi-square distance | @sec:imps-ess |
| $\lambda$ | the tilt, in @sec:imps-tilting only; elsewhere $d\lambda$ is the Lebesgue measure | @sec:imps-tilting |
| $R_n$ | the record of one run for a rare event | @sec:imps-tilting |
| $\gamma$ | the Cramér root | @sec:imps-siegmund |
| $\psi(u)$ | the ruin probability | @sec:imps-siegmund |
| $q_a$ | the defensive mixture $a\pi + (1 - a)q$ | @sec:imps-mixtures |
