---
title: Prediction and sample size
---

A confidence interval is about a parameter. A patient who considers the second drug cares about the gain for one person, a new random variable. This section gives intervals for a new observation, and then turns the width of an interval into a rule for the size of a study.

::: definition def:cint-prediction-interval (Prediction interval)
Let $X_1, \ldots, X_n, X_{n+1}$ be i.i.d. with the law $P_\theta$, where $X_{n+1}$ is a future value that we do not see. A **prediction interval** with the level $1 - \alpha$ is a random interval $[L, U]$, computed from $X_1, \ldots, X_n$, with
$$ P_\theta(L \le X_{n+1} \le U) \ge 1 - \alpha \quad \text{for every } \theta . $$
:::

::: lean def:cint-prediction-interval
:::

Both $[L, U]$ and $X_{n+1}$ are random. The probability counts two sources of error: the error in the estimates of the law, and the scatter of the new value about its mean.

::: proposition prop:cint-prediction (The normal prediction interval)
For an i.i.d. sample from $\mathcal N(\mu, \sigma^2)$ with $n \ge 2$,
$$ \bar X_n \pm t_{n-1, \alpha/2} \, S_n \sqrt{1 + \frac1n} $$
is a prediction interval for $X_{n+1}$ with the exact level $1 - \alpha$.
:::

::: proof
The new value $X_{n+1}$ is independent of $(\bar X_n, S_n^2)$, and $\bar X_n$ is independent of $S_n^2$ (@thm:sdist-normal-sample). So $X_{n+1} - \bar X_n$ is normal with the mean 0 and the variance $\sigma^2 (1 + \frac1n)$, and it is independent of $\frac{(n-1)S_n^2}{\sigma^2} \sim \chi^2(n - 1)$. By @def:sdist-t,
$$ \frac{X_{n+1} - \bar X_n}{S_n \sqrt{1 + 1/n}} \sim t(n - 1) , $$
for every $\mu$ and $\sigma$. The event $|\,\cdot\,| \le t_{n-1,\alpha/2}$ is the event in the statement, and its probability is $1 - \alpha$.
:::

::: lean prop:cint-prediction
:::

::: example ex:cint-sleep-prediction (A new patient)
For the sleep differences, $\bar x = 1.58$, $s = 1.230$, and $t_{9,0.025} = 2.262$. The 95 percent prediction interval for the gain of a new patient is
$$ 1.58 \pm 2.262 \cdot 1.230 \cdot \sqrt{1.1} = 1.58 \pm 2.918 = [-1.34, 4.50] \text{ hours} . $$
The confidence interval for the mean gain is $[0.70, 2.46]$. The mean gain is surely positive, but a single patient may sleep less with the second drug.
:::

As $n$ grows, the confidence interval for $\mu$ shrinks to the point $\mu$, while the prediction interval tends to $\mu \pm z_{\alpha/2} \sigma$, the central part of the law of one observation (@fig:cint-prediction). More data tell us more about the law, but they cannot make a single new value less random.

::: figure fig:cint-prediction {fig=p2-cint-prediction width=1}
The half widths of the 95 percent confidence interval $t_{n-1,0.025} \frac{\sigma}{\sqrt n}$ (accent) and the prediction interval $t_{n-1,0.025} \, \sigma \sqrt{1 + \frac1n}$ (dark) against $n$, in units of $\sigma$, with $S_n$ replaced by $\sigma$. The first tends to 0, the second to $z_{0.025} = 1.96$ (dashed).
:::

::: pitfall pit:cint-prediction-normality (A prediction interval relies on the shape of the law)
The central limit theorem rescues the $t$ interval for large samples from a non-normal law, but it does not rescue a prediction interval. The interval is about one value $X_{n+1}$, whose law does not become normal as $n$ grows. For a skewed law, such as waiting times, the normal interval puts equal error on both sides where the true misses fall almost all on one side. Use the quantiles of a fitted model, or the order statistics of the sample, in place of $\pm t S$.
:::

## The size of a sample

Before a study, we can choose $n$ so that the interval has a chosen half width $E$. S22 called this half width the margin of error.

::: proposition prop:cint-sample-size (Sample size for a chosen width)
1. For a normal mean with known $\sigma$, the interval $\bar X_n \pm z_{\alpha/2} \frac{\sigma}{\sqrt n}$ has a half width at most $E$ if and only if $n \ge \bigl( \frac{z_{\alpha/2} \sigma}{E} \bigr)^2$.
2. For a proportion, the Wald interval has a half width at most $E$ for every value of $\hat p$ if $n \ge \bigl( \frac{z_{\alpha/2}}{2E} \bigr)^2$.
:::

::: proof
Part 1 is the inequality $z_{\alpha/2} \frac{\sigma}{\sqrt n} \le E$, solved for $n$. For part 2, $\hat p(1 - \hat p) \le \frac14$ for every $\hat p \in [0, 1]$, with equality at $\frac12$, so the half width is at most $\frac{z_{\alpha/2}}{2\sqrt n}$, and part 1 with $\sigma = \frac12$ applies.
:::

::: lean prop:cint-sample-size
:::

::: example ex:cint-poll (A poll and a battery test)
A poll wants a 95 percent margin of error of 3 percentage points. Part 2 gives $n \ge \bigl(\frac{1.96}{0.06}\bigr)^2 = 1067.1$, so 1068 people. This is why many polls ask about a thousand people. Halving the margin to 1.5 points needs four times as many, 4269.

Ana wants the mean life of brand B within half an hour. Her first sample suggests $\sigma \approx 1.3$ hours, but a guess from a small sample may be low, so she plans with $\sigma = 2$. Part 1 gives $n \ge \bigl(\frac{1.96 \cdot 2}{0.5}\bigr)^2 = 61.5$, so 62 batteries. With $\sigma$ unknown she will use the $t$ interval. For $n$ near 64 its point $t_{n-1, 0.025}$ is about 2.00, and $\bigl(\frac{2.00 \cdot 2}{0.5}\bigr)^2 = 64$, so she takes 64 batteries.
:::

The rule $n \propto \frac{1}{E^2}$ is the main fact about sample sizes: each extra digit of precision costs a hundred times the data. The margin of error of a poll covers only the random error of sampling. People who refuse to answer, or a list of names that misses part of the population, cause errors that no sample size removes.

::: check chk:cint-prediction
1. A normal sample of size 25 has $\bar x = 50$ and $s = 4$. Give the 95 percent confidence interval for $\mu$ and the 95 percent prediction interval for a new value, with $t_{24, 0.025} = 2.064$.
2. How many tosses of a coin give a 95 percent interval for $p$ of half width at most 0.01?
3. In part 1 of @prop:cint-sample-size, how does $n$ change if $\sigma$ doubles and $E$ doubles?
:::
