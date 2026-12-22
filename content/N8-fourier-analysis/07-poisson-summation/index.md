---
title: The Poisson summation formula and theta functions
---

How large is $\sum_{n \in \mathbb{Z}} \frac{1}{1 + n^2}$? The terms fall slowly. The sum over $|n| \le 1000$ is $3.1513491$, and what is left out is still about $0.002$. Now take another sum, $\sum_{k \in \mathbb{Z}} \pi e^{-2\pi |k|}$. Its terms with $|k| \le 1$ give $3.1533261$, and those with $|k| \le 3$ give $3.1533481$, with an error below $10^{-10}$. The two series, drawn in @fig:psum-opening, have the same sum.

::: figure fig:psum-opening {fig=n8-psum-opening width=0.95}
Two series with the sum $\pi \coth \pi = 3.1533481$. (a) The terms $\frac{1}{1 + n^2}$ for $|n| \le 10$, which fall like $\frac{1}{n^2}$. (b) The terms $\pi e^{-2\pi |k|}$ for $|k| \le 3$: the middle one is $\pi$, the next two are $0.00587$ each, and the others cannot be seen.
:::

The terms on the right are the values at the integers of the Fourier transform of $\frac{1}{1 + x^2}$. For every function that decays well, together with its transform, the sum over the integers of the function equals the sum over the integers of the transform. The proof joins the two halves of this book. It wraps a function on the line around the circle and expands the result in a Fourier series.

The formula gives the heat kernel on the circle as a sum of Gaussians and proves the law of the theta function. From this law follow the functional equation of the zeta function and the value of a sum of Gauss. The formula also explains why a sound can be stored as a list of numbers.

## Goals

After this chapter you can:

- wrap an integrable function around the circle, and find the Fourier coefficients of the result from the Fourier transform;
- state and prove the Poisson summation formula on $\mathbb{R}$ and for a lattice in $\mathbb{R}^n$, and give a function for which it fails;
- compute a slowly convergent sum from a fast one, and explain why the trapezoid rule is so accurate for a Gaussian;
- prove the transformation law of the theta function, and compute $\vartheta(t)$ to full precision from at most seven terms for every $t > 0$;
- evaluate the quadratic Gauss sum modulo any positive integer;
- prove the sampling theorem, find the Nyquist rate of a signal, and bound the error of a truncated sum and of a rate that is too low.

## Prerequisites

From Chapter 1 you need the Fourier coefficients (@def:fser-fourier-coefficient), uniqueness (@thm:fser-uniqueness) and the theorem on summable coefficients (@thm:fser-absolute-convergence). From Chapters 3 and 4 you need Parseval's identity (@thm:ltwo-parseval-fejer) and the heat kernel (@def:fwrk-heat-kernel). From Chapter 5 you need the transforms of @ex:ftr-four, the rules of @prop:ftr-rules, the Gaussian (@thm:ftr-gaussian), the Schwartz space (@def:ftr-schwartz) and inversion (@thm:ftr-inversion). Section 7.6 also uses the transform on $L^2(\mathbb{R})$ (@def:plch-transform-l2, @thm:plch-plancherel). From N5 you need the identity theorem (@thm:cif-identity) and the theta function (@def:gz-theta).
