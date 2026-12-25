---
title: Summary
---

- The expectation of a discrete random variable is $\mathbb{E}[X] = \sum_x x \, p_X(x)$, when this series converges absolutely (@def:expectation-discrete). Absolute convergence makes the sum independent of the order of the values.
- The expectation of a random variable with a density is $\mathbb{E}[X] = \int x \, f_X(x) \, dx$, when $\int |x| f_X(x) \, dx < \infty$ (@def:expectation-density). The Cauchy law has no mean, and its running means do not settle.
- For each random variable, the expectation is the limit of the means of the variables rounded down to finer grids. A variable is integrable when $\mathbb{E}[|X|] < \infty$ (@def:expectation-general). This definition agrees with the two cases (@thm:exp-general-agrees).
- The expectation is linear and monotone, with no condition of independence (@thm:linearity-expectation). Sums of indicators give many means with little work. The mean of $g(X)$ is $\sum g(x) p_X(x)$ or $\int g(x) f_X(x) \, dx$ (@thm:lotus).
- The variance $\operatorname{Var}(X) = \mathbb{E}[(X - \mu)^2] = \mathbb{E}[X^2] - \mu^2$ measures the spread, and $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$ (@prop:variance-formula). The standard deviation is its square root, and the moments are the means $\mathbb{E}[X^k]$.
- Markov: $\mathbb{P}(X \ge a) \le \mathbb{E}[X]/a$ for $X \ge 0$. Chebyshev: $\mathbb{P}(|X - \mu| \ge k\sigma) \le 1/k^2$ (@thm:markov-inequality, @thm:chebyshev-inequality).
- Jensen: $\varphi(\mathbb{E}[X]) \le \mathbb{E}[\varphi(X)]$ for a convex $\varphi$ (@thm:jensen). The proof uses a supporting line at the mean.
- The tail formula: $\mathbb{E}[N] = \sum_{n \ge 1} \mathbb{P}(N \ge n)$ for $N$ with values in $\{0, 1, 2, \ldots\}$, and $\mathbb{E}[X] = \int_0^\infty \mathbb{P}(X > x) \, dx$ for $X \ge 0$ (@prop:tail-formula). The St Petersburg game has an infinite mean.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{E}[X]$ | the expectation of the random variable $X$ | @sec:exp-discrete |
| $\operatorname{Var}(X)$ | the variance of the random variable $X$ | @sec:exp-variance |
| $\sigma$ | the standard deviation of a random variable, the square root of its variance | @sec:exp-variance |
