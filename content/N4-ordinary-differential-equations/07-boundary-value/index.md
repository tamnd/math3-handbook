---
title: "Boundary value problems and Green's functions"
---

A cannon fires from a fixed point and must hit a target at a given distance. The gunner knows where the shell starts but not the angle, and he finds the angle by trial: fire, see where the shell lands, and correct. @fig:bvp-opening does the same for a differential equation. Each curve starts at the same point with a different slope, and two of the slopes hit the target point. The problem fixes the solution at two points, not its value and slope at one point, and it has two solutions.

::: figure fig:bvp-opening {fig=n4-bvp-opening width=1.0}
Shooting for $y'' = \frac32 y^2$ on $[0, 1]$ with $y(0) = 4$ and $y(1) = 1$. Each grey curve solves the initial value problem with $y(0) = 4$ and a slope $y'(0) = m$. The slopes $m = -44$, $-40$ and $-4$ end above the target, and the slopes $-30$, $-20$ and $-12$ end below it. The slope $m = -8$ gives the solution $4/(1 + t)^2$ (solid), and the slope $m = -35.86$ gives a second solution (dashed) that falls to $-10.69$ before it rises to the target.
:::

This chapter treats equations of second order with one condition at each end of an interval $[a, b]$. Such problems come from steady states: the temperature in a rod, the shape of a loaded string or cable, the modes of a vibrating string. For an initial value problem Chapter 3 gave one solution on a small interval, and Chapter 5 gave one solution on the whole interval for linear equations. For a problem with two ends neither statement holds: there can be no solution, one solution or many, and the answer depends on the length of the interval.

For linear equations the answer is an alternative: the problem has exactly one solution for all data when the homogeneous problem has only the zero solution. Then the solution is an integral of the right side against a kernel, the Green's function, which is the response of the system to a unit source at one point. A maximum principle gives the sign of this kernel and bounds for the solutions. The values of a parameter for which the homogeneous problem has nonzero solutions are the eigenvalues, and their eigenfunctions $\sin n\pi t$ lead to Fourier series. For nonlinear equations the Green's function turns the problem into a fixed point problem, which has one solution on short intervals. Two numerical methods close the chapter: shooting, as in @fig:bvp-opening, and finite differences, which give a tridiagonal linear system.

## Goals

After this chapter you can:

- write a two-point boundary value problem and its conditions, and decide with a $2 \times 2$ determinant whether a linear problem has exactly one solution;
- state and prove the alternative, and find the condition on the right side when the homogeneous problem has a nonzero solution;
- construct the Green's function from two solutions, prove that it gives the solution, and show that it is symmetric for an equation in self-adjoint form;
- prove the maximum principle and use it to find the sign of the Green's function and to compare solutions;
- find the eigenvalues and eigenfunctions of $y'' + \lambda y = 0$ with Dirichlet, Neumann and periodic conditions, and expand a function in the eigenfunctions;
- prove that a nonlinear problem $y'' = f(t, y)$ has exactly one solution when $L(b - a)^2 < 8$, and solve boundary value problems by shooting and by finite differences with an error bound.

## Prerequisites

From Chapter 5 you need the global solutions of linear equations (@thm:lvar-global), the Wronskian (@def:lvar-wronskian) and variation of constants with its kernel @eq:lvar-green. From Chapter 3 you need uniqueness for initial value problems (@thm:exu-picard-lindelof), from Chapter 4 the derivative of a solution in its initial value (@thm:dep-differentiable), and from Chapter 1 the Runge-Kutta method (@alg:foe-rk4). From N3 you need Banach's fixed point theorem (@thm:cmap-banach) and compact integral operators (@thm:asc-integral-operator). From A1 and A2 you need eigenvalues, inner products and Gaussian elimination.
