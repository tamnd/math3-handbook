---
title: The jackknife
---

Before computers could draw thousands of resamples, statisticians used a smaller set of subsamples: the $n$ samples that leave out one observation each. This is the jackknife. It needs only $n$ evaluations of the statistic, it removes the $\frac1n$ term of a bias exactly, and for smooth statistics it gives a standard error close to the bootstrap one. For the median it fails.

## Leave-one-out estimates

::: definition def:boot-jackknife (Jackknife)
Let $\hat\theta = s(x_1, \dots, x_n)$. The leave-one-out estimate $\hat\theta_{(i)}$ is the statistic of the $n - 1$ values without $x_i$, and $\hat\theta_{(\cdot)} = \frac1n \sum_i \hat\theta_{(i)}$ is their mean. The **jackknife** estimates of the bias and of the variance of $\hat\theta$ are
$$ \hat b_J = (n - 1)\big( \hat\theta_{(\cdot)} - \hat\theta \big) , \qquad v_J = \frac{n - 1}{n} \sum_{i=1}^n \big( \hat\theta_{(i)} - \hat\theta_{(\cdot)} \big)^2 . $$
The bias-corrected estimate is $\hat\theta_J = \hat\theta - \hat b_J = n\hat\theta - (n - 1)\hat\theta_{(\cdot)}$, and $\sqrt{v_J}$ is the jackknife standard error.
:::

::: lean def:boot-jackknife
:::

The factors $n - 1$ look strange. The leave-one-out estimates are much closer to each other than independent copies of $\hat\theta$ would be, because any two of them share $n - 2$ values. The factors make up for that, as the next two results show.

::: algorithm alg:boot-jackknife (Jackknife)
Input: the data $x_1, \dots, x_n$ and a statistic $s$. Output: the leave-one-out estimates, $\hat b_J$ and $\sqrt{v_J}$.

1. For $i = 1, \dots, n$, set $\hat\theta_{(i)}$ to $s$ of the data without $x_i$.
2. Compute their mean $\hat\theta_{(\cdot)}$ and their sample variance $w$.
3. Return $\hat b_J = (n - 1)(\hat\theta_{(\cdot)} - s(x))$ and $\sqrt{v_J} = \sqrt{\frac{(n-1)^2}{n} w}$.
:::

```go file=examples/P2/bootstrap/bootstrap.go region=jackknife
n := len(x)
loo = make([]float64, n)
rest := make([]float64, n-1)
for i := range x {
    copy(rest, x[:i])
    copy(rest[i:], x[i+1:])
    loo[i] = stat(rest)
}
m, v := MeanVar(loo)
nf := float64(n)
bias = (nf - 1) * (m - stat(x))
se = math.Sqrt((nf - 1) * (nf - 1) / nf * v) // (n-1)/n times the sum of squares
return loo, bias, se
```

## The bias

Quenouille introduced the jackknife estimate of bias [@quenouille1956; @efron2016, Section 10.6]. Many estimators have a bias with an expansion in powers of $\frac1n$. The jackknife removes the first term.

::: theorem thm:boot-jackknife-bias (The jackknife removes the 1/n bias)
Suppose that for every sample size $k$ the statistic $\hat\theta$ of $k$ i.i.d. values has the mean $E\, \hat\theta = \theta + \frac ak + \frac{b}{k^2}$, with constants $a$ and $b$. Then for $n \ge 2$,
$$ E\, \hat\theta_J = \theta - \frac{b}{n(n-1)} . $$
In particular $\hat\theta_J$ is unbiased when $b = 0$.
:::

::: proof
Each $\hat\theta_{(i)}$ is the statistic of $n - 1$ i.i.d. values, so $E\, \hat\theta_{(i)} = \theta + \frac{a}{n-1} + \frac{b}{(n-1)^2}$, and $E\, \hat\theta_{(\cdot)}$ has the same value. Then
$$ E\, \hat\theta_J = n\theta + a + \frac bn - (n - 1)\theta - a - \frac{b}{n-1} = \theta + b\Big( \frac1n - \frac{1}{n-1} \Big) = \theta - \frac{b}{n(n-1)} . $$
:::

::: lean thm:boot-jackknife-bias
:::

The plug-in variance has $E\, \hat\sigma_n^2 = \sigma^2 - \frac{\sigma^2}{n}$ by @prop:boot-plug-in-variance, so $a = -\sigma^2$ and $b = 0$, and its jackknife correction is unbiased. @exr:boot-jackknife-variance shows that it is exactly $S_n^2$.

## The variance

Tukey saw that the same leave-one-out values estimate a variance, and named the method the jackknife, as a rough and ready tool [@efron2016, Section 10.6]. For the mean, it gives the usual answer exactly.

::: proposition prop:boot-jackknife-mean (The jackknife of the mean)
For $\hat\theta = \bar x$, the jackknife bias estimate is 0 and $v_J = \frac{s^2}{n}$, where $s^2$ is the sample variance.
:::

::: proof
Without $x_i$ the mean is $\hat\theta_{(i)} = \frac{n\bar x - x_i}{n - 1}$. The mean of these values is $\frac{n\bar x - \bar x}{n-1} = \bar x$, so $\hat b_J = 0$. Also $\hat\theta_{(i)} - \bar x = \frac{\bar x - x_i}{n - 1}$, so
$$ v_J = \frac{n-1}{n} \sum_{i=1}^n \frac{(x_i - \bar x)^2}{(n-1)^2} = \frac1n \cdot \frac{1}{n-1} \sum_{i=1}^n (x_i - \bar x)^2 = \frac{s^2}{n} . $$
:::

::: lean prop:boot-jackknife-mean
:::

For the sleep data, the leave-one-out means are $\frac{15.8 - x_i}{9}$, from 1.24 to 1.76, and the jackknife standard error is $\frac{s}{\sqrt{10}} = 0.389$. For smooth statistics, such as a ratio of means or a correlation, the jackknife and the bootstrap standard errors are close. Efron described the jackknife as a linear approximation to the bootstrap [@efron1979, p. 1]. @fig:boot-jackknife shows the leave-one-out means of the sleep data, and also the medians.

::: figure fig:boot-jackknife {fig=p2-boot-jackknife width=0.68}
The leave-one-out estimates of the sleep data. Top: the ten means, around the dashed line at $\bar x = 1.58$; two of them coincide. Bottom: the ten medians, all equal to 1.3.
:::

## The median

@fig:boot-jackknife shows the trouble. Every leave-one-out median of the sleep data is 1.3, so $v_J = 0$, while the bootstrap standard error is 0.229. The cause is general.

::: proposition prop:boot-jackknife-median (The jackknife of the median) {lean="none: needs the law of the difference of two order statistics of a uniform sample; Mathlib does not have it"}
Let $n = 2m$, let $\hat\theta$ be the median, and let $D = X_{(m+1)} - X_{(m)}$. Then $v_J = \frac{n-1}{4} D^2$. If the $X_i$ are uniform on $(0, 1)$, then $P(D > d) = (1 - d)^n$ for $0 \le d \le 1$, and $n v_J$ converges in law to $\frac{E^2}{4}$ with $E$ exponential with the mean 1. The correct value is the constant $\frac14$, the variance of the limit law of $\sqrt n (\hat\theta - \frac12)$.
:::

::: proof
Leave out one of the $m$ smallest values. The $2m - 1$ values left have the middle value $X_{(m+1)}$. Leave out one of the $m$ largest, and the middle value is $X_{(m)}$. So half the $\hat\theta_{(i)}$ equal $X_{(m)}$ and half equal $X_{(m+1)}$, their mean is the midpoint, and each is at the distance $\frac D2$ from it. So $v_J = \frac{n-1}{n} \cdot n \cdot \frac{D^2}{4}$.

For uniform values, the pair $(X_{(m)}, X_{(m+1)})$ has the density $c\, u^{m-1} (1 - v)^{m-1}$ on $0 < u < v < 1$, with $c = \frac{n!}{(m-1)!\,(m-1)!}$: one value falls near $u$, one near $v$, $m - 1$ below $u$ and $m - 1$ above $v$. So
$$ P(D > d) = \int_0^{1-d} c\, u^{m-1} \int_{u+d}^1 (1 - v)^{m-1} \, dv \, du = \frac cm \int_0^{1-d} u^{m-1} (1 - d - u)^m \, du . $$
Put $u = (1 - d) w$. The integral becomes $(1 - d)^{2m} \int_0^1 w^{m-1} (1 - w)^m \, dw = (1-d)^n \frac{(m-1)!\, m!}{n!}$, by the Beta integral, and $\frac cm \cdot \frac{(m-1)!\,m!}{n!} = 1$.

Then $P(nD > y) = (1 - \frac yn)^n \to e^{-y}$ by @lem:clt-exp-limit, so $nD$ converges in law to $E$. Since $n v_J = \frac{n-1}{4n} (nD)^2$, Slutsky's theorem (@thm:sdist-slutsky) and the continuous map $y \mapsto y^2$ give the limit $\frac{E^2}{4}$. The last claim is @prop:sdist-quantile-asymptotic with $p = \frac12$ and the density 1.
:::

So $\frac{n v_J}{1/4}$ tends to the random variable $E^2$, with the mean 2 and the variance 20, instead of to 1. Efron gives this limit and contrasts it with the bootstrap, which estimates the variance of the median correctly [@efron1979, Section 3]. The median jumps between neighbouring order statistics, and the $n$ small changes of the jackknife do not see the size of the jump.

::: pitfall pit:boot-jackknife-unsmooth (The jackknife needs a smooth statistic)
Use the jackknife standard error only for statistics that change smoothly with the data: means, ratios of means, correlations, smooth functions of moments. For medians, quantiles and maxima, use the bootstrap. Efron and Hastie call the bootstrap more dependable than the jackknife for unsmooth statistics [@efron2016, Section 10.2].
:::

::: check chk:boot-jackknife
1. For the data 1, 2, 6, find the leave-one-out means and $v_J$. Compare with $\frac{s^2}{3}$.
2. Find the jackknife bias estimate of the plug-in variance for the data 1, 2, 6.
3. For $n = 2m$ and data with $X_{(m)} < X_{(m+1)}$, how many distinct values do the leave-one-out medians take?
:::
