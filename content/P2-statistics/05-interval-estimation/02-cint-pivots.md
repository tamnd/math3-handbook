---
title: Pivots
---

The interval of @ex:cint-uniform-max came from a quantity, $\frac{M}{\theta}$, whose law did not depend on $\theta$. This is the general method for exact intervals.

::: definition def:cint-pivot (Pivot)
A **pivot** is a function $Q(X, \theta)$ of the data and the parameter whose law under $P_\theta$ is the same for every $\theta \in \Theta$, and is known.
:::

::: lean def:cint-pivot
:::

A pivot is not a statistic, since it contains $\theta$. For a normal sample with known $\sigma$, $\frac{\sqrt n(\bar X_n - \mu)}{\sigma}$ is a pivot with the law $\mathcal N(0, 1)$. With $\sigma$ unknown, replace it by $S_n$: by @cor:sdist-t-normal-sample, $\frac{\sqrt n(\bar X_n - \mu)}{S_n}$ has the law $t(n - 1)$ for every $\mu$ and $\sigma$.

::: theorem thm:cint-pivot-interval (Intervals from a pivot)
Let $Q(X, \theta)$ be a pivot whose distribution function $G$ is continuous. Let $\alpha_1, \alpha_2 \ge 0$ with $\alpha_1 + \alpha_2 = \alpha$, and let $a$ and $b$ be numbers with $G(a) = \alpha_1$ and $G(b) = 1 - \alpha_2$. Then the set
$$ C(X) = \{\theta \in \Theta : a \le Q(X, \theta) \le b\} $$
is a confidence set with the exact level $1 - \alpha$. If $\theta \mapsto Q(x, \theta)$ is continuous and strictly monotone for each $x$, then $C(X)$ is an interval.
:::

::: proof
For every $\theta$, the events $\{\theta \in C(X)\}$ and $\{a \le Q(X, \theta) \le b\}$ are the same. Under $P_\theta$ the variable $Q(X, \theta)$ has the distribution function $G$, which is continuous, so $P(Q = a) = 0$ and
$$ P_\theta(\theta \in C(X)) = G(b) - G(a) = 1 - \alpha_2 - \alpha_1 = 1 - \alpha . $$
If $Q(x, \cdot)$ is continuous and strictly increasing, then the set of $\theta$ with $a \le Q(x, \theta) \le b$ is the interval between the solutions of $Q(x, \theta) = a$ and $Q(x, \theta) = b$, cut to $\Theta$. A decreasing $Q$ is the same with the ends exchanged.
:::

::: lean thm:cint-pivot-interval
:::

The usual choice is $\alpha_1 = \alpha_2 = \frac\alpha2$, the equal tails. @fig:cint-pivot shows the step from the law of the pivot to the interval for the $t$ pivot.

::: theorem thm:cint-t-interval (The $t$ interval)
Let $X_1, \ldots, X_n$ be a sample from $\mathcal N(\mu, \sigma^2)$, with $n \ge 2$ and both parameters unknown. Then
$$ \bar X_n \pm t_{n-1, \alpha/2} \frac{S_n}{\sqrt n} $$
is a confidence interval for $\mu$ with the exact level $1 - \alpha$.
:::

::: proof
The pivot $T = \frac{\sqrt n(\bar X_n - \mu)}{S_n}$ has the law $t(n - 1)$ for every $(\mu, \sigma)$ (@cor:sdist-t-normal-sample), and its distribution function is continuous. Take $a = -t_{n-1,\alpha/2}$ and $b = t_{n-1,\alpha/2}$; the law is symmetric, so both tails have the mass $\frac\alpha2$. The map $\mu \mapsto T$ is strictly decreasing, and $-t_{n-1,\alpha/2} \le T \le t_{n-1,\alpha/2}$ is the same as $\bar X_n - t_{n-1,\alpha/2} \frac{S_n}{\sqrt n} \le \mu \le \bar X_n + t_{n-1,\alpha/2} \frac{S_n}{\sqrt n}$. @thm:cint-pivot-interval gives the level.
:::

::: lean thm:cint-t-interval
:::

This is the **t interval**. The point $t_{n-1, \alpha/2}$ is larger than $z_{\alpha/2}$, and the extra width pays for the estimate of $\sigma$. For $\alpha = 0.05$, $t_{9, 0.025} = 2.262$, $t_{29, 0.025} = 2.045$, and the limit is $z_{0.025} = 1.960$.

::: example ex:cint-drug-one (The first drug)
The first column of the sleep data (@ex:desc-sleep-pairs) has $n = 10$, $\bar x = 0.75$ and $s^2 = 3.201$, so $s = 1.789$ and the standard error is $\frac{s}{\sqrt{10}} = 0.566$. With $t_{9,0.025} = 2.262$, the 95 percent interval for the mean extra sleep is
$$ 0.75 \pm 2.262 \cdot 0.566 = 0.75 \pm 1.280 = [-0.53, 2.03] . $$
It contains 0: the data do not show that the first drug adds sleep.
:::

::: figure fig:cint-pivot {fig=p2-cint-pivot width=1}
The step from a pivot to an interval. Top: the $t(9)$ density with the central area 0.95 between $-2.262$ and $2.262$. Bottom: the values of $\mu$ for which the pivot $\frac{0.75 - \mu}{0.566}$ falls in that range, the interval $[-0.53, 2.03]$ of @ex:cint-drug-one.
:::

## A variance and a rate

::: proposition prop:cint-variance-interval (The interval for a normal variance)
For a sample from $\mathcal N(\mu, \sigma^2)$ with $n \ge 2$,
$$ \Bigl[ \frac{(n-1) S_n^2}{\chi^2_{n-1, \alpha/2}}, \; \frac{(n-1) S_n^2}{\chi^2_{n-1, 1 - \alpha/2}} \Bigr] $$
is a confidence interval for $\sigma^2$ with the exact level $1 - \alpha$. The square roots of its ends give an interval for $\sigma$.
:::

::: proof
By @thm:sdist-normal-sample, $Q = \frac{(n-1) S_n^2}{\sigma^2}$ has the law $\chi^2(n - 1)$ for every $(\mu, \sigma)$, so it is a pivot with a continuous distribution function. It decreases in $\sigma^2$, and $\chi^2_{n-1,1-\alpha/2} \le Q \le \chi^2_{n-1,\alpha/2}$ gives the interval. The map $\sigma^2 \mapsto \sigma$ is increasing, so the events for $\sigma^2$ and $\sigma$ are the same.
:::

::: lean prop:cint-variance-interval
:::

::: example ex:cint-sleep-variance (The spread of the sleep gains)
The ten sleep differences have $s^2 = 1.513$. With $\chi^2_{9, 0.025} = 19.023$ and $\chi^2_{9, 0.975} = 2.700$, the interval for $\sigma^2$ is
$$ \Bigl[ \frac{9 \cdot 1.513}{19.023}, \frac{9 \cdot 1.513}{2.700} \Bigr] = [0.716, 5.042] , $$
and the interval for $\sigma$ is $[0.846, 2.245]$ hours. It is not symmetric about $s = 1.230$, because the [[chi-squared-distribution|chi-squared law]] is skewed (@fig:cint-chi-squared). With ten values, the data fix $\sigma$ only within a factor of about 2.7.
:::

::: figure fig:cint-chi-squared {fig=p2-cint-chi-squared width=1}
Left: the $\chi^2(9)$ density with the tails of mass 0.025 cut at 2.700 and 19.023. The cut points are not symmetric about the mean 9. Right: the interval $[0.716, 5.042]$ for $\sigma^2$ from the sleep differences, with the estimate $s^2 = 1.513$ near its left end.
:::

The same method works outside the normal model. If $X_1, \ldots, X_n$ are exponential with the rate $\lambda$, then $\lambda X_i$ is exponential with the rate 1, and $2\lambda X_i$ has the law $\chi^2(2)$, since $\chi^2(2)$ is the exponential law with the mean 2. By @prop:sdist-chi-squared-additive the pivot $2 \lambda \sum_i X_i$ has the law $\chi^2(2n)$.

::: example ex:cint-exponential-rate (Lan's waiting times)
Lan's five waiting times of Chapter 4 add up to $\sum x_i = 6.5$ minutes (@ex:mle-exponential-likelihood), with the maximum likelihood estimate $\hat\lambda = \frac{5}{6.5} = 0.769$. With $\chi^2_{10, 0.975} = 3.247$ and $\chi^2_{10, 0.025} = 20.483$, the event $3.247 \le 2\lambda \cdot 6.5 \le 20.483$ gives the 95 percent interval
$$ \Bigl[ \frac{3.247}{13}, \frac{20.483}{13} \Bigr] = [0.250, 1.576] $$
for the rate per minute. Five values leave the rate uncertain by a factor of more than six.
:::

## One-sided bounds

Sometimes only one side matters: a drug must add at least some sleep, a part must last at least some time. Put all of $\alpha$ in one tail. From the $t$ pivot, $\bar X_n - t_{n-1,\alpha} \frac{S_n}{\sqrt n}$ is a lower confidence bound for $\mu$ with the level $1 - \alpha$, since $P(T \le t_{n-1,\alpha}) = 1 - \alpha$. For the sleep differences, $t_{9, 0.05} = 1.833$ gives the 95 percent lower bound $1.58 - 1.833 \cdot 0.389 = 0.87$ hours. It is higher than the left end 0.70 of the two-sided interval, because it puts the whole 5 percent on one side.

::: pitfall pit:cint-normality (Exact levels need the model)
The $t$ interval and the interval for $\sigma^2$ have the exact level only for normal data. For exponential data with $n = 10$, a simulation with 200000 samples gives the coverage 0.900 for the 95 percent $t$ interval and 0.764 for the interval for $\sigma^2$. For $n = 100$ the $t$ interval recovers to 0.942, by the central limit theorem and [[slutsky-theorem|Slutsky's theorem]]. The interval for $\sigma^2$ gets worse, at 0.691, because the variance of $S_n^2$ depends on the fourth moment, and the chi-squared law assumes the normal one. Check the shape of the data before you trust a variance interval.
:::

::: check chk:cint-pivots
1. A normal sample of size 16 has $\bar x = 20.3$ and $s = 2.4$. Give the 95 percent $t$ interval for $\mu$.
2. Show that $\frac{\bar X_n - \mu}{S_n}$ is a pivot in the normal model, and $\bar X_n - \mu$ is not.
3. Give the 90 percent upper confidence bound for $\sigma^2$ from the sleep differences, with $\chi^2_{9, 0.90} = 4.168$.
:::
