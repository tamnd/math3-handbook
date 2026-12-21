---
title: "Convergence and summability: the Dirichlet and Fejér kernels"
---

The square wave is $1$ on $(0, \pi)$ and $-1$ on $(-\pi, 0)$. Its Fourier series is $\frac{4}{\pi} \big( \sin\theta + \frac13 \sin 3\theta + \frac15 \sin 5\theta + \cdots \big)$. Does this series converge, and to what? At $\theta = 0$ every term is $0$, so the series gives $0$, the mean of the two sides of the jump. Next to the jump the partial sums do something stranger. @fig:fejr-opening shows that $S_9$ rises past $1$ to $1.18233$ before it settles. Adding more terms moves this peak toward the jump, but does not lower it.

::: figure fig:fejr-opening {fig=n8-fejr-opening width=0.95}
The square wave and its partial sum $S_9$ on $[-\pi, \pi]$. At the jump the partial sum takes the mean value $0$. Its largest value is $1.18233$, at $\theta = \pi/10$, above the level $1$ of the wave.
:::

Chapter 1 wrote the partial sum $S_N f$ as the convolution of $f$ with the Dirichlet kernel $D_N$. All questions of convergence are questions about this kernel. It has mean $1$, but it changes sign, and its absolute value has a mean that grows like $\log N$. For this reason the partial sums of some continuous functions diverge. Averages of the partial sums use the Fejér kernel instead, which is positive. Its averages converge for every continuous function, and they do not overshoot.

## Goals

After this chapter you can:

- write $S_N f$ with the Dirichlet kernel, and estimate its Lebesgue constants;
- decide convergence at a point by the localization principle, Dini's test and the Dirichlet-Jordan test;
- prove that a good kernel gives uniform convergence for continuous functions and convergence in $L^p$;
- prove Fejér's theorem, and deduce that trigonometric polynomials are dense in $C(\mathbb{T})$;
- sum a Fourier series by Abel's method, and connect it to the Dirichlet problem on the disc;
- compute the overshoot of the Gibbs phenomenon, $\frac{2}{\pi} \operatorname{Si}(\pi) = 1.17898$ for a jump from $-1$ to $1$;
- build a continuous function whose Fourier series diverges at a point.

## Prerequisites

From Chapter 1 you need the Fourier coefficients $\hat f(n)$, the partial sums $S_N f$, convolution on the circle and the Riemann-Lebesgue lemma. From N3 you need the Dirichlet kernel and the Lebesgue constants of Section 9.6 (@eq:baire-dirichlet-kernel, @prop:baire-lebesgue-constants), functions of bounded variation (@thm:bv-jordan) and Weierstrass's theorem (@lem:sw-landau-kernel, @cor:sw-trigonometric). From N5 you need the Poisson kernel and the Dirichlet problem on the disc (@def:harm-poisson-kernel, @thm:harm-dirichlet-disc). From N6 you need $L^p$ spaces, Lebesgue points and the maximal inequality (@def:ldiff-lebesgue-point, @thm:ldiff-maximal-inequality). Section 2.8 uses the Banach-Steinhaus theorem of N7 (@thm:omap-banach-steinhaus).

Functions on the circle $\mathbb{T}$ are functions on $\mathbb{R}$ of period $2\pi$. Integrals over the circle are taken over $[-\pi, \pi]$, and $\lVert f \rVert_p$ is the norm with the measure $d\theta / 2\pi$. The scalars are complex.
