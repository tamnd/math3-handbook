---
title: "Fourier series of periodic functions"
---

Can a function with a jump be a sum of sines? The square wave is $-1$ on $(-\pi, 0)$ and $1$ on $(0, \pi)$, and it repeats with period $2\pi$. Each sine is smooth, yet the sums
$$ S_N(\theta) = \frac{4}{\pi} \Big( \sin \theta + \frac{\sin 3\theta}{3} + \dots + \frac{\sin N\theta}{N} \Big) \qquad (N \text{ odd}) $$
come closer to the steps as $N$ grows, as @fig:fser-opening shows. Fourier claimed in 1807 that every periodic function is such a sum. Mathematicians spent the next century finding out what the claim means and when it is true.

::: figure fig:fser-opening {fig=n8-fser-opening width=0.95}
Left: the square wave on $[-\pi, \pi]$ (black) and the partial sums $S_1$, $S_3$ and $S_5$ of its Fourier series. Each sum is $0$ at the jump $\theta = 0$. Right: the sawtooth $\theta$ on $(-\pi, \pi)$ and the partial sum $S_5$ of its series, which drops back to $0$ at $\pm \pi$.
:::

This chapter sets up the objects. A function on the circle has Fourier coefficients, and its Fourier series is a formal sum. We compute the coefficients of the basic waves and find the rules for translation, modulation and derivatives. The smoothness of a function shows in the decay of its coefficients. For every integrable function the coefficients tend to $0$, by the Riemann-Lebesgue lemma. Convolution turns into a product of coefficients, and the partial sums become convolutions with one kernel. Last, the coefficients determine the function, and when they are summable the series converges uniformly to it.

## Goals

After this chapter you can:

- compute the Fourier coefficients of the square wave, the triangle wave, the sawtooth and the Poisson kernel, and use the rules for translation, modulation, conjugation and reflection;
- read the smoothness of a function from the decay of its coefficients, and bound the coefficients of a function of bounded variation;
- prove the Riemann-Lebesgue lemma by density, and use it to show that the coefficients of an integrable function tend to $0$;
- convolve functions on the circle, and use the product rule for the coefficients of a convolution;
- prove that the coefficients determine an integrable function, and that summable coefficients give a uniformly convergent series;
- sum series such as $\sum 1/k^2$ over odd $k$ and $\sum \cos(k x)/k^2$ from the series of simple functions.

## Prerequisites

From A1 you need the Fourier coefficients of a function on an orthonormal system, and from A2 the discrete Fourier transform (@alg:cip-dft). From N1 you need integration by parts (@thm:integration-by-parts) and the M-test (@thm:weierstrass-m-test). From N3 you need uniform convergence (@thm:nsp-uniform-limit), the trigonometric form of the Weierstrass theorem (@cor:sw-trigonometric) and functions of bounded variation (@def:bv-bounded-variation, @thm:bv-jordan). From N6 you need the spaces $L^p$ and the density of step functions (@thm:lsp-dense), the continuity of translation (@prop:lsp-translation), convolution on $\mathbb{R}^n$ (@def:fub-convolution) and Tonelli's theorem (@thm:fub-tonelli). From N7 you need Bessel's inequality and Parseval's identity (@prop:hilb-bessel, @thm:hilb-parseval) and the completeness of the trigonometric system (@thm:hilb-trig-complete).

In this volume, a function on the circle is a function of $\theta$ with period $2\pi$, and the coefficients carry the factor $\frac{1}{2\pi}$:
$$ \hat f(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta) e^{-i n \theta} \, d\theta . $$
Chapter 5 uses the other common normalization on $\mathbb{R}^n$, $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$, and relates it to this one.
