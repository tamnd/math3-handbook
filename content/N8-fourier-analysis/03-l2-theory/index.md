---
title: "The $L^2$ theory and Parseval's identity"
---

How is the energy of a wave shared among its harmonics? The triangle wave $|\theta|$ has the energy $\frac{1}{2\pi} \int_{-\pi}^{\pi} \theta^2 \, d\theta = \frac{\pi^2}{3}$. Its mean $\frac{\pi}{2}$ carries $\frac{\pi^2}{4}$ of it, the harmonics $e^{\pm i\theta}$ carry most of the rest, and the higher harmonics carry less and less. @fig:ltwo-opening shows that the shares add up to the whole energy.

::: figure fig:ltwo-opening {fig=n8-ltwo-opening width=0.95}
(a) The energies $|\hat f(n)|^2$ of the triangle wave for $|n| \le 7$. The bar at $0$ is $\frac{\pi^2}{4} \approx 2.4674$, the bars at $\pm 1$ are $\frac{4}{\pi^2} \approx 0.4053$, and the other even bars are $0$. (b) The energy $\sum_{|n| \le N} |\hat f(n)|^2$ of $S_N f$ for $N = 0, \dots, 9$, and the energy $\frac{\pi^2}{3} \approx 3.2899$ of $f$ (dashed).
:::

That the energies add up is Parseval's identity, which N7 proved for every complete orthonormal system. This chapter proves it again from Fejér's theorem. It then identifies $L^2(\mathbb{T})$ with the space of square summable sequences, reads smoothness and absolute convergence from the coefficients, extends the coefficients to measures, and sums the series $\sum 1/n^{2k}$.

## Goals

After this chapter you can:

- prove the completeness of the trigonometric system and Parseval's identity from the Fejér means, and use them to sum series;
- prove the Riesz-Fischer theorem for the circle, and pass between a function of $L^2(\mathbb{T})$ and its sequence of coefficients;
- decide for which $s$ a function lies in the Sobolev space $H^s(\mathbb{T})$, and prove that its series converges absolutely when $s > \frac12$;
- prove Bernstein's theorem on absolute convergence for Hölder functions of exponent $\alpha > \frac12$;
- compute the Fourier-Stieltjes coefficients of a measure, and prove Herglotz's theorem on positive definite sequences;
- compute $\zeta(2k)$ from the Fourier series of the Bernoulli polynomials.

## Prerequisites

From Chapters 1 and 2 you need the coefficients $\hat f(n)$, the partial sums $S_N f$ and the derivative rule (@def:fser-fourier-coefficient, @def:fser-partial-sum, @prop:fser-derivative), and the Fejér means with Fejér's theorem (@def:fejr-cesaro-mean, @thm:fejr-fejer). From N6 you need the completeness of $L^2$ (@thm:lsp-riesz-fischer), absolutely continuous functions (@thm:ldiff-ftc) and the Riesz representation theorem (@thm:rmk-riesz). From N7 you need Bessel's inequality and Parseval's identity (@prop:hilb-bessel, @thm:hilb-parseval). Section 3.7 uses the values of $\zeta$ from N5 (@eq:gz-zeta-even).
