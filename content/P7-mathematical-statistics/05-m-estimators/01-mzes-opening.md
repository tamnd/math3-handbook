---
title: Newcomb's light
---

In 1882 Simon Newcomb measured the speed of light. He sent light to a mirror and back, on a path of about $7.4$ km, and he recorded the time $66$ times [@newcomb1891]. A value $x$ in the table below stands for the time $24.8 + \frac{x}{1000}$ millionths of a second. The values are those of Table 5 of a paper by Stephen Stigler [@stigler1977], in the copy of the R package MASS:

| Value | $-44$ | $-2$ | 16 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Times | 1 | 1 | 2 | 1 | 1 | 2 | 2 | 3 | 5 | 5 | 5 | 6 |

| Value | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 36 | 37 | 39 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Times | 7 | 5 | 3 | 2 | 5 | 2 | 1 | 4 | 1 | 1 | 1 |

Two values, $-44$ and $-2$, lie far below the others (@fig:mzes-newcomb). What is a good estimate of the center? The mean of all values is $26.21$, the median is $27$, and the mean without the two low values is $27.75$. The usual standard error of the mean is $1.32$, and without the two values it is $0.64$. So two of $66$ values double the error that we report.

Each of the three estimates solves an equation in the unknown center $\theta$:

- the mean solves $\sum_i (x_i - \theta) = 0$;
- the median solves $\sum_i \operatorname{sgn}(x_i - \theta) = 0$, in the sense that the sum changes its sign at $\theta = 27$;
- the third estimate solves $\sum_i w_i (x_i - \theta) = 0$ with the weight $w_i = 0$ for the two low values and $1$ for the others.

The equations differ in the influence that they give to one value. In the first equation the term of $-44$ is about $-70$, and the term of a usual value is about $5$. In the second one every term is $-1$ or $1$. The third equation looks at the data first and then decides by hand.

This leads to three questions. When does the solution of such an equation converge to the right value? What is the law of its error? And which equation is good if a share of the data is wrong? The answers cover maximum likelihood, least squares, the median and many other estimators at once.

## What we know

For one parameter and a smooth likelihood, P2 proves that a consistent zero of the derivative of the log-likelihood has a normal limit law with the variance $1/I(\theta_0)$ (@thm:mle-asymptotic-normal). It assumes that the model is right and that the logarithm of the density has three derivatives. The median has no such derivatives. For the linear model, P2 finds the variance of the estimate also when the variances of the errors differ, and estimates it with a [[sandwich-estimator|sandwich]] (@prop:nlm-sandwich).

Here we take one step back. We forget that the equation comes from a likelihood, and ask what is true for the zeros of any equation, and for the largest values of any criterion.

::: check chk:mzes-opening
1. Change the value $-44$ to $-440$. What happens to the three estimates?
2. How many values of the table are below $27$, equal to $27$ and above $27$? Compute $\sum_i \operatorname{sgn}(x_i - 27)$.
3. The two standard errors are $s/\sqrt n$ with $s = 10.75$ and $s = 5.08$. Check them.
:::
