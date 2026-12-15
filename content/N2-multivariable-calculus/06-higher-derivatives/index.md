---
title: Higher derivatives and Taylor's formula
---

Near a point where the ground is flat, is it the bottom of a valley, the top of a hill, or a mountain pass? The gradient is zero at all three, so the first derivative cannot tell them apart. In one variable the second derivative decides between a minimum and a maximum. In two variables there are three shapes, shown in @fig:hder-hessian-shapes, and the second derivative is a matrix: the Hessian matrix of the second partial derivatives.

::: figure fig:hder-hessian-shapes {fig=n2-hessian-shapes width=0.95}
The three shapes of a quadratic function near a critical point. (a) A bowl, $x^2 + y^2$, with the Hessian matrix $\operatorname{diag}(2, 2)$. (b) A cap, $-x^2 - y^2$, with $\operatorname{diag}(-2, -2)$. (c) A saddle, $x^2 - y^2$, with $\operatorname{diag}(2, -2)$: it rises along the $x$-axis and falls along the $y$-axis.
:::

This chapter studies the partial derivatives of higher order. Schwarz's theorem shows that the order of two partial derivatives does not matter when they are continuous, so the Hessian matrix is symmetric, and an example of Peano shows that the condition is needed. Taylor's formula of N1 then carries over to several variables, by restriction to a segment: first of order two, with the Hessian matrix, and then of each order, with multi-indices. The chapter ends with the Laplacian, the trace of the Hessian matrix, and with harmonic functions, whose values are averages of their neighbours.

## Goals

After this chapter you can:

- compute second partial derivatives and the Hessian matrix, and know when the mixed partial derivatives agree;
- work with the classes $C^k$ and $C^\infty$ of functions of several variables;
- write Taylor's formula of order two with the Hessian matrix, and estimate its error;
- write Taylor's formula of higher order with multi-indices;
- compute Laplacians, test functions for harmonicity, and approximate the Laplacian on a grid.

## Prerequisites

From Chapter 4 you need the partial derivatives and the gradient (@def:partial-derivative, @def:gradient), the Jacobian matrix (@def:jacobian-matrix) and the class $C^1$ (@def:class-c1-rn, @thm:c1-implies-differentiable). From Chapter 5 you need the chain rule along a curve (@eq:chain-along-curve) and the segment method of @sec:chain-mvt. From N1 you need Taylor's theorem with the Lagrange remainder (@thm:taylor-lagrange), the classes $C^k$ in one variable (@def:class-ck), and the second derivative test (@thm:second-derivative-test). From A1 you need quadratic forms (@def:quadratic-form) and symmetric matrices (@def:symmetric-matrix).
