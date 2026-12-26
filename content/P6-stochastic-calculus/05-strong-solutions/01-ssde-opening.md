---
title: "A price with noise"
---

A deposit in a bank grows by the equation $s' = \mu s$, so $s(t) = s(0) e^{\mu t}$. A stock grows at a rate that changes from moment to moment. The simplest model adds to the rate a noise $\sigma \, dB_t$ whose effect is proportional to the price:
$$ dS_t = \mu S_t \, dt + \sigma S_t \, dB_t . $$ {#eq:ssde-gbm-equation}
This is a stochastic differential equation, short for the integral equation $S_t = S_0 + \int_0^t \mu S_u \, du + \int_0^t \sigma S_u \, dB_u$. Chapter 3 has already solved it: by @thm:itof-exponential with $X = \mu t + \sigma B$, the process $S_t = S_0 \, \mathcal{E}(X)_t$ is the one solution, and
$$ S_t = S_0 \exp \Big( \big( \mu - \tfrac12 \sigma^2 \big) t + \sigma B_t \Big) . $$ {#eq:ssde-gbm-solution}

::: example ex:ssde-stock (The mean and the median of a price)
Let $\mu = 0.05$, $\sigma = 0.2$ and $S_0 = 100$. The exponent in @eq:ssde-gbm-solution is Gaussian with mean $(\mu - \frac12 \sigma^2) t = 0.03 t$ and variance $\sigma^2 t = 0.04 t$. The median of $S_t$ is the value at the median $0$ of $\sigma B_t$, which is $100 e^{0.03 t}$. The mean uses $\mathbb{E} e^{\sigma B_t} = e^{\sigma^2 t/2}$, so it is $100 e^{0.05 t}$. At $t = 1$ the mean is $105.13$ and the median is $103.05$. The mean grows at the rate $\mu$ of the bank, while the typical path grows only at the rate $\mu - \frac12 \sigma^2$. At $t = 10$ the two are $164.87$ and $134.99$ (@fig:ssde-gbm).
:::

The gap comes from the large paths: a few of them pull the mean up, while half of the paths stay below the median. The function `GBMMeanMedian` of `examples/P6/sde` computes both numbers. A sample of $200000$ exact values of $S_1$ in its test has the mean $105.10$, and $50.1$ percent of the values lie below $103.05$.

::: figure fig:ssde-gbm {fig=p6-ssde-gbm width=0.95}
Twenty paths of geometric Brownian motion with $\mu = 0.05$, $\sigma = 0.2$ and $S_0 = 100$ on $[0, 10]$ (thin), the mean $100 e^{0.05 t}$ (solid) and the median $100 e^{0.03 t}$ (dashed). At $t = 10$ the mean is $164.87$ and the median $134.99$.
:::

This equation is linear, and it was solved by guessing. For an equation such as $dX_t = \sin(X_t) \, dt + \sqrt{1 + X_t^2} \, dB_t$ no formula is available. The chapter answers three questions about such equations. In what sense does a process solve them? When is there a solution, and when only one? Which properties of ordinary equations survive the noise: continuous dependence on the start, the Markov property, and the convergence of Euler's method?

::: check chk:ssde-opening
1. In @ex:ssde-stock, find the probability that $S_1 > 105.13$.
2. Which value of $\sigma$ makes the median of $S_t$ constant, for $\mu = 0.05$?
:::
