---
title: The residue theorem and real integrals
---

Near an isolated singularity a holomorphic function has a Laurent series, and the integral of the function over a small circle about the point keeps only one coefficient of the series, the coefficient of $1/(z - a)$. This number is the residue. The residue theorem says that the integral along a closed curve is $2\pi i$ times the sum of the residues inside, each counted with the index of the curve. So an integral becomes a sum of a few numbers that are found by algebra.

The theorem is a tool for real integrals and sums that the methods of N1 cannot reach. @fig:res-opening shows the first example. The integral of $1/(1 + x^4)$ over the real line is closed up by a large half circle, which contains two of the four poles. The integral over the half circle tends to $0$, and the two residues give $\pi/\sqrt2$.

::: figure fig:res-opening {fig=n5-res-opening width=0.55}
The closed curve $[-R, R]$ followed by the upper half of $C(0, R)$, here with $R = 2$, and the four poles $e^{i\pi(2k+1)/4}$ of $\frac{1}{1 + z^4}$. The poles $e^{i\pi/4}$ and $e^{3i\pi/4}$ lie inside, and their residues are $-\frac14 e^{i\pi/4}$ and $-\frac14 e^{3i\pi/4}$. The sum, times $2\pi i$, is $\frac{\pi}{\sqrt2} \approx 2.2214$, the integral of $\frac{1}{1 + x^4}$ over $\mathbb{R}$.
:::

The chapter first defines residues and gives the rules that compute them at poles. It then proves the residue theorem from the general form of Cauchy's theorem in Chapter 3. Each of the next sections treats one type of real integral with one type of closed curve. A full period of a trigonometric function goes with the unit circle, and rational functions go with half circles. Fourier integrals use Jordan's lemma and indented curves, and powers and logarithms use the keyhole contour. Then a function with poles at all the integers turns sums of series into residues, and gives $\sum 1/n^2 = \pi^2/6$. The last section computes the Fresnel integrals with a sector and explains when a contour method fails.

The program of the chapter computes residues by the trapezoid rule on a small circle and checks each value against a direct quadrature.

## Goals

After this chapter you can:

- compute residues at simple poles, at poles of higher order and at infinity;
- state and prove the residue theorem, and compute integrals along closed curves from residues;
- evaluate trigonometric integrals, integrals of rational functions and Fourier integrals over the line, with the estimates that make the extra arcs vanish;
- use indented and keyhole contours for poles on the line, powers and logarithms;
- sum series such as $\sum 1/(n^2 + b^2)$ and $\sum 1/n^2$ with $\pi \cot \pi z$, and check the values numerically.

## Prerequisites

From N1 you need improper integrals (@def:improper-integral, @prop:improper-comparison), the Gaussian integral (@thm:gaussian-integral) and partial fractions (@thm:partial-fractions). From Chapter 3 you need the [[contour-integral]], the [[length-estimate]] (@thm:cint-estimate), the [[index-of-curve]] (@def:cint-index) and the general form of [[cauchy-theorem]] (@thm:cint-general). From Chapter 2 you need branches of the logarithm and powers (@def:cps-branch-log, @def:cps-power). From Chapter 4 you need the integral formula (@thm:cif-general-formula), and from Chapter 5 Laurent series and poles (@thm:laur-laurent, @def:laur-pole, @def:laur-principal-part).
