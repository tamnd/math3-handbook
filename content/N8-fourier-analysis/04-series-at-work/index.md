---
title: "Fourier series at work: the isoperimetric inequality, Weyl equidistribution and the heat equation on the circle"
---

Take a closed string of length $2\pi$ and lay it on a table. As a circle it encloses the area $\pi = 3.14159$. As an ellipse with one axis twice the other it encloses $2.64260$, and as a square only $\pi^2/4 = 2.46740$. @fig:fwrk-opening draws the three shapes. Among all closed curves of a given length, the circle encloses the most area. This chapter proves that with Fourier series, by Hurwitz's argument of 1902.

::: figure fig:fwrk-opening {fig=n8-fwrk-opening width=0.95}
Three closed curves of length $2\pi$: a circle of radius $1$, an ellipse with semi-axes $1.29705$ and $0.64852$, and a square of side $\pi/2$. Their areas are $3.14159$, $2.64260$ and $2.46740$, and the ratios $4\pi A/L^2$ are $1$, $0.84117$ and $0.78540$.
:::

The same tools answer two more questions. How do the fractional parts of $\sqrt2, 2\sqrt2, 3\sqrt2, \dots$ fill the interval $[0, 1)$? And how does heat spread in a ring? In each case a problem about functions becomes a problem about their coefficients, where it is easy. The chapter ends with the Weierstrass function, whose lack of a derivative can be read from its coefficients.

## Goals

After this chapter you can:

- prove Wirtinger's inequality $\lVert f \rVert_2 \le \lVert f' \rVert_2$ for functions of mean $0$, and find the cases of equality;
- prove the isoperimetric inequality $4\pi A \le L^2$ for curves of class $C^1$ by Fourier series;
- decide by Weyl's criterion whether a sequence is uniformly distributed modulo $1$, and apply it to $n\alpha$ and to the first digits of $2^n$;
- solve the heat equation on the circle by Fourier series, and prove that the solution tends to the initial temperature;
- use the heat kernel on the circle as a good kernel, and prove the maximum principle;
- read the lack of a derivative from blocks of coefficients with the de la Vallée Poussin kernel.

## Prerequisites

From Chapter 1 you need the coefficients $\hat f(n)$, the rule $\widehat{f'}(n) = in \hat f(n)$ (@prop:fser-derivative) and convolution on the circle (@def:fser-convolution, @thm:fser-convolution). From Chapter 2 you need good kernels (@def:fejr-good-kernel, @thm:fejr-good-kernel), the Fejér kernel (@prop:fejr-fejer-formula) and Fejér's theorem (@thm:fejr-fejer). From N7 you need Parseval's identity (@thm:hilb-parseval) and the completeness of the trigonometric system (@thm:hilb-trig-complete). Section 4.3 uses Green's theorem from N2 (@prop:area-line-integral). Section 4.7 uses the Weierstrass function of N3 (@def:baire-weierstrass-function).

As in Chapters 1 and 2, a function on the circle $\mathbb{T}$ has the period $2\pi$, and $\lVert f \rVert_2^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} |f|^2 \, d\theta$. Parseval's identity reads $\lVert f \rVert_2^2 = \sum_n |\hat f(n)|^2$ for $f \in L^2(\mathbb{T})$.
