---
title: Bernstein's inequality
---

The bound $\mathbb{E}[e^{\lambda X}] \le e^{K^2\lambda^2}$ for $|\lambda| \le \frac{1}{K}$ explains the two regimes. Chernoff's method wants $\lambda$ proportional to the deviation $t$. For small $t$ this $\lambda$ is allowed, and the result is $e^{-ct^2}$. For large $t$ the best allowed value is the end of the interval, which does not depend on $t$, and the result is $e^{-ct}$.

## Sub-exponential terms

::: theorem thm:sgv-bernstein (Bernstein's inequality for sums) {lean="none: Mathlib has no Orlicz norm of a random variable, only the moment generating function"}
Let $X_1, \ldots, X_n$ be independent with mean 0 and $\lVert X_i \rVert_{\psi_1} \le K_i$, where $K_i > 0$. Let $V = \sum_i K_i^2$ and $M = \max_i K_i$. Then for each $t \ge 0$
$$ \mathbb{P}\Big(\sum_{i=1}^n X_i \ge t\Big) \le \exp\Big(-\min\Big(\frac{t^2}{4V}, \frac{t}{2M}\Big)\Big) . $$ {#eq:sgv-bernstein}
If all $K_i \le K$, then for each vector $a \in \mathbb{R}^n$ with $a \ne 0$
$$ \mathbb{P}\Big(\Big|\sum_{i=1}^n a_iX_i\Big| \ge t\Big) \le 2\exp\Big(-\min\Big(\frac{t^2}{4K^2|a|^2}, \frac{t}{2K\max_i|a_i|}\Big)\Big) . $$ {#eq:sgv-bernstein-weights}
:::

This and the next theorem are **Bernstein's inequality for sums**.

::: proof
Let $S = \sum_i X_i$. By @prop:sgv-psi1, $\mathbb{E}[e^{\lambda X_i}] \le e^{K_i^2\lambda^2}$ for $0 \le \lambda \le \frac{1}{M}$, since $\frac{1}{M} \le \frac{1}{K_i}$. Independence and Chernoff's bound give
$$ \mathbb{P}(S \ge t) \le e^{V\lambda^2 - \lambda t} \qquad \text{for } 0 \le \lambda \le \frac{1}{M} . $$
If $t \le 2V/M$, then $\lambda = t/(2V)$ is allowed, and the exponent is $-t^2/(4V)$. If $t > 2V/M$, take $\lambda = \frac{1}{M}$. Then $V < tM/2$, and the exponent is $\frac{V}{M^2} - \frac{t}{M} < \frac{t}{2M} - \frac{t}{M} = -\frac{t}{2M}$. In both cases the exponent is at most $-\min(t^2/(4V), t/(2M))$.

For the second bound apply the first one to the variables $a_iX_i$ with $a_i \ne 0$ and to $-a_iX_i$, whose norms are at most $|a_i|K$.
:::

The two terms are equal at $t = 2V/M$, which is $2nK$ for $n$ terms with the same norm $K$. So the bell reaches out to about $\sqrt{n}$ standard deviations. If the moment generating function is known, a direct estimate gives better constants.

::: example ex:sgv-chi-squared (The chi-squared law)
Let $Y = g_1^2 + \cdots + g_n^2$ with independent standard Gaussian variables. Then $Y$ has the chi-squared law with $n$ degrees of freedom (@def:cl-chi-squared), with the mean $n$ and the variance $2n$. For $0 \le \lambda \le \frac{1}{4}$
$$ \log\mathbb{E}\big[e^{\lambda(g^2 - 1)}\big] = -\lambda - \frac{1}{2}\log(1 - 2\lambda) = \sum_{k \ge 2} \frac{(2\lambda)^k}{2k} \le \frac{1}{4}\sum_{k \ge 2}(2\lambda)^k = \frac{\lambda^2}{1 - 2\lambda} \le 2\lambda^2 . $$
The same upper bound holds for $-\frac{1}{4} \le \lambda < 0$, since there the series is at most its first term $\lambda^2$. So the proof of the theorem works with $K_i^2 = 2$ and $M = 4$, and it gives
$$ \mathbb{P}(|Y - n| \ge t) \le 2\exp\Big(-\min\Big(\frac{t^2}{8n}, \frac{t}{8}\Big)\Big) . $$ {#eq:sgv-chi-squared}
In particular $\mathbb{P}(|Y - n| \ge \delta n) \le 2e^{-\delta^2n/8}$ for $0 \le \delta \le 1$: the mean of $n$ squares is within $\delta$ of 1, except with an exponentially small probability.

For $n = 100$ and $t = 10$ the exact tail $0.232$ is close to the Gaussian tail $0.240$ with the variance 200. For $t = 100$ the two numbers are $1.2 \cdot 10^{-8}$ and $7.7 \cdot 10^{-13}$. @fig:sgv-two-regimes shows both regimes.
:::

::: figure fig:sgv-two-regimes {fig=p8-sgv-two-regimes width=1.0 panels=2}
Two regimes. (a) The exponent $\min(t^2/(4V), t/(2M))$ of Bernstein's inequality for $V = 1$ and $M = 1$ (solid). It follows the parabola up to $t = 2V/M = 2$ and the line after it; the dashed parts are not used. (b) The tail $\mathbb{P}(Y \ge 100 + t)$ of the chi-squared law with 100 degrees of freedom (dots), a Gaussian tail with the same variance (dashed), and the bound $\exp(-\min(t^2/800, t/8))$ (solid), on a logarithmic scale.
:::

## Bounded terms with a small variance

Hoeffding's inequality for bounded variables does not use the variance, and for a rare event it loses much. The second theorem of Bernstein uses the variance near the mean, and the bound for the terms only far away.

::: theorem thm:sgv-bernstein-bounded (Bernstein's inequality for bounded terms) {lean="none: Mathlib has no inequality of Bernstein or Bennett for sums of random variables"}
Let $X_1, \ldots, X_n$ be independent with mean 0 and $|X_i| \le M$ almost surely, and let $\sigma^2 = \sum_i \mathbb{E}[X_i^2] > 0$. Then for each $t \ge 0$
$$ \mathbb{P}\Big(\sum_{i=1}^n X_i \ge t\Big) \le \exp\Big(-\frac{t^2}{2(\sigma^2 + Mt/3)}\Big) . $$ {#eq:sgv-bernstein-bounded}
:::

::: proof
For $k \ge 2$ we have $\mathbb{E}[X_i^k] \le M^{k-2}\,\mathbb{E}[X_i^2]$ and $k! \ge 2 \cdot 3^{k-2}$. The series converges uniformly, since $X_i$ is bounded. So for $0 \le \lambda < 3/M$
$$ \mathbb{E}[e^{\lambda X_i}] = 1 + \sum_{k \ge 2} \frac{\lambda^k\,\mathbb{E}[X_i^k]}{k!} \le 1 + \frac{\lambda^2\,\mathbb{E}[X_i^2]}{2}\sum_{k \ge 2}\Big(\frac{\lambda M}{3}\Big)^{k-2} \le \exp\Big(\frac{\lambda^2\,\mathbb{E}[X_i^2]}{2(1 - \lambda M/3)}\Big) . $$
Let $D = \sigma^2 + Mt/3$ and $\lambda = t/D$. Then $\lambda M/3 < 1$ and $1 - \lambda M/3 = \sigma^2/D$. Multiply the $n$ bounds and use Chernoff's bound. The exponent is at most
$$ \frac{\lambda^2\sigma^2}{2(1 - \lambda M/3)} - \lambda t = \frac{\lambda^2D}{2} - \lambda t = \frac{t^2}{2D} - \frac{t^2}{D} = -\frac{t^2}{2D} . $$
:::

For small $t$ the bound is close to $e^{-t^2/(2\sigma^2)}$, with the true variance and the best constant 2. For large $t$ it is close to $e^{-3t/(2M)}$. The theorem for $-X_i$ bounds the lower tail.

::: check chk:sgv-bernstein
1. Let $X_i = \xi_i - 1$ for $n$ independent exponential variables $\xi_i$ with mean 1. For which $t$ does @eq:sgv-bernstein with $\lVert X_i \rVert_{\psi_1} \le 4$ use the term $t/(2M)$?
2. A sum of 10,000 independent variables with mean 0, values in $[-1, 1]$ and variance $0.01$ each: compare the bounds of Hoeffding and Bernstein for $t = 50$.
:::
