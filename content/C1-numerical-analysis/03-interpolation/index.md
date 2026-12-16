---
title: Polynomial interpolation and the Runge phenomenon
---

Through $n + 1$ points with different abscissas there is exactly one polynomial of degree at most $n$. If the points lie on the graph of a smooth function, we expect this polynomial to approach the function as $n$ grows. @fig:itp-opening shows that this hope can fail badly, and that the choice of the points decides it.

::: figure fig:itp-opening {fig=c1-itp-opening width=0.95}
Runge's function $f(x) = 1/(1 + 25 x^2)$ (accent) and its interpolating polynomial of degree 10 (black) on $[-1, 1]$. Left: on 11 equally spaced points the polynomial swings up to $1.96$ near the ends, where $f$ is below $0.06$. Right: on 11 Chebyshev points, which crowd toward the ends, the largest error is $0.13$.
:::

This chapter computes interpolating polynomials in three ways and compares them. The monomial basis leads to a badly conditioned matrix. The barycentric formula and Newton's form cost $O(n)$ operations for each point after an $O(n^2)$ start. The chapter then proves the error formula, measures with the Lebesgue constant how much interpolation can amplify an error, and shows why Chebyshev points are safe. It ends with Hermite interpolation and cubic splines.

The programs are in `examples/C1/interp/`, and each figure is drawn by a program in `figs/C1/` that checks its numbers.

## Goals

After this chapter you can:

- prove that the interpolation problem has one solution, and explain why the Vandermonde matrix is a bad way to find it;
- evaluate an interpolating polynomial by the barycentric formula and by Newton's form, and add a point to the data;
- compute divided differences and relate them to derivatives;
- bound the error of interpolation by the derivative of order $n + 1$ and the node polynomial;
- explain the Runge phenomenon with the Lebesgue constant, and choose points that avoid it;
- build a Hermite interpolant and a natural or clamped cubic spline, and state the minimal curvature of the natural spline.

## Prerequisites

From S17 you need the interpolating polynomial and its existence (@def:rft-interpolating, @thm:rft-interpolation). From A2 you need the [[lagrange-basis|Lagrange basis]] (@def:dual-lagrange-basis, @prop:dual-lagrange). From N1 you need Rolle's theorem (@thm:rolle), Taylor's theorem (@thm:taylor-lagrange), the [[uniform-norm|uniform norm]] (@def:uniform-norm) and the Weierstrass approximation theorem (@thm:weierstrass-approximation). Chapter 1 gives Horner's method (@def:flp-horner).
