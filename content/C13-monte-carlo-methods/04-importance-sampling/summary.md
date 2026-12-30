---
title: Summary
---

- The importance sampling estimator $\hat{\theta}_n = \frac{1}{n}\sum_i w(X_i) f(X_i)$ with $w = \pi/q$ is unbiased when $q > 0$ wherever $f\pi \ne 0$, and its variance is $\sigma_q^2/n$ (@prop:imps-unbiased). For $f \ge 0$ the density $q^* = f\pi/\pi(f)$ gives the variance 0 (@prop:imps-zero-variance).
- With unnormalized weights, the self-normalized estimator is consistent, and $\sqrt{n}(\tilde{\theta}_n - \theta)$ tends to $\mathcal{N}(0, \tau^2)$ (@thm:imps-self-normalized). Its bias is of order $1/n$ (@prop:imps-bias).
- About $e^L$ samples are needed, with $L = H(\pi \mid q)$: more are enough and fewer are too few when $\log w(Y)$ is concentrated (@thm:imps-chatterjee-diaconis).
- The effective sample size satisfies $\mathrm{ESS}_n/n \to 1/(1 + \chi^2(\pi \| q))$ (@prop:imps-ess-limit). It cannot see a region that $q$ never visits.
- The tilt with the mean $a$ is logarithmically efficient for $\mathbb{P}(S_n \ge na)$ (@thm:imps-log-efficiency). Siegmund's estimator $e^{-\gamma S_\tau}$ of a ruin probability has a relative variance at most $e^{2\gamma b} - 1$ for all $u$ (@thm:imps-siegmund).
- A defensive mixture bounds the weights by $1/a$ (@prop:imps-defensive). Multiple importance sampling is unbiased (@prop:imps-mis-unbiased), and the balance heuristic is close to the best weighting (@thm:imps-balance-heuristic).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $q$ | the proposal density | @sec:imps-estimator |
| $w = \pi/q$, $w_u$ | the importance weight, and the weight up to a constant | @sec:imps-estimator |
| $\sigma_q^2$ | the variance of one term $w(X)f(X)$ under $q$ | @sec:imps-estimator |
| $\tilde{\theta}_n$, $\tau^2$ | the self-normalized estimator and its limit variance | @sec:imps-self-normalized |
| $L$ | the relative entropy $H(\pi \mid q)$ | @sec:imps-sample-size |
| $\mathrm{ESS}$, $\chi^2(\pi \| q)$ | the effective sample size and the chi-square distance | @sec:imps-ess |
| $\lambda$, $R_n$ | the tilt and the tilted record | @sec:imps-tilting |
| $\gamma$, $\psi(u)$ | the Cramér root and the ruin probability | @sec:imps-siegmund |
| $q_a$ | the defensive mixture $a\pi + (1 - a)q$ | @sec:imps-mixtures |
