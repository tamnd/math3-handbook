---
title: Orthogonal polynomials
---

A program can integrate a smooth function over $[-1, 1]$ with five values of the function and nine correct digits. The five points are the zeros of a polynomial. The same polynomials appear when a physicist expands the potential of a charge, and when a chemist describes an electron in an atom. @fig:opol-simpson shows the smallest interesting case with three points.

This chapter starts with a positive measure on the line. If its moments are finite, the process of Gram and Schmidt gives a sequence of polynomials that are orthogonal to each other. Three facts carry the whole theory. The polynomials satisfy a recurrence with three terms. Their zeros are real, simple and interlaced. The zeros and the numbers $\lambda_n(x)$ of Christoffel are the nodes and the weights of the best rule of integration.

The recurrence is a symmetric matrix with three diagonals. So the chapter is also about the way from a measure to a matrix and back. Each such matrix comes from a measure with total mass 1, and for bounded entries from only one. For unbounded entries two different measures can have the same moments.

The second half treats the families of Jacobi, Gegenbauer, Laguerre and Hermite. They have explicit formulas for everything: derivatives, differential equations, norms and generating functions. At the end we ask how these polynomials look for a large degree, and how a program computes their zeros.

::: figure fig:opol-simpson {fig=n23-opol-simpson width=1}
(a) The function $e^x$ with the nodes of Simpson's rule (squares) and the nodes $0$ and $\pm \sqrt{3/5}$ (dots). (b) The errors of the two rules for the integrals of $x^m$ over $[-1, 1]$, for even $m$. Simpson's rule is right up to the degree 3, and the other rule is right up to the degree 5.
:::

## Goals

After this chapter you can:

- find the orthonormal polynomials of a measure and their recurrence;
- use the formula of Christoffel and Darboux, and explain what the Christoffel function measures;
- prove that the zeros are real, simple and interlaced;
- construct the Gauss rule of a measure, and bound its error;
- go from a recurrence back to its measure, and give two different measures with the same moments;
- decide in many cases if the polynomials are complete in $L^2(\mu)$;
- derive the formula of Rodrigues, the differential equation, the norm and the generating function of a classical family;
- describe the Legendre polynomials for a large degree, inside the interval and near its ends;
- compute nodes and weights from a matrix, and say why the coefficients of the polynomial are a bad start.

## Prerequisites

From N1 you need the theorem of Rolle (@thm:rolle), the theorem of Weierstrass (@thm:weierstrass-approximation) and the Gaussian integral (@thm:gaussian-integral). From N3 you need the choice of a diagonal sequence (@prop:asc-diagonal) and the [[chebyshev-polynomial|Chebyshev polynomials]]. From N4 you need the Legendre polynomials (@def:frob-legendre-poly, @thm:frob-legendre-orthogonal), the comparison theorem of Sturm (@thm:strm-comparison) and the series of the Bessel functions (@def:frob-bessel).

From N5 you need the identity theorem (@thm:cif-identity), the theorem of Hurwitz (@thm:argp-hurwitz) and the beta integral (@prop:gz-beta-gamma). From N6 you need [[dominated-convergence-theorem|dominated convergence]] (@thm:mct-dominated), the theorems on series and integrals (@cor:mct-series-signed), and measures from monotone functions (@thm:omeas-stieltjes). From N7 you need the criterion for a complete orthonormal family (@thm:hilb-parseval). From N8 you need the injectivity of the Fourier transform (@cor:ftr-injective). From A1 you need the process of Gram and Schmidt (@thm:gram-schmidt) and the spectral theorem for symmetric matrices (@thm:spectral-real).

From Chapter 1 of this volume you need holomorphic integrals over a half-line (@lem:gmfn-parameter) and the [[pochhammer-symbol|Pochhammer symbol]]. From Chapter 2 you need the quotient of two gamma functions (@cor:eums-ratio), and from Chapter 6 the integral of Laplace (@prop:sdpt-legendre-integral). @sec:opol-classical uses the hypergeometric function of Chapter 7. No proof uses Chapters 3, 4 or 5.

For $x > 0$, $\ln x$ is the natural logarithm. For complex $z \ne 0$, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ is the principal logarithm with $-\pi < \operatorname{Arg} z \le \pi$, and $z^s = e^{s \operatorname{Log} z}$. The symbol $P_n$ is always a Legendre polynomial, and $p_n$ is always an orthonormal polynomial. An empty sum is 0, and an empty product is 1.
