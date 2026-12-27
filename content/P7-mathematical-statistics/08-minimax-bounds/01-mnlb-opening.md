---
title: The price of a half
---

Take $n$ independent values from the law $N(0, 1)$. The error of the sample mean is $E (\bar X - 0)^2 = \frac1n$. So half the error costs twice the data.

Now suppose that we do not know that the law is normal, and we want its density $f$. The [[kernel-density-estimate|kernel estimate]] $\hat f_h$ of P2 (@def:desc-kde) puts a small bump of the width $h$ at each observation. We measure its error by the mean integrated squared error $E \int (\hat f_h - f)^2 \, dx$. For the normal kernel and normal data this number has a formula:
$$ \frac{1}{2 \sqrt\pi} \Big( \frac{1}{nh} + \frac{1 - \frac1n}{\sqrt{1 + h^2}} - \frac{2 \sqrt 2}{\sqrt{2 + h^2}} + 1 \Big) . $$ {#eq:mnlb-normal-mise}
It follows from the integrals of products of normal densities (@chk:mnlb-opening). The table takes the $h$ with the least error. The last column gives the number of observations that reach half of it.

| $n$ | Error of the mean | Best $h$ | Error for the density | Data for half of it |
| --- | --- | --- | --- | --- |
| $100$ | $0.01$ | $0.445$ | $0.00541$ | $267$ |
| $1000$ | $0.001$ | $0.272$ | $0.00103$ | $2527$ |
| $10000$ | $0.0001$ | $0.170$ | $0.000181$ | $24599$ |

For the density, half the error costs about $2.5$ times the data. The factor falls slowly to the limit $2^{5/4} = 2.38$, because the error has the order $n^{-4/5}$ (@fig:mnlb-price).

## The method or the problem?

Perhaps a cleverer method has an error of the order $\frac1n$. To decide this we need a statement about all methods, and its first idea is short. Suppose that two densities differ at a point $x_0$ by $2s$, but that no test can tell them apart from $n$ observations. Then no estimate of the value at $x_0$ can be near the true value under both. An estimate with a small error would be such a test.

So a bound for all tests, as in Section 4.9, gives a bound for all estimates. The answer will be that the exponent $\frac45$ belongs to the problem: over a class of densities with one bound for the second derivative, no method has a better one.

::: check chk:mnlb-opening
1. Let $\varphi_a$ be the density of $N(0, a)$. Use $\int \varphi_a \varphi_b \, dx = \frac{1}{\sqrt{2\pi (a + b)}}$ to find $\int E \hat f_h \cdot f \, dx$ for normal data and the normal kernel. Which term of @eq:mnlb-normal-mise is it?
2. An error has the order $n^{-r}$. By which factor must $n$ grow for half the error?
3. Why does the best bandwidth fall when $n$ grows?
:::
