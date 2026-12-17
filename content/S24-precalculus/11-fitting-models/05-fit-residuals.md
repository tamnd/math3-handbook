---
title: "How good is a fit?"
---

Real data never lie exactly on a curve. After we choose a model, we ask how well it fits, and whether we may use it outside the data.

## Residuals

::: definition def:fit-residual (Residual)
Let $y = f(x)$ be a model, and let $(x_i, y_i)$ be a point of the data. The *residual* of the point is the measured value minus the value of the model:
$$ r_i = y_i - f(x_i). $$
:::

For a [[trend-line|trend line]] this is the error of a point from S14. The residual is positive when the point lies above the graph of the model, and negative when it lies below. A plot of the residuals $r_i$ against the $x_i$ is called a residual plot. It shows what the model misses, on a scale large enough to see it.

A good model leaves residuals that are small and have no pattern: their signs mix, and they look like noise. A pattern in the residuals means that the model has the wrong shape.

## A line by hand

::: example ex:fit-line-stopping (A line through the stopping distances)
Suppose that we did not notice the curve in the stopping distances of @ex:fit-stopping and fitted a line by the method of two groups, @prop:trd-groups. The left half has the point of the means $\left(40, \frac{64}{3}\right)$, and the right half has $\left(100, \frac{244}{3}\right)$. The line through them has the slope $\frac{180/3}{60} = 1$, so it is
$$ d = v - \tfrac{56}{3}. $$
It passes through the point of the means $\left(70, \frac{154}{3}\right)$ of all six points, so by @prop:trd-means its residuals add up to 0. They are
$$ \tfrac{20}{3}, \quad -\tfrac{4}{3}, \quad -\tfrac{16}{3}, \quad -\tfrac{16}{3}, \quad -\tfrac{4}{3}, \quad \tfrac{20}{3}. $$
They are not small, and they have a clear shape: positive at the ends and negative in the middle.
:::

@fig:fit-residuals shows the line and its residual plot. The U in the residuals is the curve that the line missed.

::: figure fig:fit-residuals {fig=s24-fit-residuals width=0.9}
(a) The line of two groups through the stopping distances, with a vertical segment from each point to the line. (b) The residual plot. The residuals form a U, so the data bend away from the line.
:::

The U is no accident. When the data lie on a parabola, the residuals of every line lie on a parabola too.

::: proposition prop:fit-u-shape (A line through a parabola)
Let the data lie on the parabola $y = ax^2 + bx + c$ with $a > 0$, and let $y = mx + k$ be any line. Then the residuals are the values of the quadratic function $r(x) = ax^2 + (b - m)x + (c - k)$. Their signs change at most twice along the table. If they change twice, the residuals are positive at both ends and negative in the middle.
:::

::: proof
The residual at $x_i$ is $ax_i^2 + bx_i + c - (mx_i + k) = r(x_i)$. The quadratic $r$ has at most two zeros. Between two neighbouring zeros, and outside them, $r$ keeps its sign, since it is a continuous function. So as $x_i$ grows, the sign of $r(x_i)$ changes at most twice. Since $a > 0$, the value $r(x)$ is positive for every $x$ far enough to the left or to the right. So if there are two changes of sign, the signs are $+, -, +$.
:::

So a residual plot shaped like a U, or like an upside-down U when $a < 0$, says: try a quadratic model, or an exponential one. Plot the data again in the way of @sec:fit-ratios or @sec:fit-power-laws and see whether it straightens.

## Residuals on a log scale

In the plot of $\log(T - 20)$ for the coffee of @ex:fit-cooling, the residuals are at most $0.003$ in size, and their signs mix. On a log scale a residual has a meaning of its own.

::: proposition prop:fit-log-residual (A log residual is a factor)
Let a model give $\log y \approx \ell(x)$, and let a point have the residual $\rho = \log y_i - \ell(x_i)$. Then
$$ y_i = 10^{\rho} \cdot 10^{\ell(x_i)}. $$
So the measured value is $10^{\rho}$ times the value of the model. A residual of $0.01$ means a value about $2.3$ per cent above the model, and a residual of $-0.01$ means about $2.3$ per cent below.
:::

::: proof
$y_i = 10^{\log y_i} = 10^{\ell(x_i) + \rho} = 10^{\rho} \cdot 10^{\ell(x_i)}$ by the laws of exponents. And $10^{0.01} \approx 1.023$, while $10^{-0.01} \approx 0.977$.
:::

So on a semi-log or log-log plot, equal residuals mean equal percentages, not equal amounts.

## Extrapolation

Using a model inside the range of the data is called interpolation. Using it outside that range is extrapolation, and it is a risk. The data say nothing about what happens outside their range.

The exponential model $P = 3.929 \cdot 1.346^n$ of @ex:fit-census fits the censuses from 1790 to 1860 within 2 per cent. For later years it gives:

| Year | 1870 | 1900 | 1950 | 2000 |
|---|---|---|---|---|
| Model, in millions | 42.3 | 103.2 | 456 | 2015 |
| Census, in millions | 38.6 | 76.2 | 151.3 | 281.4 |

@fig:fit-extrapolate shows how the model and the census part. The Civil War of 1861 to 1865 slowed the growth, and later the birth rate fell. The growth by 35 per cent a decade did not last.

::: figure fig:fit-extrapolate {fig=s24-fit-extrapolate width=0.85}
The exponential model fitted to the censuses from 1790 to 1860 (filled dots) and the censuses from 1870 to 1950 (hollow dots). Outside the range of the data the model runs away from the counts.
:::

::: pitfall pit:fit-extrapolate (A good fit is not a law)
A model that fits its data well may still fail outside them. Before you extrapolate, ask whether a law stands behind the model. The census model had no law behind it, only a habit of growth, and it failed within 40 years. Kepler's law $T = a^{3/2}$ was found from six planets, yet it gives $84.06$ years for Uranus, measured at $84.01$, and $164.9$ years for Neptune, measured at $164.8$. Newton later explained it by gravity. A law found from data earns trust when it keeps working on new data.
:::

## The method of least squares

Two people who fit a line by eye draw two different lines. To agree, we need a rule that says which line is best. The rule in use since about 1800 is to make the sum of the squares of the residuals,
$$ S = r_1^2 + r_2^2 + \dots + r_n^2, $$
as small as possible. Adrien-Marie Legendre published this method of least squares in 1805 [@legendre1805], and Carl Friedrich Gauss published it in 1809 in a book on the orbits of planets [@gauss1809]. The squares make every residual count as positive, and they punish large misses more than small ones. The simplest case already shows how the method works.

::: proposition prop:fit-mean-best (The mean is the best constant)
Let $y_1, \dots, y_n$ be numbers with the [[mean|mean]] $q$. For a number $c$, let
$$ S(c) = (y_1 - c)^2 + (y_2 - c)^2 + \dots + (y_n - c)^2. $$
Then $S(c) = S(q) + n(q - c)^2$. So $S(c)$ is smallest at $c = q$, and only there.
:::

::: proof
Write $y_i - c = (y_i - q) + (q - c)$. Squaring gives
$$ (y_i - c)^2 = (y_i - q)^2 + 2(q - c)(y_i - q) + (q - c)^2. $$
Add these over $i = 1, \dots, n$. The first terms give $S(q)$, and the last terms give $n(q - c)^2$. The middle terms give $2(q - c)\left((y_1 + \dots + y_n) - nq\right) = 0$, since $y_1 + \dots + y_n = nq$. So $S(c) = S(q) + n(q - c)^2$. The last term is at least 0, and it is 0 only when $c = q$.
:::

::: corollary cor:fit-through-mean (The best line passes through the point of the means)
Let $(x_1, y_1), \dots, (x_n, y_n)$ be points with the point of the means $(p, q)$, and fix a slope $m$. Among the lines $y = mx + k$ with this slope, the sum of the squares of the residuals is smallest for the line through $(p, q)$.
:::

::: proof
The residuals of the line are $z_i - k$ with $z_i = y_i - mx_i$. The numbers $z_i$ have the mean $q - mp$. By @prop:fit-mean-best the sum of the squares of $z_i - k$ is smallest at $k = q - mp$, that is, when $q = mp + k$ and the line passes through $(p, q)$.
:::

So the best line passes through the point of the means, as the line of two groups does. The remaining task is to choose the slope. Statistics books find it by the same kind of algebra. For the stopping distances the best slope is 1, as for the line of two groups, and even the best line leaves a U.

::: check chk:fit-residuals
1. The model is $y = 2x + 1$, and the data are $(1, 3.4)$, $(2, 4.8)$ and $(3, 7.3)$. Find the residuals.
2. The residuals of a line, in order of $x$, have the signs $+, +, -, -, -, +, +$. What does this tell you, and what would you try next?
3. On a semi-log plot a point has the residual $-0.02$. By about what percentage does the measured value fall short of the model?
4. Find the number $c$ that makes $(2 - c)^2 + (5 - c)^2 + (8 - c)^2 + (9 - c)^2$ as small as possible, and the smallest value.
:::
