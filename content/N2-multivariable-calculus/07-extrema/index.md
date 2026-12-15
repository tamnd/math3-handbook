---
title: Extrema
---

Where does a function of several variables take its largest and its smallest values? In one variable you look for the points where $f' = 0$, and the sign of $f''$ tells a minimum from a maximum. In several variables the gradient takes the place of $f'$, and the Hessian matrix of Chapter 6 takes the place of $f''$. The new feature is the saddle: a point where the ground is flat, but where the function rises in some directions and falls in others. @fig:ext-critical-points shows a minimum, a maximum and two saddles on one surface.

::: figure fig:ext-critical-points {fig=n2-critical-points width=0.95}
The function $x^3 - 3x + y^3 - 3y$ on $[-2, 2]^2$. (a) The graph, scaled by $1/4$ in height, with the four critical points. (b) The level curves. Near the minimum $(1, 1)$ and the maximum $(-1, -1)$ they are closed curves around the point. Through the two other critical points passes the level curve $f = 0$, which crosses itself there.
:::

This chapter first finds the candidates. At an interior extremum the gradient is zero, by Fermat's rule along each axis. The Hessian matrix is symmetric, and the definiteness of its quadratic form, a topic of A1, decides in most cases between a minimum, a maximum and a saddle. In two variables this becomes a test with the determinant. When the Hessian matrix is singular, the test is silent, and we study the degenerate cases by hand. On a compact set the extreme value theorem of Chapter 2 gives a largest and a smallest value, and we find them among the critical points and on the boundary.

Two applications end the chapter. Least squares, which A1 solved with projections, is a minimum problem, and calculus gives the normal equations again. For a convex function each critical point is a global minimum, and the method of gradient descent walks downhill to it, step by step.

## Goals

After this chapter you can:

- find the critical points of a function of several variables;
- decide whether a symmetric matrix is positive definite, negative definite, indefinite or semidefinite;
- classify critical points with the second derivative test, and with the determinant test in two variables;
- recognize saddle points and degenerate critical points, and study the degenerate ones by hand;
- find the global maximum and minimum of a continuous function on a compact set;
- derive the normal equations of least squares from calculus;
- recognize convex functions, and minimize them by gradient descent.

## Prerequisites

From Chapter 2 you need compact sets and the extreme value theorem (@def:compact-rn, @thm:extreme-value-rn) and convex sets (@sec:top-connected). From Chapter 4 you need the gradient and its direction of steepest ascent (@def:gradient, @thm:gradient-steepest). From Chapter 6 you need the Hessian matrix and Taylor's formula of order two (@def:hessian, @thm:taylor-second-order-rn). From N1 you need local extrema and Fermat's rule (@def:local-maximum, @thm:fermat-extremum), the second derivative test (@thm:second-derivative-test) and convex functions (@def:convex-function). From A1 you need positive definite matrices (@def:positive-definite, @thm:positive-definite-tests) and the normal equations (@thm:normal-equations).
