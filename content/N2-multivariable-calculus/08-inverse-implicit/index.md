---
title: The inverse and implicit function theorems
---

A linear map of $\mathbb{R}^n$ to itself has an inverse exactly when its determinant is not zero. A differentiable map looks like a linear map on a small scale: near a point $\mathbf{a}$, the map $\mathbf{f}$ is close to the affine map $\mathbf{f}(\mathbf{a}) + D\mathbf{f}(\mathbf{a})(\mathbf{x} - \mathbf{a})$. So we expect that $\mathbf{f}$ has an inverse near $\mathbf{a}$ when the matrix $D\mathbf{f}(\mathbf{a})$ is invertible. @fig:inv-ift-grid shows this for the map that squares a complex number: a small grid near $\mathbf{a}$ goes to a curved grid. This curved grid is close to the image of the same grid under the linear approximation.

::: figure fig:inv-ift-grid {fig=n2-ift-grid width=0.95}
The map $\mathbf{f}(x, y) = (x^2 - y^2, 2xy)$ near $\mathbf{a} = (1, 0.5)$. (a) A square grid around $\mathbf{a}$. (b) Its image under $\mathbf{f}$, a curved grid around $\mathbf{f}(\mathbf{a}) = (0.75, 1)$, over the image of the same grid under the affine approximation $\mathbf{f}(\mathbf{a}) + D\mathbf{f}(\mathbf{a})(\mathbf{x} - \mathbf{a})$ (dashed). Near $\mathbf{f}(\mathbf{a})$ the two grids almost agree.
:::

The inverse function theorem makes this expectation precise. Its proof needs a tool to solve equations, and we take the contraction principle of N1 and move it to $\mathbb{R}^n$. The proof also gives a method: it finds the solution of $\mathbf{f}(\mathbf{x}) = \mathbf{y}$ as the limit of a sequence.

The implicit function theorem answers a related question. When does an equation $F(x, y) = 0$ define $y$ as a function of $x$? The circle $x^2 + y^2 = 1$ is the graph of $\sqrt{1 - x^2}$ near $(0.6, 0.8)$, but near $(1, 0)$ it is not the graph of any function of $x$. The theorem says that the partial derivative $F_y$ decides: where it is not zero, the equation defines $y$ as a differentiable function of $x$. In several variables, $m$ equations in $n$ unknowns define $m$ of the unknowns as functions of the others, when the right $m \times m$ block of the Jacobian matrix is invertible. Then a level set is, near each of its points, the graph of a function, and its tangent space is the kernel of a matrix.

The last section turns the idea of local linearity into an algorithm. Newton's method solves a system of $n$ equations in $n$ unknowns by a sequence of linear systems, and near a solution the number of correct digits doubles at each step.

## Goals

After this chapter you can:

- decide with the Jacobian determinant whether a map is invertible near a point, and compute the derivative of the local inverse;
- explain why a map can be invertible near each point of its domain without being one to one;
- use the contraction principle in $\mathbb{R}^n$ to solve equations and to bound the error of an approximation;
- prove the inverse function theorem by contraction, and derive the implicit function theorem from it;
- decide which variables an equation or a system defines as functions of the others, and compute the derivatives of these implicit functions;
- recognize regular values, and describe the tangent space of a level set as the kernel of a Jacobian matrix;
- solve systems of nonlinear equations by Newton's method, and explain its quadratic convergence.

## Prerequisites

From Chapter 1 you need the operator norm (@def:operator-norm, @prop:rn-operator-norm-rules). From Chapter 2 you need open and closed sets, and the completeness of $\mathbb{R}^n$ (@def:open-set, @def:closed-set, @prop:top-cauchy-complete, @prop:top-closed-sequences). From Chapters 4 and 5 you need the total derivative, the Jacobian matrix, the class $C^1$, the chain rule and the mean value inequality (@def:total-derivative, @def:jacobian-matrix, @def:class-c1-rn, @thm:chain-rule-rn, @thm:mean-value-inequality). From N1 you need the contraction mapping theorem and Newton's method in one variable (@thm:contraction-fixed-point, @alg:newton). From A1 you need invertible matrices, the kernel and the LU factorization (@thm:invertible-matrix, @def:kernel, @alg:lu).
