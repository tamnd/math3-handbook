---
title: "Linear equations with variable coefficients and the Wronskian"
---

A child on a swing does not get a push from outside. She stands up near the lowest point and crouches near the highest points, twice in each full swing, and the swing goes higher. @fig:lvar-opening shows a model of this: an oscillator whose stiffness changes with twice its own frequency. The equation is linear, but its coefficient depends on the time, and the methods of Chapter 2 do not apply.

::: figure fig:lvar-opening {fig=n4-lvar-opening width=0.9}
The solution of $y'' + (1 - 0.2\cos 2t) y = 0$ with $y(0) = 1$ and $y'(0) = 0$, for $0 \le t \le 60$ (solid). The stiffness $1 - 0.2\cos 2t$ changes with the period $\pi$, half the period $2\pi$ of the free oscillation (dashed). The amplitude grows like $e^{0.05 t}$, shown by the thin envelope. This is parametric resonance.
:::

This chapter studies $\mathbf{x}' = A(t)\mathbf{x} + \mathbf{b}(t)$ with continuous coefficients. There are no formulas for the solutions in general, but the set of solutions has the same structure as for constant coefficients. The solutions exist as long as the coefficients do. The solutions of the homogeneous system form a vector space of dimension $n$, and a fundamental matrix holds a basis. Its determinant, the Wronskian, obeys Abel's formula, and the forced system is solved by variation of constants as before. For equations of second order a known solution gives a second one, and the equations of Euler and Cauchy reduce to constant coefficients.

The last two sections treat periodic coefficients. Floquet's theorem reduces such a system to one with constant coefficients by a periodic change of coordinates, and the eigenvalues of one matrix, the monodromy matrix, decide the stability. For Hill's equation $y'' + Q(t)y = 0$ this matrix reduces to one number, its trace. A program computes it for the Mathieu equation and draws the regions where the swing of @fig:lvar-opening is unstable.

## Goals

After this chapter you can:

- prove that a linear system with continuous coefficients has its solutions on the whole interval, and bound them;
- prove that the solutions form a space of dimension $n$, and work with fundamental matrices and the principal matrix solution;
- compute Wronskians, use Abel's formula, and decide whether solutions form a fundamental system;
- solve forced equations by variation of constants, also for equations of second order with variable coefficients;
- find a second solution by reduction of order, and solve Euler-Cauchy equations;
- state and prove Floquet's theorem, and decide the stability of a periodic system from its multipliers;
- decide the stability of Hill's equation from the trace of its monodromy matrix, and compute the stability chart of the Mathieu equation.

## Prerequisites

From N1, Chapter 17 you need linear equations of first order. From A1 you need the determinant, the inverse of a matrix and Cramer's rule, and from A2 the Jordan form and the powers of a Jordan block (@cor:jor-complex, @prop:jor-power, @cor:jor-stability). Chapter 2 gave the matrix exponential, the companion system and variation of constants for constant coefficients (@thm:lsys-variation-constants, @thm:lsys-order-n-basis). Chapter 3 gave the maximal solution and the fields of linear growth (@thm:exu-maximal, @prop:exu-linear-growth). Chapter 4 gave Grönwall's inequality and the derivative of a determinant along a solution (@thm:dep-gronwall, @lem:dep-det).
