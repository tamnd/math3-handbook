---
title: The plug-in principle
---

Most parameters of a law are computed from its distribution function. The mean of $F$ is an integral against $F$, the median is a value of the quantile function of $F$, and the variance is an integral again. If we replace $F$ with the empirical distribution function $F_n$, we get an estimate of the parameter. This section makes the idea precise and shows that it gives the familiar estimates.

## Parameters as functionals

Let $\mathcal{F}$ be a set of distribution functions on $\mathbb{R}$ that contains every empirical distribution function. In this chapter $F_n$ is the [[empirical-distribution-function|empirical distribution function]] of the data (@def:desc-ecdf). It is the distribution function of the law that puts the mass $\frac1n$ on each data value, and the mass $\frac{k}{n}$ on a value that appears $k$ times.

::: definition def:boot-functional (Statistical functional)
A **statistical functional** is a map $T : \mathcal{F} \to \mathbb{R}$. When the data are an [[iid-sample|i.i.d. sample]] from $F \in \mathcal{F}$, the number $\theta = T(F)$ is the parameter that $T$ describes.
:::

::: example ex:boot-functionals (Four functionals)
1. The mean: $T(F) = \int x \, dF(x)$, on the laws with $\int |x| \, dF(x) < \infty$. For a law with the density $f$ it is $\int x f(x) \, dx$, and for a law on the points $a_1, \dots, a_k$ with the masses $p_1, \dots, p_k$ it is $\sum_j a_j p_j$.
2. The variance: $T(F) = \int (x - \mu_F)^2 \, dF(x)$, where $\mu_F$ is the mean of $F$.
3. The median: $T(F) = F^{-1}(\frac12)$, the value of the [[quantile-function|quantile function]] at $\frac12$ (@def:quantile-function).
4. The correlation: for a law $F$ on $\mathbb{R}^2$ with finite variances, $T(F)$ is the [[correlation]] of the two coordinates.
:::

A parameter that is not a function of $F$ cannot be estimated from i.i.d. data, because the data carry no other information. So the definition covers every parameter of an i.i.d. model.

## The plug-in estimate

::: definition def:boot-plug-in (Plug-in estimate)
The **plug-in principle** estimates $\theta = T(F)$ by $\hat\theta = T(F_n)$, the same functional applied to the empirical distribution function. The number $T(F_n)$ is the plug-in estimate of $\theta$.
:::

For the mean, $T(F_n) = \sum_i x_i \cdot \frac1n = \bar x$. For the variance, the mean of $F_n$ is $\bar x$, so
$$ T(F_n) = \frac1n \sum_{i=1}^n (x_i - \bar x)^2 = \hat\sigma_n^2 , $$
the variance with the divisor $n$ of @def:desc-sample-variance. For the median, $F_n^{-1}(\frac12)$ is the [[sample-quantile|sample quantile]] of order $\frac12$, which is $x_{(m)}$ when $n = 2m$ or $n = 2m - 1$ (@prop:desc-ecdf-quantile). For the correlation, the empirical law of the pairs gives the sample correlation $r$.

::: example ex:boot-sleep-plug-in (The sleep data)
For the sleep data, the plug-in mean is $\bar x = 1.58$ and the plug-in variance is $\hat\sigma^2 = 1.3616$. The sample variance is $s^2 = \frac{10}{9} \cdot 1.3616 = 1.5129$, so $s = 1.230$. The plug-in median is $x_{(5)} = 1.3$, and here the usual median $\frac12(x_{(5)} + x_{(6)})$ is also 1.3, because $x_{(5)} = x_{(6)} = 1.3$.
:::

The usual sample median of an even sample is the mean of the two middle values. It is not exactly a plug-in estimate, but it differs from $x_{(m)}$ by at most the gap between two neighbouring order statistics, which is small for large $n$. The bootstrap does not need the plug-in form: it works with any statistic $\hat\theta = s(x_1, \dots, x_n)$. The plug-in form helps to see why it works.

## The bias of a plug-in estimate

A plug-in estimate is often biased. The simplest case is the variance.

::: proposition prop:boot-plug-in-variance (The plug-in variance)
Let $X_1, \dots, X_n$ be i.i.d. with the variance $\sigma^2$, and let $\hat\sigma_n^2 = T(F_n)$ be the plug-in variance. Then
$$ E\, \hat\sigma_n^2 = \frac{n-1}{n} \sigma^2 , \qquad b(\sigma^2) = -\frac{\sigma^2}{n} . $$
The plug-in estimate of the variance $\frac{\sigma^2}{n}$ of $\bar X_n$ is $\frac{\hat\sigma_n^2}{n}$.
:::

::: proof
By @def:desc-sample-variance, $\hat\sigma_n^2 = \frac{n-1}{n} S_n^2$, and $E\, S_n^2 = \sigma^2$ (Chapter 3). So $E\, \hat\sigma_n^2 = \frac{n-1}{n} \sigma^2$, and the bias of @def:pest-bias is $\frac{n-1}{n}\sigma^2 - \sigma^2 = -\frac{\sigma^2}{n}$. The variance of $\bar X_n$ is the functional $F \mapsto \frac1n \operatorname{Var}_F(X)$, and its plug-in value is $\frac1n \hat\sigma_n^2$.
:::

The bias is of order $\frac1n$, and the standard error of $\hat\sigma_n^2$ is of order $\frac{1}{\sqrt n}$. So for large $n$ the bias is small compared with the random error. This pattern is common for smooth functionals, and Section 7 uses it to remove the bias.

## Why the plug-in principle works

The Glivenko-Cantelli theorem (@thm:desc-glivenko-cantelli) says that
$$ \sup_x |F_n(x) - F(x)| \to 0 \quad \text{almost surely.} $$
So if $T$ is continuous for the distance $\sup_x |G(x) - H(x)|$ at $F$, then $T(F_n) \to T(F)$ almost surely, and the plug-in estimate is consistent (@def:pest-consistent). The median is such a functional when $F$ is continuous and strictly increasing near its median: then $F_n^{-1}(\frac12) \to F^{-1}(\frac12)$.

::: pitfall pit:boot-plug-in-continuity (The mean is not a continuous functional)
The mean is not continuous for the sup distance. Move the mass $\varepsilon$ of a law to the point $\frac{1}{\varepsilon^2}$: the distribution function moves by at most $\varepsilon$, but the mean moves by about $\frac1\varepsilon$. The plug-in mean $\bar x$ is still consistent, by the strong law of large numbers, but the reason is not the Glivenko-Cantelli theorem. A few large values far out in the tail can move $\bar x$ a long way, and $F_n$ does not see that risk.
:::

The plug-in principle gives an estimate, but not its accuracy. The accuracy is a property of the [[sampling-distribution|sampling distribution]] of $\hat\theta$ (@def:sdist-sampling-distribution), and this law is again a function of $F$. The next section applies the plug-in principle to it.

::: check chk:boot-plug-in
1. Find the plug-in estimate of $P(X > 1.5)$ for the sleep data.
2. For the data 1, 2, 6, find the plug-in variance and the sample variance.
3. Is the plug-in estimate of $E X^2$ unbiased? Is the plug-in estimate of $(E X)^2$ unbiased?
:::
