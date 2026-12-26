---
title: Random effects
---

From each of six batches of an intermediate product five samples of dyestuff were made, and their yields in grams were measured (@fig:unbi-batches). The data are from the book of Davies and Goldsmith [@davies1972], and we took them from the package `lme4` of the language R [@bates2015]. How much do the batches differ?

| batch | yields |
| --- | --- |
| $1$ | $1545, 1440, 1440, 1520, 1580$ |
| $2$ | $1540, 1555, 1490, 1560, 1495$ |
| $3$ | $1595, 1550, 1605, 1510, 1560$ |
| $4$ | $1445, 1440, 1595, 1465, 1545$ |
| $5$ | $1595, 1630, 1515, 1635, 1625$ |
| $6$ | $1520, 1455, 1450, 1480, 1445$ |

::: figure fig:unbi-batches {fig=p7-unbi-batches width=0.8}
The yields by batch (dots), with the mean of each batch (bars). The dashed line is the mean $1527.5$ of all values.
:::

## The model

The six batches are a sample of all batches of the plant. So we give each batch a random effect.

::: definition def:unbi-random-effects (Random effects model)
Let $k \ge 2$ and $m \ge 2$. In the balanced one-way **random effects model**
$$ X_{ij} = \mu + A_i + \varepsilon_{ij} , \qquad i = 1, \ldots, k , \quad j = 1, \ldots, m , $$ {#eq:unbi-random-effects}
all $A_i$ and $\varepsilon_{ij}$ are independent, $A_i$ has the law $N(0, \sigma_A^2)$, and $\varepsilon_{ij}$ has the law $N(0, \sigma^2)$. The parameters are $\mu \in \mathbb{R}$, $\sigma_A^2 \ge 0$ and $\sigma^2 > 0$. The numbers $\sigma_A^2$ and $\sigma^2$ are the **variance components**.
:::

Two values of the same batch have the covariance $\sigma_A^2$. Let $\bar X_i$ be the mean of batch $i$ and $\bar X$ the mean of all values. As in P2 let
$$ S_B = m \sum_{i=1}^k (\bar X_i - \bar X)^2 , \qquad S_W = \sum_{i=1}^k \sum_{j=1}^m (X_{ij} - \bar X_i)^2 , $$
and let $M_B = \frac{S_B}{k - 1}$ and $M_W = \frac{S_W}{k(m - 1)}$ be the mean squares.

::: theorem thm:unbi-variance-components (Best estimators of the variance components) {lean="none: Mathlib has no complete statistics"}
In the model @eq:unbi-random-effects let $\tau^2 = \sigma^2 + m \sigma_A^2$.

1. The statistics $\bar X$, $S_B$ and $S_W$ are independent. $\bar X$ has the law $N(\mu, \frac{\tau^2}{km})$, $\frac{S_B}{\tau^2}$ has the law $\chi^2(k - 1)$, and $\frac{S_W}{\sigma^2}$ has the law $\chi^2(k(m - 1))$.
2. The statistic $(\bar X, S_B, S_W)$ is sufficient and complete.
3. The best unbiased estimators of $\mu$, $\sigma^2$ and $\sigma_A^2$ are $\bar X$, $M_W$ and $\frac1m (M_B - M_W)$.
:::

::: proof
1. Let $\bar\varepsilon_i$ be the mean of the errors in batch $i$. By @thm:sdist-normal-sample, $\bar\varepsilon_i$ is independent of $\sum_j (\varepsilon_{ij} - \bar\varepsilon_i)^2$, and this sum divided by $\sigma^2$ has the law $\chi^2(m - 1)$. The batches and the effects are independent. So $S_W$ is independent of all $\bar X_i = \mu + A_i + \bar\varepsilon_i$, and $\frac{S_W}{\sigma^2}$ has the law $\chi^2(k(m - 1))$. The $\bar X_i$ are independent with the law $N(\mu, \frac{\tau^2}{m})$. Apply the same theorem to them.
2. In each batch rotate the coordinates so that the first one is $\sqrt m \, \bar X_i$. It has the law $N(\sqrt m \, \mu, \tau^2)$. The other $m - 1$ have the law $N(0, \sigma^2)$, and the sum of their squares is $\sum_j (X_{ij} - \bar X_i)^2$. All are independent. Since $\sum_i m (\bar X_i - \mu)^2 = S_B + km (\bar X - \mu)^2$, the density of the data is a constant times
$$ \frac{1}{\sigma^{k(m - 1)} \tau^k} \exp \Big( -\frac{S_W}{2 \sigma^2} - \frac{S_B + km (\bar X - \mu)^2}{2 \tau^2} \Big) . $$ {#eq:unbi-random-density}
So the laws form an exponential family with the statistic $(S_W, \, S_B + km \bar X^2, \, km \bar X)$ and the parameters $\eta = \big( -\frac{1}{2 \sigma^2}, -\frac{1}{2\tau^2}, \frac{\mu}{\tau^2} \big)$. If $\mu$, $\sigma_A^2$ and $\sigma^2$ vary, $\eta$ takes all values with $\eta_1 \le \eta_2 < 0$ and $\eta_3 \in \mathbb{R}$. This set contains the open set $\{\eta_1 < \eta_2 < 0\}$, so the statistic is complete (@thm:smod-full-rank-complete). It is sufficient by @thm:smod-factorization. It is a one-to-one function of $(\bar X, S_B, S_W)$ with a measurable inverse.
3. By part 1 the means of the three estimators are $\mu$, $\sigma^2$ and $\frac1m (\tau^2 - \sigma^2) = \sigma_A^2$, and their variances are finite. Apply @thm:unbi-convex-loss.
:::

For the dyestuff $M_B = 11271.5$ and $M_W = 2451.25$. The estimate of $\sigma_A^2$ is $\frac{11271.5 - 2451.25}{5} = 1764.05$. So the standard deviation is about $42.0$ grams between batches and $49.5$ grams within a batch.

## A negative estimate of a variance

The best unbiased estimator of $\sigma_A^2$ is negative if $M_B < M_W$. By part 1 the quotient $\frac{M_B/\tau^2}{M_W/\sigma^2}$ has the law $F(k - 1, k(m - 1))$, so
$$ P(M_B < M_W) = P \Big( F < \frac{\sigma^2}{\tau^2} \Big) = P \Big( F < \frac{1}{1 + m \sigma_A^2/\sigma^2} \Big) . $$ {#eq:unbi-negative}
For six batches of five values and $\sigma_A^2 = 0.1 \sigma^2$ this chance is $0.35$.

*The estimate $0$.* Let $\delta = \frac1m (M_B - M_W)$ and $\delta^+ = \max(\delta, 0)$. If $\delta < 0$, then $\lvert \delta^+ - \sigma_A^2 \rvert < \lvert \delta - \sigma_A^2 \rvert$, since $\sigma_A^2 \ge 0$. The chance of this is positive. So $\delta^+$ has a smaller mean squared error than $\delta$ for every parameter. It is no longer unbiased, because $E \, \delta^+ > E \, \delta = \sigma_A^2$.

*The likelihood of the residuals.* The law of $(S_B, S_W)$ does not depend on $\mu$. Its likelihood in $\sigma^2 \le \tau^2$ is proportional to
$$ \Big( \frac{1}{\tau^2} \Big)^{(k - 1)/2} e^{-S_B/(2\tau^2)} \cdot \Big( \frac{1}{\sigma^2} \Big)^{k(m - 1)/2} e^{-S_W/(2\sigma^2)} . $$ {#eq:unbi-residual-likelihood}
The first factor increases up to $\tau^2 = M_B$ and then decreases, and the second does the same with $\sigma^2 = M_W$. If $M_B \ge M_W$, both maxima are allowed, and we get the best unbiased estimates again. If $M_B < M_W$ and $\sigma^2 < \tau^2$, we can move one of the two numbers towards the other and increase the likelihood. So the maximum has $\sigma^2 = \tau^2$, which means $\hat\sigma_A^2 = 0$ and $\hat\sigma^2 = \frac{S_B + S_W}{km - 1}$. This method is the default of the package `lme4` [@bates2015].

Section 4.7 tests whether $\sigma_A^2$ is $0$. For the dyestuff the quotient of the mean squares is $4.60$.

::: check chk:unbi-random-effects
1. Two batches of two values are $1, 3$ and $4, 8$. Compute $M_B$, $M_W$ and the estimates of the variance components.
2. Estimate the standard deviation of $\bar X$ for the dyestuff. Compare with thirty independent values of the variance $M_W$.
3. Let $\sigma_A^2 = 0$, and let $k$ be very large. What is the chance of a negative estimate, about?
:::
