---
title: Exponential sums
---

Walk in the plane with steps of length 1. Step number $n$ goes in the direction of the angle $2\pi x_n$, for a sequence $x_1, x_2, \dots$ of real numbers. After $N$ steps you stand at the point $\sum_{n \le N} e(x_n)$, where $e(x) = e^{2\pi i x}$. @fig:anex-opening shows three such walks with 1000 steps. All three use the same number $\alpha = \frac{\sqrt 5 - 1}{2}$.

::: figure fig:anex-opening {fig=t3-anex-opening width=0.98}
The partial sums of $e(n\alpha)$, $e(n^2\alpha)$ and $e(p\alpha)$ for the first 1000 integers $n$ and the first 1000 primes $p$. The black dot is the start, and the hollow dot is the end. The scale is not the same: the bar has length 1 on the left and length 10 in the other two.
:::

The first walk never leaves a circle of radius less than 1. The other two look like walks with random steps: after 1000 steps the second one is 32.8 away from its start, and $\sqrt{1000} = 31.6$. But nothing here is random, and we want to prove that the walk stays near its start.

Many errors in number theory are sums of this kind: the error in Dirichlet's divisor problem, the size of $\zeta(\frac12 + it)$, and the way in which the numbers $p\alpha$ are spread modulo 1. The trivial bound for $N$ terms is $N$, and every improvement of it gives a theorem.

## Goals

After this chapter you can:

- bound sums with Weyl's differencing and with van der Corput's derivative tests;
- prove $\zeta(\frac12 + it) = O(t^{1/6} \log t)$, Littlewood's region without zeros, and the exponent $\frac13$ in the divisor and circle problems;
- bound sums over the primes with Vaughan's identity, and prove that $p\alpha$ is uniformly distributed modulo 1 for irrational $\alpha$;
- bound a Kloosterman sum and an incomplete sum;
- compute such sums with a million terms.

## Prerequisites

From Chapters 1, 2 and 6 we use partial summation (@thm:ands-partial-summation), a finite sum for $\zeta(s)$ (@lem:anzf-approximation) and @thm:anzr-general-region. Section 9.7 uses the theorem of Siegel and Walfisz from Chapter 8. From T1 come the convolution of arithmetic functions (@def:arf-convolution), Chebyshev's bounds (@thm:cheb-bounds) and convergents (@thm:cfr-error).

We write $\lVert x \rVert$ for the distance from the real number $x$ to the nearest integer. So $0 \le \lVert x \rVert \le \frac12$, $\lVert -x \rVert = \lVert x \rVert$ and $\lVert x + y \rVert \le \lVert x \rVert + \lVert y \rVert$.
