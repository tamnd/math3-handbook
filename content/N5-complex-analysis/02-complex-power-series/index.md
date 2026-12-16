---
title: Power series and the complex exponential
---

The series $1 + z + z^2/2! + \cdots$ of the exponential makes sense for each complex number $z$. @fig:cps-opening draws the image of the unit circle under the partial sums of this series. The later partial sums approach the image of the circle under $e^z$.

::: figure fig:cps-opening {fig=n5-cps-opening width=0.65}
The images of the unit circle $|z| = 1$ under the partial sums $s_n(z) = \sum_{k=0}^{n} z^k/k!$ for $n = 1, 2, 3, 5$, and under $e^z$ (ink). On the circle, the largest distance from $s_n(z)$ to $e^z$ is $e - s_n(1)$, which is $0.718$, $0.218$, $0.052$ and $0.0016$ for these four values of $n$.
:::

A power series converges on a disc, and its sum has a complex derivative there. Euler's formula $e^{iy} = \cos y + i \sin y$ follows from the series of the exponential, the sine and the cosine. The exponential has the period $2\pi i$, so its inverse, the logarithm, needs a choice. A continuous choice exists on the plane cut along a ray, but not on the plane without $0$. The last section proves that the sum of a power series is analytic in its disc. Chapter 4 proves the converse: each holomorphic function is analytic.

## Goals

After this chapter you can:

- find the radius of convergence of a power series, and test the series on its circle of convergence;
- differentiate a power series term by term, and find its coefficients from the derivatives of its sum;
- compute with the complex exponential, sine, cosine and powers, and draw their images of lines and rectangles;
- choose a branch of the logarithm on a region, and explain why no continuous logarithm exists on the plane without $0$;
- compute $e^z$ for large $|z|$ by halving and squaring, with a bound on the error;
- move the centre of a power series, and prove that its sum is analytic in its disc of convergence.

## Prerequisites

From N1 you need power series, the elementary functions and the Cauchy product (@thm:cauchy-hadamard, @thm:binomial-series, @def:exp, @def:log, @thm:cauchy-product). From N3 you need uniform convergence and the M-test (@thm:nsp-uniform-limit, @prop:nsp-m-test), and from Chapter 1 the complex derivative, holomorphic functions, regions and the principal argument (@def:hol-complex-differentiable, @def:hol-holomorphic, @def:hol-region, @def:hol-argument).
