---
title: Exponential sums
---

Walk in the plane with steps of length 1. Step number $n$ goes in the direction of the angle $2\pi x_n$, for a sequence $x_1, x_2, \dots$ of real numbers. After $N$ steps you stand at the point $\sum_{n \le N} e(x_n)$, where $e(x) = e^{2\pi i x}$. @fig:anex-opening shows three such walks with 1000 steps. All three use the same number $\alpha = \frac{\sqrt 5 - 1}{2}$.

::: figure fig:anex-opening {fig=t3-anex-opening width=0.98}
The partial sums of $e(n\alpha)$, $e(n^2\alpha)$ and $e(p\alpha)$ for the first 1000 integers $n$ and the first 1000 primes $p$. The scale is not the same in the three pictures: the bar has length 1 on the left and length 10 in the other two.
:::

The first walk never leaves a circle of radius less than 1. The second and the third look like walks with random steps. After 1000 steps the second one is 32.8 away from its start, and $\sqrt{1000} = 31.6$. But nothing here is random. The directions come from one formula, and we want to prove that the walk stays near its start.

Why should we? Many errors in number theory are sums of this kind. The error in Dirichlet's divisor problem is one, and so is the size of $\zeta(\frac12 + it)$. The sum over the primes decides how the numbers $p\alpha$ are spread modulo 1. In each case the bound $N$ for a sum of $N$ terms is free, and every improvement of it gives a theorem.

## Goals

After this chapter you can:

- bound a sum whose phase changes slowly and steadily;
- use Weyl's differencing for polynomials and van der Corput's tests for smooth functions;
- prove $\zeta(\frac12 + it) = O(t^{1/6} \log t)$, Littlewood's region without zeros, and the exponent $\frac13$ in the divisor and circle problems;
- split $\Lambda(n)$ with Vaughan's identity, and bound sums of type I and of type II;
- bound sums over the primes, and prove that $p\alpha$ is uniformly distributed modulo 1 for irrational $\alpha$;
- bound a Kloosterman sum, and pass from a complete sum to a sum over an interval;
- compute such sums with a million terms and know which digits are right.

## Prerequisites

Chapter 1 gives partial summation (@thm:ands-partial-summation) and the hyperbola method (@lem:ands-hyperbola). Chapter 2 gives $\zeta(s)$ as a finite sum (@lem:anzf-approximation), and Chapter 6 turns a bound for $\zeta(s)$ into a region without zeros (@thm:anzr-general-region). Section 9.7 uses the theorem of Siegel and Walfisz from Chapter 8. From T1 we use the convolution of arithmetic functions (@def:arf-convolution), Chebyshev's bounds (@thm:cheb-bounds) and convergents (@thm:cfr-error).

We write $\lVert x \rVert$ for the distance from the real number $x$ to the nearest integer. So $0 \le \lVert x \rVert \le \frac12$, $\lVert -x \rVert = \lVert x \rVert$ and $\lVert x + y \rVert \le \lVert x \rVert + \lVert y \rVert$. The letter $f$ is a real function, and $e(f(n))$ depends only on $f(n)$ modulo 1.
