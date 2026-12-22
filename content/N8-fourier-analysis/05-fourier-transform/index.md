---
title: "The Fourier transform on $\\mathbb{R}^n$"
---

What happens to a Fourier series when the period grows without bound? Cut $e^{-|x|}$ to $[-\frac{L}{2}, \frac{L}{2}]$ and expand it in a series of period $L$. The $n$-th coefficient, times $L$, sits at the frequency $\frac{n}{L}$. As $L$ grows the frequencies crowd together, and @fig:ftr-opening shows the scaled coefficients settling on one curve, $\frac{2}{1 + 4\pi^2 \xi^2}$. That curve is the Fourier transform of $e^{-|x|}$.

::: figure fig:ftr-opening {fig=n8-ftr-opening width=0.95}
The numbers $L c_n$ for the series of period $L$ of $e^{-|x|}$ on $[-\frac{L}{2}, \frac{L}{2}]$, plotted at $\xi = \frac{n}{L}$, with the curve $\frac{2}{1 + 4\pi^2 \xi^2}$. (a) $L = 4$: eleven points, with $L c_0 = 1.7293$. (b) $L = 16$: the points are four times as dense, with $L c_0 = 1.9993$, close to the value $2$ of the curve.
:::

The series becomes an integral over all frequencies, and the coefficients become a function on $\mathbb{R}^n$. This chapter builds the theory for integrable functions and then for the Schwartz space, where the transform has an inverse of the same form. The Gaussian plays the part that the Fejér kernel played on the circle.

## Goals

After this chapter you can:

- compute the transforms of the indicator of an interval, of $e^{-|x|}$, of the Gaussian and of the Cauchy density, and pass between the conventions of N5, of this volume and of probability;
- prove that the transform of an integrable function is bounded, uniformly continuous and tends to $0$ at infinity;
- use the rules for translation, modulation, dilation, linear maps, convolution and derivatives, and read the decay of $\hat f$ from the smoothness of $f$;
- prove that $e^{-\pi |x|^2}$ is its own transform in three ways;
- show that the Fourier transform maps the Schwartz space continuously onto itself;
- prove the multiplication formula and the Fourier inversion formula, and deduce that an integrable function is fixed by its transform;
- invert the transform of the indicator of an interval with the Dirichlet integral, and state the transform of a ball.

## Prerequisites

From Chapters 1 and 2 you need the Fourier coefficients and their decay (@def:fser-fourier-coefficient, @prop:fser-decay), the Riemann-Lebesgue lemma on the circle (@thm:fser-riemann-lebesgue) and good kernels (@def:fejr-good-kernel, @thm:fejr-good-kernel). From N6 you need Fubini's theorem (@thm:fub-fubini), convolution in $L^1(\mathbb{R}^n)$ (@def:fub-convolution), the dense classes of $L^p$ (@thm:lsp-dense), differentiation under the integral sign (@thm:mct-parameter-derivative) and linear changes of variables (@thm:cvar-linear). From N1, N2 and N6 you need the Gaussian integrals (@thm:gaussian-integral, @prop:gaussian-integral-rn, @prop:cvar-gaussian). From N5 you need Cauchy's theorem and the Fourier integrals of @sec:res-fourier.
