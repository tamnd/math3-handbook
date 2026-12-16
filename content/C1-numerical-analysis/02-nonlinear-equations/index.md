---
title: "Solving one equation: bisection, Newton's method and fixed points"
---

In 1669 Newton solved $x^3 - 2x - 5 = 0$ by a method that, in its modern form, replaces the curve by its tangent at each step. @fig:nle-opening compares his method with bisection on the same equation.

::: figure fig:nle-opening {fig=c1-nle-opening width=0.9}
Newton's method and bisection on $x^3 - 2x - 5 = 0$. The tangents from $x_0 = 3$ give $x_1 = 2.36$ and $x_3 = 2.0951$, within $6 \cdot 10^{-4}$ of the root $p = 2.0945515$. After four halvings the bars of bisection still have the length $0.0625$.
:::

Bisection is safe and slow; Newton's method is fast near the root and can fail far from it. This chapter measures the speed of such methods by their order, and builds methods that are both safe and fast. It treats regula falsi, fixed point iteration with Aitken's acceleration, Newton's method and the secant method, and Brent's method, which is the standard choice in libraries. The last two sections find the roots of polynomials and solve systems of equations.

All runs use the equation of Newton when possible, with the root $p = 2.0945514815423265$ in double precision. The programs are in `examples/C1/roots/`.

## Goals

After this chapter you can:

- find a root by bisection, regula falsi and the Illinois method, and choose a stopping test;
- find the order and the asymptotic error constant of a fixed point iteration from the derivatives of its map;
- speed up a linear iteration by Aitken's $\Delta^2$ process and Steffensen's method;
- prove the local quadratic convergence of Newton's method, and treat a multiple root;
- prove that the secant method has the order $\phi = (1 + \sqrt{5})/2$, and compare its cost with Newton's method;
- explain how Brent's method combines bisection, the secant method and inverse quadratic interpolation;
- find the roots of a polynomial by Newton's method with deflation in a stable order;
- solve a system of nonlinear equations by Newton's method, and bound its error.

## Prerequisites

From N1 you need [[bisection-method|bisection]] with its rate and its limit in floating point (@prop:bisection-rate, @prop:num-bisection-rounding), the [[order-of-convergence|order of convergence]] (@def:order-of-convergence), [[contraction|contractions]] and their [[fixed-point|fixed points]] (@thm:contraction-fixed-point), and [[newton-method|Newton's method]] (@thm:newton-quadratic). From N2 you need the [[jacobian-matrix|Jacobian matrix]] and the [[mean-value-inequality|mean value inequality]]. From Chapter 1 you need Horner's method (@sec:flp-horner) and the condition of a root (@eq:flp-root-shift).
