---
title: Basu's theorem
---

A statistic whose law does not depend on $\theta$ says nothing about $\theta$ when it stands by itself. Is it then independent of a sufficient statistic? With bounded completeness it is.

::: definition def:smod-ancillary (Ancillary statistic)
An **ancillary statistic** is a statistic $V$, with values in any measurable space, whose law under $P_\theta$ is the same for all $\theta \in \Theta$.
:::

::: theorem thm:smod-basu (Basu) {lean="none: Mathlib has no sufficient statistics"}
Let $T$ be sufficient and boundedly complete for a model, and let $V$ be ancillary. Then $T$ and $V$ are independent under every $P_\theta$.
:::

::: proof
Let $\kappa$ be the kernel of $T$, let $D$ be a measurable set of values of $V$, and let $q = P_\theta(V \in D)$, which is the same number for all $\theta$. The function $g(t) = \kappa(t, \{x : V(x) \in D\}) - q$ is bounded and measurable, and @eq:smod-sufficient with $C = \mathcal{T}$ gives
$$ E_\theta \, g(T) = P_\theta(V \in D) - q = 0 \qquad \text{for all } \theta . $$
So $g(T) = 0$ almost surely. For every measurable $C \subseteq \mathcal{T}$ we get
$$ P_\theta(V \in D, \, T \in C) = \int_C \kappa(t, \{V \in D\}) \, P_\theta^T(dt) = q \, P_\theta(T \in C) = P_\theta(V \in D) \, P_\theta(T \in C) . $$
:::

This is **Basu's theorem**. It proves that two statistics are independent without a joint density.

::: example ex:smod-basu-normal (Mean and variance of a normal sample)
Fix $\sigma$. For a sample from $N(m, \sigma^2)$ with unknown $m$ the mean $\bar X$ is sufficient and complete by @thm:smod-full-rank-complete. The sum $\sum_i (X_i - \bar X)^2$ does not change if we add $m$ to all values, so it is ancillary. By Basu's theorem it is independent of $\bar X$. This holds for each $\sigma$, so it holds for all normal laws. P2 proves it with an orthogonal matrix (@thm:sdist-normal-sample).
:::

::: example ex:smod-basu-share (The share of one value)
Let $X_1, \ldots, X_n$ be a sample from the exponential law with an unknown rate $b$. The sum $S$ is sufficient and complete. The share $V = X_1/S$ does not change if all values are multiplied by a constant, so it is ancillary, and it is independent of $S$. From $X_1 = V S$ we get $E X_1^2 = E V^2 \cdot E S^2$. Here $E X_1^2 = 2/b^2$ and $E S^2 = \operatorname{Var} S + (E S)^2 = n(n + 1)/b^2$. So
$$ E \Big( \frac{X_1}{X_1 + \cdots + X_n} \Big)^2 = \frac{2}{n(n + 1)} . $$ {#eq:smod-share}
For $n = 5$ this is $\frac{1}{15}$.
:::

::: figure fig:smod-basu {fig=p7-smod-basu width=0.9 panels=2}
The sum $x_1 + x_2$ and the share $x_1/(x_1 + x_2)$ for $400$ samples of size $2$. (a) Exponential law with mean $1$: the share has the same spread at every sum. (b) Uniform law on $(0, 1)$, from the family of the uniform laws on $(0, \theta)$: a sum near $2$ forces a share near $\frac12$. Here the sum is not sufficient.
:::

## When no complete statistic exists

For the uniform laws on $(\theta - \frac12, \theta + \frac12)$ the pair $(X_{(1)}, X_{(n)})$ is minimal, and the range $R$ is ancillary. The range is a function of the pair and not constant for $n \ge 2$, so the pair is not boundedly complete. What does the ancillary part do here?

::: example ex:smod-range (The range tells how exact the estimate is)
Estimate $\theta$ by the midrange $M = \frac12 (X_{(1)} + X_{(n)})$. The pair $(X_{(1)}, X_{(n)})$ has the density $n(n - 1)(x_{(n)} - x_{(1)})^{n-2}$ on the triangle $\theta - \frac12 < x_{(1)} < x_{(n)} < \theta + \frac12$. The density depends only on the range. So given $R = r$ the midrange has the uniform law on the interval $\theta \pm \frac{1 - r}{2}$. Therefore
$$ P_\theta\big( \lvert M - \theta \rvert \le 0.475 (1 - r) \mid R = r \big) = 0.95 , \qquad P_\theta( \lvert M - \theta \rvert > w ) = (1 - 2w)^n . $$ {#eq:smod-range}
The second formula, for $0 \le w \le \frac12$, ignores the range. For $n = 5$ it gives the half width $w = 0.225$ of an interval with $95$ percent. Given the range the half width is $0.095$ for $r = 0.8$ and $0.333$ for $r = 0.3$. The mean of $R$ is $\frac{n-1}{n+1} = \frac23$, so the mean half width is $\frac{0.475}{3} = 0.158$.

Both methods are right in $95$ percent of all samples. But $M \pm 0.225$ is right in all samples with $r = 0.8$, and only in $64$ percent of the samples with $r = 0.3$. A person who sees the range prefers the interval that uses it.
:::

::: figure fig:smod-range {fig=p7-smod-range width=0.85 panels=2}
The likelihood function of the uniform family for two samples of size $5$ with the midrange $0$. The function is $1$ on an interval of the length $1 - r$ and $0$ elsewhere. The ticks on the axis are the sample. (a) For the range $0.3$ all $\theta$ with $\lvert \theta \rvert < 0.35$ are possible. (b) For the range $0.8$ only $\lvert \theta \rvert < 0.1$ is possible.
:::

::: check chk:smod-basu
1. Show with Basu's theorem that $X_{(n)}$ and $X_{(1)}/X_{(n)}$ are independent for a sample from the uniform law on $(0, \theta)$, $\theta > 0$. Use that the maximum is complete.
2. A constant is ancillary. Which other statistic is independent of every statistic?
3. For $n = 5$ and $r = 0.5$, how often does $M \pm 0.225$ contain $\theta$?
:::
