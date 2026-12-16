---
title: Quantile-quantile plots
---

Many methods of this book assume that the data come from a normal law. S22 checked this with the normal percentile plot. This section explains why that plot works, and uses the same idea to compare data with any law and two samples with each other.

## The idea

Let the data be an i.i.d. sample from a continuous $F$. By Section 3, $F(X_{(k)})$ has the law $\operatorname{Beta}(k, n + 1 - k)$, with the mean $\frac{k}{n + 1}$ and the standard deviation at most $\frac{1}{2\sqrt{n + 2}}$. So $F(x_{(k)})$ is close to $\frac{k}{n+1}$, and $x_{(k)}$ is close to the quantile $F^{-1}(\frac{k}{n+1})$. If we plot the sorted data against these quantiles, the points lie near the line $y = x$.

We rarely know $F$, but we often know its shape. A location-scale family is the set of laws of $\mu + \sigma Z$, where $Z$ has a fixed distribution function $G$, $\mu$ is real and $\sigma > 0$. The normal laws form one family, with $G = \Phi$. If $F(x) = G(\frac{x - \mu}{\sigma})$, then $F^{-1}(p) = \mu + \sigma G^{-1}(p)$. So the points $(G^{-1}(p_k), x_{(k)})$ lie near the line $y = \mu + \sigma x$, whatever $\mu$ and $\sigma$ are. The plot tests the shape without estimating the parameters first.

The plotting positions $p_k$ are numbers close to $\frac{k}{n+1}$. Programs use $\frac{k}{n+1}$, $\frac{k - 1/2}{n}$ and other values, and for $n \ge 20$ the choice changes little. We use $p_k = \frac{k - 1/2}{n}$.

A **quantile-quantile plot** of the data against the law $G$ is the set of points $(G^{-1}(p_k), x_{(k)})$ for $k = 1, \ldots, n$. With $G = \Phi$ it is the normal percentile plot of S22.

The line to compare with should not depend on the values that we want to judge. A good choice passes through the quartiles: it joins the points $(G^{-1}(\frac14), Q_1)$ and $(G^{-1}(\frac34), Q_3)$. For the normal law, its slope is $\frac{Q_3 - Q_1}{1.349}$, a resistant estimate of $\sigma$.

## Reading the shapes

@fig:desc-qq shows three normal quantile-quantile plots. The shape of the cloud tells how $F$ differs from the normal family.

::: figure fig:desc-qq {fig=p2-desc-qq width=1}
Normal quantile-quantile plots, with the line through the quartiles. (a) 50 simulated normal values: the points follow the line, and the ends wander off it a little. (b) 50 simulated waiting times with the rate 1: the points bend upward, a right-skewed law. (c) The sleep data: nine points near the line, and 4.6 far above it.
:::

- Points along a straight line: the law is in the family. The intercept estimates $\mu$, and the slope estimates $\sigma$.
- A curve that bends upward, convex, with the upper end above the line: the law is skewed to the right, as a waiting time is. A curve that bends downward is skewed to the left.
- An S shape, with the left end below the line and the right end above it: the tails are heavier than normal, as for the $t$ laws of Chapter 2. The reverse S means lighter tails, as for a uniform law.
- One or two points far off the line at an end: values far out, which may be errors or a sign of a heavy tail.

The ends of the plot wander even for normal data, since the extreme order statistics have the largest spread. For the sleep data with $n = 10$, the lowest point at 0.0 and the highest at 4.6 both lie off the line. The low point is within the usual wander. The high point is 2.2 hours above the line, almost four times the resistant estimate 0.593 of $\sigma$. A plot of ten points cannot prove that a law is normal. It can show that a value deserves a second look.

::: example ex:desc-qq-sleep (The sleep plot)
For $n = 10$ the positions $p_k = \frac{k - 1/2}{10}$ are $0.05, 0.15, \ldots, 0.95$, and the normal quantiles are $\pm 0.126$, $\pm 0.385$, $\pm 0.674$, $\pm 1.036$ and $\pm 1.645$. The sorted data are plotted against them. With the school quartiles 1.0 and 1.8, the line through the quartiles has the slope $\frac{0.8}{1.349} = 0.593$ and passes through $(0, 1.4)$. At $1.645$ the line gives $1.4 + 0.593 \cdot 1.645 = 2.38$, and the data give 4.6.
:::

## Two samples

The same idea compares two samples. Let $x_1, \ldots, x_n$ and $y_1, \ldots, y_n$ have the same size. Plot the points $(x_{(k)}, y_{(k)})$. If the two laws are equal, the points lie near $y = x$. If the second law is the first one shifted by $b$, they lie near $y = x + b$. If it is the first one stretched by $c$ around a centre $m$, they lie near $y = m + c(x - m)$. For samples of different sizes, the plot uses the sample quantiles of the larger sample at the positions of the smaller one.

This plot uses only the order statistics of each sample, not the pairing. For the sleep data the two columns come from the same ten patients. The plot of the sorted columns ignores that, and Section 8 uses the pairs.

::: pitfall pit:desc-qq-axes (Which axis has the data)
S22 puts the data on the vertical axis, as here, but some books and programs put them on the horizontal axis and the normal quantiles on the vertical axis. Then a right skew bends the curve downward instead of upward, and the slope of the line estimates $\frac{1}{\sigma}$. Read the labels of the axes before you read the shape.
:::

::: check chk:desc-qq
1. Data have a normal quantile-quantile plot along the line $y = 3 + 2x$. Estimate the mean and the standard deviation of the law.
2. The data are the squares $z^2$ of 100 normal values. What shape do you expect in the normal plot?
3. Find the plotting positions and the normal quantiles for $n = 4$, with $p_k = \frac{k - 1/2}{n}$.
:::
