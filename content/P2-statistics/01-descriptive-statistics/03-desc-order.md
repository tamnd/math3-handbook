---
title: Order statistics and quantiles
---

The median, the trimmed mean, the quartiles and the MAD all start from the sorted data. This section sorts the sample itself, finds the law of each sorted value, and defines the sample quantiles that the box plot and the quantile plots use.

## The sorted sample

::: definition def:desc-order-statistics (Order statistics)
Let $X_1, \ldots, X_n$ be a sample. For each outcome $\omega$, sort the numbers $X_1(\omega), \ldots, X_n(\omega)$ in increasing order, with repeated values kept, and let $X_{(k)}(\omega)$ be the $k$-th of them. The random variables $X_{(1)} \le X_{(2)} \le \cdots \le X_{(n)}$ are the **order statistics** of the sample.
:::

The first one is the minimum and the last one is the maximum: $X_{(1)} = \min_i X_i$ and $X_{(n)} = \max_i X_i$. Each $X_{(k)}$ is a random variable, because the event $\{X_{(k)} \le x\}$ is "at least $k$ of the $X_i$ are at most $x$", a finite union of intersections of the events $\{X_i \le x\}$ and their complements. The same description gives the law of $X_{(k)}$.

::: proposition prop:desc-order-statistic-cdf (The law of an order statistic)
Let $X_1, \ldots, X_n$ be an i.i.d. sample from $F$, and $1 \le k \le n$. For every real $x$,
$$ \mathbb{P}(X_{(k)} \le x) = \sum_{j = k}^{n} \binom{n}{j} F(x)^j \bigl(1 - F(x)\bigr)^{n - j} . $$
In particular the maximum has the distribution function $F(x)^n$, and the minimum has the distribution function $1 - (1 - F(x))^n$.
:::

::: proof
Fix $x$ and let $N(x) = \sum_{i=1}^n \mathbf{1}\{X_i \le x\}$ be the number of sample values at most $x$. The indicators are independent, by @def:independent-random-variables, and each is 1 with the probability $F(x)$. So $N(x)$ has the [[binomial-distribution|binomial law]] with the parameters $n$ and $F(x)$. The $k$-th smallest value is at most $x$ if and only if at least $k$ values are at most $x$. So $\mathbb{P}(X_{(k)} \le x) = \mathbb{P}(N(x) \ge k)$, which is the sum. For $k = n$ the sum has one term, $F(x)^n$. For $k = 1$ it is $1 - \mathbb{P}(N(x) = 0) = 1 - (1 - F(x))^n$.
:::

If $F$ has a density $f$, the sum can be differentiated in $x$. The terms telescope, as in an exercise of P1 Chapter 6, and the density of $X_{(k)}$ is
$$ f_{(k)}(x) = n \binom{n - 1}{k - 1} F(x)^{k - 1} \bigl(1 - F(x)\bigr)^{n - k} f(x) . $$
The formula has a direct reading. One of the $n$ values falls near $x$, which gives the factor $n f(x)$. Of the other $n - 1$ values, $k - 1$ fall below $x$ and $n - k$ fall above it. For the uniform law on $(0, 1)$, $F(x) = x$ and $U_{(k)}$ has the beta law $\operatorname{Beta}(k, n + 1 - k)$, with the mean $\frac{k}{n + 1}$. @fig:desc-order-stats shows these densities for $n = 10$.

::: figure fig:desc-order-stats {fig=p2-desc-order-stats width=1}
The densities of the order statistics $U_{(1)}, U_{(3)}, U_{(5)}, U_{(8)}$ and $U_{(10)}$ of 10 independent uniform values on $(0, 1)$. The density of $U_{(k)}$ is that of $\operatorname{Beta}(k, 11 - k)$, with its mean $\frac{k}{11}$ marked on the axis. The extremes pile up near the ends.
:::

The uniform case gives every continuous case. If $F$ is continuous, then $F(X_1), \ldots, F(X_n)$ are independent and uniform on $(0, 1)$. This is part 2 of the inverse transform of P1, @thm:inverse-transform. The map $F$ does not decrease, so it keeps the order, and $F(X_{(k)})$ has the law of $U_{(k)}$. So on average $X_{(k)}$ sits at the place where $F$ is $\frac{k}{n + 1}$. Section 7 uses this to plot the sorted data against quantiles of a model.

::: example ex:desc-median-of-five (The median of five values)
Let $X_1, \ldots, X_5$ be i.i.d. from a continuous $F$ with the median $m$, so that $F(m) = \frac12$. Here $N(m)$ is binomial with $n = 5$ and $p = \frac12$. The sample median $X_{(3)}$ is above $m$ when $N(m) \le 2$, which has the probability $\frac{1 + 5 + 10}{32} = \frac12$. The true median lies outside $[X_{(1)}, X_{(5)}]$ when $N(m) = 0$ or $N(m) = 5$, with the probability $\frac{2}{32}$. So $[X_{(1)}, X_{(5)}]$ holds $m$ with the probability $\frac{15}{16}$, whatever $F$ is. Chapter 8 builds intervals for the median in this way.
:::

## Sample quantiles

A quantile of $F$ of order $p$ is a point with the share $p$ of the law at or below it. The quantile function of P1 picks the smallest such point, $F^{-1}(p) = \inf\{x : F(x) \ge p\}$. The same rule, applied to the data, gives the first convention for a quantile of the data.

::: definition def:desc-sample-quantile (Sample quantile)
Let $0 < p \le 1$. The **sample quantile** of order $p$ is $X_{(k)}$ with $k = \lceil np \rceil$: the smallest sample value with at least the share $p$ of the sample at or below it.
:::

For $n = 100$ the sample quantile of order $0.25$ is $X_{(25)}$, and the sample quantile of order $0.5$ is $X_{(50)}$. The second answer is not the median of the data, which is $\frac12 (X_{(50)} + X_{(51)})$. The two differ because with an even $n$ every point of $[X_{(50)}, X_{(51)}]$ splits the data in half, and the two rules pick different points. Section 4 shows that the definition is the quantile function of the empirical distribution function.

Programs for statistics use other conventions, which interpolate between order statistics. Rob Hyndman and Yanan Fan counted nine in use [@hyndman1996]. A common one puts $x_{(k)}$ at the order $\frac{k - 1}{n - 1}$ and joins these points by straight lines:

```go file=examples/P2/describe/describe.go region=linear
h := float64(n-1) * p // the place, counted from 0
k := int(math.Floor(h))
if k >= n-1 {
    return sorted[n-1]
}
return sorted[k] + (h-float64(k))*(sorted[k+1]-sorted[k])
```

The school rule of S13, the median of each half, is a third convention for the quartiles. @fig:desc-quantile-conventions compares the first two on a small sample, and the table compares all three on the values $1, 2, \ldots, 100$.

| | order $0.25$ | order $0.5$ | order $0.75$ |
| --- | --- | --- | --- |
| $X_{(\lceil np \rceil)}$ | 25 | 50 | 75 |
| linear | 25.75 | 50.5 | 75.25 |
| school (halves) | 25.5 | 50.5 | 75.5 |

::: figure fig:desc-quantile-conventions {fig=p2-desc-quantile-conventions width=1}
Two sample quantile functions of the data 1, 2, 4, 7, 11. The step function is $p \mapsto x_{(\lceil 5p \rceil)}$, continuous from the left, with a jump at each multiple of $\frac15$. The broken line joins the points $(\frac{k-1}{4}, x_{(k)})$. For $p = \frac12$ both give 4; for $p = 0.3$ the step function gives 2 and the broken line gives 2.4.
:::

The conventions differ by at most about one gap between neighbouring order statistics. When $n$ is large and $F$ has a positive density near the quantile, that gap is of the order $\frac1n$. The error of any of them as an estimate of $F^{-1}(p)$ is of the order $\frac{1}{\sqrt n}$. So the choice matters for small samples, and for comparing the output of two programs.

::: pitfall pit:desc-quantile-convention (Two programs, two quartiles)
For the sleep data, the school rule gives $Q_1 = 1.0$ and $Q_3 = 1.8$. The linear rule of the package gives 1.05 and 1.7, and $\lceil np \rceil$ gives 1.0 and 1.8. Before you compare quartiles from two sources, check that they use the same convention.
:::

## The box plot

The five-number summary of S13 lists $x_{(1)}$, $Q_1$, the median, $Q_3$ and $x_{(n)}$. John Tukey drew it as the box plot [@tukey1977]. The box runs from $Q_1$ to $Q_3$, and a line inside it marks the median. The fences lie $1.5 (Q_3 - Q_1)$ below $Q_1$ and above $Q_3$. The whiskers reach the most extreme values inside the fences, and each value outside them is drawn as a point.

For the sleep data the box runs from 1.0 to 1.8, and the fences are at $1.0 - 1.2 = -0.2$ and $1.8 + 1.2 = 3.0$. The value 4.6 lies outside, so the box plot of @fig:desc-opening draws it as a point. For normal data the fences sit at $\pm 2.70$ standard deviations from the mean, and a value outside them has the probability $0.007$. So a point outside the fences says "look at this value again". It does not prove that the value is an error.

::: check chk:desc-order
1. Let $X_1, X_2, X_3$ be i.i.d. and uniform on $(0, 1)$. Find $\mathbb{P}(X_{(3)} \le \frac12)$ and $\mathbb{P}(X_{(2)} \le \frac12)$.
2. Find the sample quantiles of order $0.2$ and $0.9$ of the data 5, 1, 4, 2, 3 by the definition, and by the linear rule.
3. Find the five-number summary and the fences of the data 2, 3, 3, 4, 5, 6, 30. Which values lie outside the fences?
:::
