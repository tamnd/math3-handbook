---
title: The Riemann zeta function in the critical strip
---

Take a point $s = \sigma + it$ far up in the plane, with $t = 1000$. On the line $\sigma = 2$ the size of $\zeta(s)$ is $0.96$, and on the line $\sigma = -1$ it is about $1927$. The first number comes from a series, and the second from the functional equation. Between the two lines neither tool gives the answer. How large is $\zeta(s)$ there, and where is it $0$ (@fig:anzf-opening)?

::: figure fig:anzf-opening {fig=t3-anzf-opening width=0.95}
The height $\log|\zeta(\sigma + it)|$ over the strip $-1 \le \sigma \le 2$ for $0 \le t \le 40$, with $t$ on the horizontal axis. Dark parts are low. The two dashed lines are $\sigma = 0$ and $\sigma = 1$. The dark points on the line $\sigma = \frac12$ (dotted) are six zeros, and the light spot at the left is the pole at $1$.
:::

The strip between $\sigma = 0$ and $\sigma = 1$ matters because of the primes. Chapter 7 writes the number of primes up to $x$ as a sum over the zeros in this strip. To use such a sum we need three things: a bound for $\zeta(s)$, a formula that contains every zero, and a way to compute. This chapter supplies them.

## Goals

After this chapter you can:

- prove Poisson's formula for smooth functions, and use it to change a slow sum into a fast one;
- compute $\zeta(s)$ at any point $s \neq 1$ as a finite sum, with a proved bound for the error;
- use Stirling's formula for $\log \Gamma(z)$ at complex $z$, and find the size of the factor in the functional equation;
- bound a holomorphic function in a strip from its size on the two edges;
- write $\zeta'(s)/\zeta(s)$ as a sum over the zeros, and find the constant in it;
- find the mean of $|\zeta(\sigma + it)|^2$ for $\sigma > \frac12$;
- prove that $\zeta$ has no zero in the strip with $|t| \le 14$, and find the first zeros by changes of sign.

## Prerequisites

You need the gamma and zeta functions of N5, Chapter 12: the [[euler-product|Euler product]], the continuation of $\zeta$ and its functional equation. You also need Hadamard's theorem for [[entire-function|entire functions]] of [[order-of-entire-function|finite order]] (N5, Chapter 11). Other tools from N5 are Cauchy's estimates, the maximum principle, and integrals with a [[holomorphic-function|holomorphic]] parameter. From N3 you need uniform convergence (Chapter 7) and the density of trigonometric polynomials (Chapter 14). From N1 you need Stirling's formula for $n!$ and Euler's constant. From Chapter 1 of this book you need partial summation and the convergence of Dirichlet series.

In this chapter $s = \sigma + it$ and $\log$ is the natural logarithm. For a complex $z$ that is not in $(-\infty, 0]$, $\log z$ is the principal value, with $|\arg z| < \pi$. We put $e(x) = e^{2\pi i x}$, and $\{x\} = x - \lfloor x \rfloor$ is the fractional part. The letter $\gamma$ is Euler's constant, and a zero of $\zeta$ is $\rho = \beta_\rho + i\gamma_\rho$. The Bernoulli numbers are those of @prop:laur-bernoulli, so $B_1 = -\frac12$, $B_2 = \frac16$ and $B_4 = -\frac1{30}$. If the constant in an $O$ depends on a parameter, the parameter is written as an index or named in the text.
