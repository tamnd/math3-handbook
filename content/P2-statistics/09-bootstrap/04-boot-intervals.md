---
title: Bootstrap intervals
---

P1 built a [[confidence-interval|confidence interval]] for a mean from the central limit theorem (@def:confidence-interval), and Chapter 5 builds exact intervals for normal samples from a [[statistical-pivot|pivot]], such as the [[t-interval|t interval]] (@thm:cint-t-interval). The bootstrap gives intervals for any statistic, from the quantiles of its replicates. There are several recipes, and they differ when the bootstrap law is skewed. This section gives four of them and compares their coverage.

Throughout, $\hat\theta_1^*, \dots, \hat\theta_B^*$ are the replicates, $1 - \alpha$ is the level, and $q_p^*$ is the [[sample-quantile|sample quantile]] of order $p$ of the replicates (@def:desc-sample-quantile): the replicate number $\lceil pB \rceil$ in increasing order.

## Four intervals

The normal interval uses only the standard error: $\hat\theta \pm z_{\alpha/2} \, \widehat{\operatorname{se}}_{\mathrm{boot}}$, with $z_{0.025} = 1.96$. It assumes that $\hat\theta$ is close to normal, and it ignores the shape of the bootstrap law.

::: definition def:boot-percentile (Percentile interval)
The **bootstrap percentile interval** of level $1 - \alpha$ is $\big[ q_{\alpha/2}^*, \; q_{1 - \alpha/2}^* \big]$.
:::

::: lean def:boot-percentile
:::

The percentile interval reads the answer off the histogram. The basic interval starts from the error instead. The bootstrap approximates the law of $\hat\theta - \theta$ by the law of $\hat\theta^* - \hat\theta$, whose quantiles are $q_p^* - \hat\theta$. Then
$$ P\big( q_{\alpha/2}^* - \hat\theta \le \hat\theta - \theta \le q_{1-\alpha/2}^* - \hat\theta \big) \approx 1 - \alpha , $$
and solving for $\theta$ gives the basic interval $\big[ 2\hat\theta - q_{1-\alpha/2}^*, \; 2\hat\theta - q_{\alpha/2}^* \big]$. It is the percentile interval reflected about $\hat\theta$. When the bootstrap law has a long right tail, the basic interval has a long left arm.

The fourth recipe bootstraps a studentized error, as Student did for the normal mean. It needs a standard error $\widehat{\operatorname{se}}$ that can be computed from each sample, as $\frac{s}{\sqrt n}$ for the mean.

::: definition def:boot-bootstrap-t (Bootstrap-t interval)
Let $\widehat{\operatorname{se}}$ be a standard error computed from the data, and $\widehat{\operatorname{se}}_b^*$ the same formula applied to the resample $b$. Let $t_p^*$ be the sample quantile of order $p$ of the values
$$ Z_b^* = \frac{\hat\theta_b^* - \hat\theta}{\widehat{\operatorname{se}}_b^*} , \qquad b = 1, \dots, B . $$
The **bootstrap-t interval** of level $1 - \alpha$ is $\big[ \hat\theta - t_{1-\alpha/2}^* \, \widehat{\operatorname{se}}, \; \hat\theta - t_{\alpha/2}^* \, \widehat{\operatorname{se}} \big]$.
:::

::: lean def:boot-bootstrap-t
:::

For the mean, $Z^*$ is the bootstrap copy of the [[studentized-mean|studentized mean]] (@cor:sdist-studentized-mean). The bootstrap-t interval replaces the quantiles of Student's t law by quantiles computed from the data.

::: algorithm alg:boot-percentile (Percentile interval)
Input: the data $x$, a statistic $s$, the number $B$ of resamples, the level $1 - \alpha$, and a seeded generator. Output: the percentile interval.

1. For $b = 1, \dots, B$, draw a resample $x^{*b}$ of $x$ and set $\hat\theta_b^* = s(x^{*b})$.
2. Return the replicates number $\lceil \frac{\alpha}{2} B \rceil$ and $\lceil (1 - \frac\alpha2) B \rceil$ in increasing order.
:::

```go file=examples/P2/bootstrap/bootstrap.go region=percentile
t := Replicates(rng, x, stat, B)
return Quantile(t, alpha/2), Quantile(t, 1-alpha/2)
```

::: algorithm alg:boot-t (Bootstrap-t interval)
Input: the data $x$, a statistic $s$, a standard error formula $\widehat{\operatorname{se}}$, the number $B$, the level $1 - \alpha$, and a seeded generator. Output: the bootstrap-t interval.

1. Compute $\hat\theta = s(x)$ and $\widehat{\operatorname{se}}(x)$.
2. For $b = 1, \dots, B$, draw a resample $x^{*b}$. If $\widehat{\operatorname{se}}(x^{*b}) > 0$, record $Z_b^* = \frac{s(x^{*b}) - \hat\theta}{\widehat{\operatorname{se}}(x^{*b})}$.
3. Return $\hat\theta - t_{1-\alpha/2}^* \widehat{\operatorname{se}}(x)$ and $\hat\theta - t_{\alpha/2}^* \widehat{\operatorname{se}}(x)$, with the quantiles of the recorded $Z_b^*$.
:::

```go file=examples/P2/bootstrap/bootstrap.go region=bootstrap-t
theta, s := stat(x), se(x)
z := make([]float64, 0, B)
for range B {
    xs := Resample(rng, x)
    if sb := se(xs); sb > 0 {
        z = append(z, (stat(xs)-theta)/sb)
    }
}
return theta - Quantile(z, 1-alpha/2)*s, theta - Quantile(z, alpha/2)*s
```

A resample with all values equal has $\widehat{\operatorname{se}}^* = 0$. For ten distinct values its probability is $10 \cdot 10^{-10}$, and the code skips it.

::: example ex:boot-sleep-intervals (Five intervals for the sleep data)
For the mean of the sleep data, $B = 2000$ resamples (seed 2026) give $\widehat{\operatorname{se}}_{\mathrm{boot}} = 0.371$, $q_{0.025}^* = 0.96$ and $q_{0.975}^* = 2.42$. The 95% intervals are:

| interval | lower | upper |
| --- | --- | --- |
| normal, $1.58 \pm 1.96 \cdot 0.371$ | 0.85 | 2.31 |
| percentile | 0.96 | 2.42 |
| basic, $3.16 - 2.42$ and $3.16 - 0.96$ | 0.74 | 2.20 |
| bootstrap-t | 0.93 | 3.05 |
| Student, $1.58 \pm 2.262 \cdot 0.389$ | 0.70 | 2.46 |

The bootstrap-t quantiles are $t_{0.025}^* = -3.78$ and $t_{0.975}^* = 1.67$, far from Student's $\pm 2.262$. Resamples that miss the value 4.6 have a small mean and a small $s^*$, so their $Z^*$ is large and negative. That stretches the interval to the right. @fig:boot-intervals draws the five intervals over the histogram of the replicates.
:::

::: figure fig:boot-intervals {fig=p2-boot-intervals width=0.68}
The histogram of 2000 bootstrap means of the sleep data and five 95% intervals for the mean: the normal, percentile, basic and bootstrap-t intervals, and Student's t interval in grey. The dashed line is $\bar x = 1.58$.
:::

## A change of parameter

We may report a scale parameter or its logarithm, a correlation or Fisher's transform of it. An interval method should not depend on that choice. The percentile interval has this property.

::: proposition prop:boot-percentile-invariance (Percentile intervals respect monotone maps)
Let $m$ be a strictly increasing function, and estimate $\varphi = m(\theta)$ by $m(\hat\theta)$. If the percentile interval for $\varphi$ uses the replicates $m(\hat\theta_1^*), \dots, m(\hat\theta_B^*)$ of the same resamples, it is $\big[ m(q_{\alpha/2}^*), \; m(q_{1-\alpha/2}^*) \big]$.
:::

::: proof
Since $m$ is strictly increasing, $\hat\theta_a^* < \hat\theta_b^*$ exactly when $m(\hat\theta_a^*) < m(\hat\theta_b^*)$. So sorting the values $m(\hat\theta_b^*)$ puts them in the order of the $\hat\theta_b^*$, and the value number $k$ in the new order is $m$ of the value number $k$ in the old order. Take $k = \lceil \frac\alpha2 B \rceil$ and $k = \lceil (1 - \frac\alpha2) B \rceil$.
:::

::: lean prop:boot-percentile-invariance
:::

The normal and the basic intervals lack this property, since $m(2\hat\theta - q) \ne 2m(\hat\theta) - m(q)$ unless $m$ is affine. The bootstrap-t interval lacks it too [@efron2016, Section 11.2]. The property explains when the percentile interval works. Suppose that some increasing $m$ makes both $m(\hat\theta) - m(\theta)$ and its bootstrap copy $m(\hat\theta^*) - m(\hat\theta)$ normal with the mean 0 and the same variance. Then the percentile interval for $m(\theta)$ is right, and so is its image for $\theta$. We need not know $m$.

## Coverage

The [[coverage-probability|coverage probability]] of a bootstrap interval (@def:cint-coverage) is only approximately its level. A simulation shows how good the approximation is. @fig:boot-coverage draws samples from the exponential law with the mean 1, a skewed law, and counts how often each 95% interval contains 1.

::: figure fig:boot-coverage {fig=p2-boot-coverage width=0.68}
The coverage of three 95% bootstrap intervals for the mean of an exponential law, against the sample size $n$, from 1000 samples for each $n$ and $B = 1000$ resamples for each sample. The Monte Carlo standard error of each point is about 0.007.
:::

At $n = 5$ the percentile interval covers in 78% of the samples and the basic interval in 76%. The bootstrap-t interval covers in 93%, and it stays near 95% for every $n$. All three improve as $n$ grows. Efron and Hastie describe a refinement of the percentile interval, the BCa interval, "bias-corrected and accelerated". It shifts and stretches the percentile levels with two constants estimated from the data, and its coverage error is of order $\frac1n$ instead of $\frac{1}{\sqrt n}$ [@efron2016, Section 11.4].

::: pitfall pit:boot-small-n (Bootstrap intervals for small samples)
A bootstrap interval from five or ten observations can cover much less often than its nominal level. The bootstrap law describes the data, and a small sample of a skewed law rarely contains its long tail. Report the method, $B$ and the sample size, and do not read a percentile interval from ten points as a 95% statement.
:::

::: check chk:boot-intervals
1. With $B = 1000$ and $\alpha = 0.1$, which replicates in increasing order give the percentile interval?
2. The percentile interval of a standard deviation is $[2, 5]$. What is the percentile interval of the variance from the same resamples?
3. For $\hat\theta = 10$, $q_{0.025}^* = 8$ and $q_{0.975}^* = 15$, find the basic interval.
:::
