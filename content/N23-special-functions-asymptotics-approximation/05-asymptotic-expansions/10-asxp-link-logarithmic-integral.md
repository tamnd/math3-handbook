---
title: "Link: the logarithmic integral"
---

This section writes the logarithmic integral of T1 with the function $S$ of this chapter. It explains the size of its divergent expansion.

## The logarithmic integral {#sec:asxp-link-li link=T1}

The prime number theorem (@rem:cheb-pnt) says that the number $\pi(x)$ of primes up to $x$ is asymptotic to $\frac{x}{\ln x}$. It is also asymptotic to $\operatorname{li}(x) = \int_2^x \frac{dt}{\ln t}$, because the quotient of the two functions tends to 1. But they are not equally good, and an asymptotic expansion says why. T3 proves by parts, in @prop:anpt-li-expansion, that
$$ \operatorname{li}(x) \sim \frac{x}{\ln x} \sum_{n=0}^{\infty} \frac{n!}{(\ln x)^n} \qquad (x \to \infty) . $$ {#eq:asxp-li}

This is Euler's series again, now with positive terms. Let $x > 1$ and $L = \ln x$. We take the integral from 0 instead of 2, with a principal value at $t = 1$: we leave out $(1 - \varepsilon, 1 + \varepsilon)$ and let $\varepsilon \to 0$. This adds the constant $\int_0^2 \frac{dt}{\ln t} = 1.0451637801$. With $t = x e^{-s}$ we get
$$ \operatorname{li}(x) + 1.0451637801 = \int_0^\infty \frac{x e^{-s}}{L - s} \, ds = \frac xL \int_0^\infty \frac{e^{-s}}{1 - s/L} \, ds , $$
again with principal values. This is the integral for $S$ at the point $-\frac1L$ on the cut. The principal value is the mean of the integrals over the two paths of @fig:asxp-jump, because the two small half circles around the pole cancel. So
$$ \operatorname{li}(x) + 1.0451637801 = \frac xL \cdot \frac{S_+(-\frac1L) + S_-(-\frac1L)}{2} . $$ {#eq:asxp-li-integral}
The point $-\frac1L$ lies on the Stokes line. All terms have the same sign, and the function is the mean of the two limits. @prop:asxp-euler-jump with $\delta = \frac\pi2$ covers both limits and gives @eq:asxp-li once more.

Where do we stop? The first omitted term $n! \, L^{-n}$ is smallest for $n = \lfloor L \rfloor$. By the proof of @prop:asxp-euler-error it is then at most $e \sqrt L \, e^{-L}$. With the factor $\frac xL = \frac{e^L}{L}$ it becomes at most $\frac{e}{\sqrt L}$. So the terms of the sum for $\operatorname{li}(x)$ go down to a size below 1 when $x$ is large, and then they grow again.

For $x = 10^6$ we have $L = 13.8155$ and $\operatorname{li}(x) = 78626.504$.

| Terms | Sum | Sum minus $\operatorname{li}(10^6)$ |
| --- | --- | --- |
| $1$ | $72382.4$ | $-6244.1$ |
| $2$ | $77621.6$ | $-1004.9$ |
| $3$ | $78380.1$ | $-246.4$ |
| $6$ | $78609.7$ | $-16.8$ |
| $13$ | $78627.2$ | $0.7$ |
| $14$ | $78627.9$ | $1.4$ |

The smallest term is the 14th one. The value that belongs to the series is $\operatorname{li}(x) + 1.045 = 78627.549$. The sums with 13 and with 14 terms lie on the two sides of it, and both errors are less than $0.4$. The true number of primes is $\pi(10^6) = 78498$. So here $\frac{x}{\ln x}$ is too small by 6116, and $\operatorname{li}(x)$ is too large by only 129. The first term of the expansion loses the whole sum $\frac{1!}{L} + \frac{2!}{L^2} + \cdots$, and $\frac1L$ decreases slowly. Even at $x = 10^{12}$ the second term is $3.6$ percent of the first.

::: check chk:asxp-link-li
1. Which $n$ gives the smallest term of @eq:asxp-li at $x = 10^{12}$, and what bound for this term follows from $\frac{e}{\sqrt L}$?
2. Why can a sum of the series @eq:asxp-li not decide between $\int_0^x$ and $\int_2^x$?
:::
