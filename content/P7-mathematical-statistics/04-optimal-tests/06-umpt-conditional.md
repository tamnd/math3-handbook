---
title: The t test and Fisher's exact test
---

We now read off the best unbiased tests for normal data, for two counts and for two proportions.

## Student's t test

For normal data the conditional law depends on $t$, but a change of the variable removes this. Let $X_1, \ldots, X_n$ be independent with the law $N(m, \sigma^2)$, $n \ge 2$, with both parameters unknown. Let $\bar X$ be the mean and $s^2 = \frac{1}{n - 1} \sum_i (X_i - \bar X)^2$.

::: proposition prop:umpt-t (The t tests are best) {lean="none: Mathlib has no Student law"}
Let $0 < \alpha < 1$ and $t_{obs} = \frac{\sqrt n \, (\bar X - m_0)}{s}$.

1. The test that rejects for $t_{obs} > t_{n - 1, \alpha}$ is UMPU with the level $\alpha$ for $m \le m_0$ against $m > m_0$.
2. The test that rejects for $\lvert t_{obs} \rvert > t_{n - 1, \alpha/2}$ is UMPU with the level $\alpha$ for $m = m_0$ against $m \ne m_0$.
:::

::: proof
Subtract $m_0$ from all data. So we may suppose that $m_0 = 0$. The density of the data has the exponent $\theta U + \zeta T$ with
$$ U = \sum_i X_i , \quad T = \sum_i X_i^2 , \quad \theta = \frac{m}{\sigma^2} , \quad \zeta = - \frac{1}{2 \sigma^2} , $$
and $\Omega = \mathbb{R} \times (-\infty, 0)$ is open. The hypotheses are $\theta \le 0$ and $\theta = 0$.

Let $W = U/\sqrt T$. For $\theta = 0$ the law of $W$ does not change if all data are multiplied by a constant, so it does not depend on $\sigma$. The statistic $T$ is sufficient and complete for $\theta = 0$ by @thm:smod-full-rank-complete. By Basu's theorem (@thm:smod-basu) $W$ and $T$ are independent for $\theta = 0$. So given $T = t$ the variable $U = W \sqrt t$ has a symmetric law without atoms, by the density in @ex:smod-normal-given-squares.

*Part 1.* Let $P(W > c) = \alpha$ for $\theta = 0$. The test that rejects for $U > c \sqrt T$ has the form and the condition of row (a), so it is UMPU by @thm:umpt-umpu-nuisance. Now
$$ t_{obs} = \frac{\sqrt n \, \bar X}{s} = \sqrt{n - 1} \, \frac{W/\sqrt n}{\sqrt{1 - W^2/n}} , $$ {#eq:umpt-t-w}
because $(n - 1) s^2 = T - U^2/n$. This is a strictly increasing function of $W \in (-\sqrt n, \sqrt n)$. So the test rejects for large $t_{obs}$, and its size is $\alpha$ exactly for the cut $t_{n - 1, \alpha}$.

*Part 2.* The test that rejects for $\lvert U \rvert > c' \sqrt T$ with $P(\lvert W \rvert > c') = \alpha$ has the form of row (d). Given $T = t$ the law of $U$ is symmetric about $0$ and the test is symmetric. So $E_0(U \phi \mid t) = 0 = \alpha E_0(U \mid t)$, and both conditions hold. By @eq:umpt-t-w it is the two-sided t test.
:::

The same steps treat the variance. For $\sigma = \sigma_0$ the sum of squares $S = (n - 1) s^2$ is independent of $\bar X$. Let $U = \sum_i X_i^2 = S + n \bar X^2$ with the parameter $-\frac{1}{2 \sigma^2}$, and let the other statistic be $\bar X$. Given $\bar X$, $U$ is $S$ plus a constant, and in the conditions of the table this constant cancels. So the unbiased test of @ex:umpt-variance with $r = n - 1$ is UMPU if the mean is unknown. This includes the one-sided test of $\sigma \ge \sigma_0$.

## Two counts and two proportions

Let $X$ and $Y$ be independent Poisson counts with the means $a \lambda_1$ and $b \lambda_2$, where the times $a, b > 0$ are known. Given $X + Y = t$, $X$ is binomial with the chance $\frac{a \lambda_1}{a \lambda_1 + b \lambda_2}$. A hypothesis about $\lambda_1/\lambda_2$ is a hypothesis about this chance, and the best unbiased tests are the binomial tests with the cuts of the last sections.

For two proportions let $X$ and $Y$ be independent, $X$ binomial with $m$ trials and the chance $p_1$, $Y$ binomial with $n$ trials and the chance $p_2$, and $0 < p_1, p_2 < 1$. The odds ratio is $\frac{p_1 (1 - p_2)}{(1 - p_1) p_2}$.

::: proposition prop:umpt-fisher (Two proportions) {lean="none: Mathlib has no hypergeometric law and no optimal tests"}
Let $\theta$ be the logarithm of the odds ratio. Given $X + Y = t$, the law of $X$ for $\theta = 0$ is hypergeometric,
$$ P_0(X = x \mid t) = \binom{m}{x} \binom{n}{t - x} \Big/ \binom{m + n}{t} , $$ {#eq:umpt-hypergeometric}
and for other $\theta$ its chances are in proportion to $\binom{m}{x} \binom{n}{t - x} e^{\theta x}$. The test that rejects for $X > c(t)$, and for $X = c(t)$ with the chance $\gamma(t)$, such that the size given $t$ is $\alpha$ under @eq:umpt-hypergeometric, is UMPU with the level $\alpha$ for $p_1 \le p_2$ against $p_1 > p_2$. The test with two cuts that satisfies the conditions of row (d) is UMPU for $p_1 = p_2$ against $p_1 \ne p_2$.
:::

::: proof
The joint chances are $\binom{m}{x} \binom{n}{y} p_1^x (1 - p_1)^{m - x} p_2^y (1 - p_2)^{n - y}$. With $\zeta = \ln \frac{p_2}{1 - p_2}$ the logarithm of the factor with $x$ and $y$ is $x (\theta + \zeta) + y \zeta = \theta x + \zeta (x + y)$, up to a term without $x$ and $y$. So $U = X$, $T = X + Y$, and $\Omega = \mathbb{R}^2$, since $(\theta + \zeta, \zeta)$ takes every value. The chances of $X$ given $t$ are in proportion to $\binom{m}{x} \binom{n}{t - x} e^{\theta x}$. For $\theta = 0$ their sum is $\binom{m + n}{t}$ (count the subsets with $t$ elements). The hypothesis $p_1 \le p_2$ is $\theta \le 0$. Now use @thm:umpt-umpu-nuisance.
:::

*Fisher's exact test* rejects if the tail of @eq:umpt-hypergeometric from the observed value on is at most $\alpha$. This is the test of the proposition *without* the draw. It is not the UMPU test: its size is smaller than $\alpha$, and so is its power.

::: example ex:umpt-table (Twelve of twenty against five of twenty)
A treatment helps $12$ of $20$ patients, and the control helps $5$ of $20$. Given $17$ successes in all, the chance of $12$ or more in the first group is $0.0268$ if the two chances are equal (@fig:umpt-fisher). The law @eq:umpt-hypergeometric is symmetric about $8.5$ here, because the groups are equally large. So the p-value for two sides is $0.0536$ under each usual definition: twice the tail, or the sum of all chances that are not larger than the chance of the observation.

The UMPU test with the size $0.05$ against $p_1 > p_2$ rejects for $X \ge 12$ and for $X = 11$ with the chance $0.3165$. The one against $p_1 \ne p_2$ rejects for $X \le 4$, for $X \ge 13$, and for $5$ and $12$ with the chance $0.919$. The usual two-sided test does not reject here at the level $0.05$. The UMPU test rejects in $92$ of $100$ draws.
:::

::: figure fig:umpt-fisher {fig=p7-umpt-fisher width=0.8}
The law of the number of successes in the first group for $20$ and $20$ patients and $17$ successes in all, if both chances are equal. The filled bars are the values from $12$ on, with the sum $0.0268$. The tinted bars are the values up to $5$, with the same sum.
:::

## The price of whole numbers

How much power does the test lose without the draw? Let $p_1 = 0.6$ and $p_2 = 0.25$, near the observed shares, with $n$ patients in each group and $\alpha = 0.05$ against $p_1 > p_2$. An exact sum over all tables gives:

| Patients in each group | $10$ | $20$ | $40$ |
| --- | --- | --- | --- |
| UMPU test | $0.456$ | $0.729$ | $0.943$ |
| Fisher's test without the draw | $0.329$ | $0.610$ | $0.909$ |

For $20$ patients the draw is worth $0.12$. It is not a real gain in knowledge, since the draw has nothing to do with the patients. Exact tests for two proportions that do not condition on the total exist as well. They need the largest size over the unknown common chance, and Section 4.10 has the program for such sums. The theorem says that none of them can be unbiased and better than the randomized test.

::: check chk:umpt-conditional
1. Why does the proof of @prop:umpt-t need $n \ge 2$?
2. Find $\gamma$ for the size $0.05$ in @ex:umpt-table from $P(X \ge 12) = 0.0268$ and $P(X = 11) = 0.0734$.
3. The hypothesis for two Poisson counts is $\lambda_1 = 2 \lambda_2$ with equal times. Which binomial chance belongs to it?
:::
