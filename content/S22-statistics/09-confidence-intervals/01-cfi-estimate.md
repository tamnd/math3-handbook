---
title: "Estimates and margins of error"
---

A statistic estimates a parameter. The sample proportion $\hat{p}$ estimates $p$, and the sample mean $\bar{x}$ estimates $\mu$. Such a single number is a point estimate. By Chapter 8, it is almost never exactly right. A good report says how far from the truth it may be.

## The margin of error

::: definition def:cfi-margin (Margin of error)
Let a statistic have a normal sampling distribution, centred at the parameter, with the standard error $\operatorname{SE}$. The **margin of error** at 95% is $1.96\operatorname{SE}$. An estimate is reported as "estimate $\pm$ margin of error".
:::

By @prop:sdi-95, the statistic lies within one margin of error of the parameter in 95% of all samples. So the margin of error measures the size of the error that chance can make in a sample, if we ignore the rare 5% of the samples.

::: example ex:cfi-poll-margin (A poll of 1000)
A poll asks 1000 voters at random, and $\hat{p} = 0.52$. By Chapter 8, $\operatorname{SE}(\hat{p}) = \sqrt{\frac{p(1 - p)}{n}}$. We do not know $p$, so we put $\hat{p}$ in its place:
$$ \sqrt{\frac{0.52 \cdot 0.48}{1000}} \approx 0.0158 , \qquad 1.96 \cdot 0.0158 \approx 0.031 . $$
The report is "52% $\pm$ 3.1 percentage points".
:::

A standard error with $\hat{p}$ in place of $p$ is an estimated standard error. For large samples the two are close, because $\hat{p}$ is close to $p$. For example, for $p = 0.5$ and $n = 1000$, the value $\hat{p} = 0.52$ gives 0.0158, and the true value is also 0.0158.

## Estimates without bias

A good estimate is right on average. Chapter 8 proved this for two statistics: $E(\hat{p}) = p$ and $E(\bar{x}) = \mu$.

::: definition def:cfi-unbiased (Unbiased estimate)
A statistic $T$ is an **unbiased estimate** of a parameter $\theta$ if $E(T) = \theta$ for every population of the kind under study. Otherwise the difference $E(T) - \theta$ is the bias of $T$.
:::

So $\hat{p}$ and $\bar{x}$ are unbiased. Chapter 3 computes the sample SD $s$ with the divisor $n - 1$, not $n$. The reason is the next theorem.

::: theorem thm:cfi-variance-unbiased (The divisor n - 1)
Let $X_1, \ldots, X_n$ with $n \ge 2$ be the values of a random sample with replacement from a population with the mean $\mu$ and the SD $\sigma$, and let $\bar{x}$ be their mean. Then
$$ E\left(\frac{(X_1 - \bar{x})^2 + \cdots + (X_n - \bar{x})^2}{n - 1}\right) = \sigma^2 . $$
So $s^2$ is an unbiased estimate of $\sigma^2$.
:::

::: proof
Write $X_i - \mu = (X_i - \bar{x}) + (\bar{x} - \mu)$ and square:
$$ \sum_i (X_i - \mu)^2 = \sum_i (X_i - \bar{x})^2 + 2(\bar{x} - \mu)\sum_i (X_i - \bar{x}) + n(\bar{x} - \mu)^2 . $$
The middle sum is $\sum_i X_i - n\bar{x} = 0$. So $\sum_i (X_i - \bar{x})^2 = \sum_i (X_i - \mu)^2 - n(\bar{x} - \mu)^2$. Each $(X_i - \mu)^2$ has the expected value $\sigma^2$ by @prop:sdi-one-draw, and $E\big((\bar{x} - \mu)^2\big) = \operatorname{Var}(\bar{x}) = \frac{\sigma^2}{n}$ by @thm:sdi-mean. By the linearity of expectation, $E\left(\sum_i (X_i - \bar{x})^2\right) = n\sigma^2 - \sigma^2 = (n - 1)\sigma^2$. Divide by $n - 1$.
:::

The values in a sample lie closer to their own mean $\bar{x}$ than to $\mu$, so the sum of squares about $\bar{x}$ is too small on average. The divisor $n - 1$ corrects this exactly.

::: example ex:cfi-two-values (A small check)
A population has two members, with the values 0 and 2. Then $\mu = 1$ and $\sigma^2 = 1$. A sample of 2 with replacement is $(0, 0)$, $(0, 2)$, $(2, 0)$ or $(2, 2)$, each with the chance $\frac14$. The values of $s^2$ are 0, 2, 2 and 0, with the mean 1. With the divisor 2 instead of 1 we would get 0, 1, 1 and 0, with the mean 0.5. The values of $s$ are 0, $\sqrt2$, $\sqrt2$ and 0, with the mean $\frac{\sqrt2}{2} \approx 0.71$, less than $\sigma = 1$.
:::

The last line shows that $s$ itself is not unbiased for $\sigma$, although $s^2$ is unbiased for $\sigma^2$. For large samples the bias of $s$ is small.

## What the margin of error covers

The margin of error counts one kind of error: the chance error of a random sample. It does not count bias. If a poll asks only people with a telephone at home, or if half of the people do not answer, the sample can be far from the population in a way that no formula sees. Chapter 1 describes these faults: [[selection-bias|selection bias]] and [[nonresponse-bias|nonresponse bias]].

::: pitfall
A poll that reports "$\pm 3$ points" does not promise that it is within 3 points of the truth. The promise holds only for a random sample, and even then only in about 95% of all samples. A biased poll of 100000 people has a tiny margin of error and can still be far from the truth.
:::

::: example ex:cfi-mean-margin (Hours of sleep)
In an invented survey, 64 students chosen at random report their hours of sleep. The mean is $\bar{x} = 7.1$ hours, and the sample SD is $s = 1.2$ hours. The estimated standard error of $\bar{x}$ is $\frac{1.2}{\sqrt{64}} = 0.15$ hours, so the margin of error is $1.96 \cdot 0.15 \approx 0.29$ hours. The report is "7.1 hours $\pm$ 0.29 hours".
:::

::: check chk:cfi-estimate
1. A survey of 400 people at random finds that 25% of them own a bicycle. Find the margin of error.
2. A survey of 1000 people is made only in the streets of a city centre at noon. It reports a margin of error of 3 points. What does the margin of error not cover?
3. A sample of 100 values has $\bar{x} = 52$ and $s = 10$. Find the margin of error of $\bar{x}$.
:::
