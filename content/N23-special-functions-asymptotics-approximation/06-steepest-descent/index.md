---
title: "Laplace's method, stationary phase and steepest descent"
---

Many functions are given by integrals, and often the integral contains a large number. The integral of $(1 - t^2)^n$ over $[-1, 1]$ is an example. For $n = 1000$ nobody wants to expand the power. The picture says how to do better: @fig:sdpt-peak shows that the integral lives in a narrow zone around $t = 0$, and in this zone the function is almost a Gaussian function. So its value is about $\sqrt{\pi/n}$.

::: figure fig:sdpt-peak {fig=n23-sdpt-peak width=1}
(a) The functions $(1 - t^2)^n$ for $n = 10$, $100$ and $1000$. (b) The same functions of $s = \sqrt n \, t$ for $n = 2$ and $n = 10$, and the limit $e^{-s^2}$ (dashed).
:::

This chapter makes a theory of this idea. If the exponent is real, we look for its smallest or largest value: this is Laplace's method. If the exponent is imaginary, no point is larger than another one, but the waves cancel except near the points where the phase stands still. If the exponent is holomorphic, then Cauchy's theorem lets us choose the path. A good path goes through a saddle point, and it goes down from there on both sides as fast as possible. On such a path the integral is again one with a peak.

With this method we find how the Airy functions behave for large arguments on both sides of 0, and the size of Bessel functions of large order. The formulas fail where two saddle points meet, or where a saddle point meets an end point. Uniform expansions repair this. At the end the same paths serve for computation. A sum of 10 terms gives $\mathrm{Ai}(5)$ with 10 digits.

## Goals

After this chapter you can:

- find the leading term and the first correction of an integral with a large real exponent;
- use the method in several variables;
- find the terms of the stationary points and of the end points of an oscillatory integral;
- find the saddle points of a holomorphic function and the directions of steepest descent;
- move a path to a saddle point, and say why this is allowed;
- derive the asymptotic forms of $\mathrm{Ai}$ and $\mathrm{Bi}$, and of $J_n$ for a large order;
- say what a uniform expansion is, and where a simple expansion fails;
- compute an integral with the trapezoidal rule on a path of steepest descent.

## Prerequisites

From N1 you need Taylor's formula and the Gaussian integral (@thm:gaussian-integral). From N2 you need the inverse function theorem (@thm:inverse-function) and the [[hessian-matrix|Hessian matrix]]. From N4 you need the power series of the Airy functions (@eq:frob-ai-bi), the generating function of the Bessel functions (@eq:frob-generating) and the formula of Rodrigues (@prop:frob-rodrigues).

From N5 you need Cauchy's theorem (@thm:cint-simply-connected) and Cauchy's formula for derivatives (@thm:cif-derivative-formula). You also need the local form of a holomorphic function (@thm:argp-local-form) and the reflection formula of the gamma function (@thm:gz-reflection). From N6 you need [[dominated-convergence-theorem|dominated convergence]] (@thm:mct-dominated) and Tonelli's theorem (@thm:fub-tonelli). From N8 you need the Fourier transform of smooth functions (@thm:ftr-inversion, @thm:ftr-multiplication).

From Chapter 1 of this volume you need the [[gamma-function]], holomorphic integrals over a half-line (@lem:gmfn-parameter) and the function $\operatorname{erfc}$ (@def:gmfn-erf). From Chapter 2 you need the trapezoidal rule on the line (@thm:eums-trapezoid-line). From Chapter 5 you need the algebra of expansions (@prop:asxp-algebra) and Watson's lemma (@thm:asxp-watson). No proof uses Chapters 3 or 4.

For $x > 0$, $\ln x$ is the natural logarithm. For complex $z \ne 0$, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ is the principal logarithm with $-\pi < \operatorname{Arg} z \le \pi$, and $z^s = e^{s \operatorname{Log} z}$. In this chapter the large parameter $x$ is real, except where we say that $x$ is complex. *Smooth* means infinitely differentiable.
