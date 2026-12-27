---
title: "Mellin and Hankel transforms"
---

Let $d(n)$ be the number of divisors of $n$, so $d(6) = 4$. The sum $\sum_{n \ge 1} d(n) e^{-nx}$ converges for each $x > 0$. For $x = 0.1$ one needs a few hundred terms, and the sum is $29.0473131$. Now take three numbers that need no sum: $\frac{\gamma - \ln x}{x}$, $\frac14$ and $-\frac{x}{144}$, where $\gamma = 0.5772\ldots$ is Euler's constant. Their sum for $x = 0.1$ is $29.0473131$ too. @fig:melh-divisors shows the sum and the three approximations.

::: figure fig:melh-divisors {fig=n23-melh-divisors width=1}
(a) The sum $\sum d(n) e^{-nx}$ for $0.4 \le x \le 4$ (solid) and its approximations with one term $\frac{\gamma - \ln x}{x}$ (dotted), two terms (dashed) and three terms (dash and dot). (b) The absolute errors of the three approximations for $0.01 \le x \le 4$, with logarithmic scales on both axes. The number at a line is the number of terms. The slopes at the left are $0$, $1$ and $3$.
:::

Here a function that is defined by a sum has, near 0, an expansion with a logarithm and with strange constants. The three terms are the residues of one function, $\Gamma(s) \zeta(s)^2 x^{-s}$, at the points $1$, $0$ and $-1$. The transform that produces this function is the subject of the chapter. The Mellin transform turns the behavior of a function near 0 and near $\infty$ into poles, and it turns a sum over dilations $g(nx)$ into a product with a Dirichlet series. In the first half of the chapter we go from expansions to poles and back.

The second half is about a transform with the Bessel function $J_\nu$ in place of the wave $e^{-2\pi i x\xi}$. It is the Fourier transform for functions that depend only on the distance to a point. It is its own inverse, and it gives the potential of a charged disc.

## Goals

After this chapter you can:

- find the strip in which a Mellin transform converges, and compute transforms with the rules;
- invert the transform with an integral over a vertical line, and use Parseval's formula;
- read the poles of a transform from the expansions of a function at 0 and at $\infty$, and go back;
- find the behavior of a sum $\sum_k \lambda_k g(\mu_k x)$ for small and for large $x$, also with periodic terms;
- state Ramanujan's master theorem with its condition, and use it to compute integrals;
- work with the Hankel transform on $L^2((0, \infty), x \, dx)$ and say why it is unitary;
- find the potential of a charged disc;
- compute both transforms on a grid in $\ln x$, and say when the result is wrong.

## Prerequisites

From N4 you need the series of $J_\nu$ (@def:frob-bessel), its recurrences (@prop:frob-bessel-recurrence) and the equation @eq:frob-bessel-normal for $\sqrt x \, J_\nu(x)$. From N5 you need the [[identity-theorem]] (@thm:cif-identity) and the residue theorem (@thm:res-residue-theorem). From its chapter on the [[gamma-function]] and the [[riemann-zeta-function]] you need the residues of $\Gamma$ (@prop:gz-gamma-residues), the reflection formula (@thm:gz-reflection) and the values $\zeta(-n)$ (@prop:gz-zeta-bernoulli). From N6 you need the theorems on limits under an integral (@thm:mct-dominated), the theorems of Tonelli and Fubini (@thm:fub-tonelli, @thm:fub-fubini) and the dense classes in $L^p$ (@thm:lsp-dense). From N7 you need Parseval's formula for an orthonormal basis (@thm:hilb-parseval). From N8 you need the inversion of the Fourier transform (@thm:ftr-inversion), Plancherel's theorem (@thm:plch-plancherel) and the integral of $\frac{\sin u}{u}$ (@prop:ftr-dirichlet-integral).

From this volume you need the lemma on holomorphic integrals (@lem:gmfn-parameter), the Euler-Maclaurin formula for $\zeta$ (@thm:eums-zeta), the formula of Stirling (@thm:eums-stirling) and the size of $\Gamma$ on vertical lines (@cor:eums-vertical). You also need the error of the trapezoidal rule (@thm:eums-trapezoid-line). For the Hankel transform you need the completeness theorem (@thm:opol-complete), the polynomials of Laguerre (@def:opol-classical), Poisson's integral (@thm:bsfn-poisson-integral), the Fourier transform of radial functions (@thm:bsfn-radial-fourier) and the transform of $J_0$ in @ex:lopc-bessel. No proof of the text uses Chapters 3 to 7.

For $x > 0$, $\ln x$ is the natural logarithm, and $x^s = e^{s \ln x}$ for $s \in \mathbb{C}$. We write $s = \sigma + it$ with real $\sigma$ and $t$. The Fourier transform is $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$, as in N8. An integral over the line $\operatorname{Re} s = c$ goes upward. Integrals are integrals of Lebesgue, and they converge absolutely. If we mean a limit of integrals over $[0, R]$, we say "improper integral".
