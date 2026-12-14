---
title: Least squares
---

In Chapter 4 the system with the columns $\mathbf{a}_1 = (1, 1, 0)$ and $\mathbf{a}_2 = (0, 1, 1)$ and the right side $\mathbf{b} = (1, 0, 0)$ had no solution, because $\mathbf{b}$ is off the plane of the columns. This chapter finds the $\hat{\mathbf{x}}$ that comes closest. It is $\hat{\mathbf{x}} = (\tfrac23, -\tfrac13)$, and $A\hat{\mathbf{x}} = (\tfrac23, \tfrac13, -\tfrac13)$ is the foot of the perpendicular from $\mathbf{b}$ to the plane, as @fig:least-squares-opening shows. The rest $\mathbf{b} - A\hat{\mathbf{x}} = (\tfrac13, -\tfrac13, \tfrac13)$ has length $1/\sqrt3$, and no other $\mathbf{x}$ gives a shorter one.

::: figure fig:least-squares-opening {fig=a1-least-squares-opening width=0.7}
The system $A\mathbf{x} = \mathbf{b}$ with the columns $\mathbf{a}_1 = (1, 1, 0)$ and $\mathbf{a}_2 = (0, 1, 1)$ and $\mathbf{b} = (1, 0, 0)$ has no solution. The least squares solution $\hat{\mathbf{x}} = (\tfrac23, -\tfrac13)$ sends $A\hat{\mathbf{x}}$ to the projection $\mathbf{p}$ of $\mathbf{b}$ on $C(A)$, and the residual $\mathbf{r} = (\tfrac13, -\tfrac13, \tfrac13)$ is orthogonal to the plane.
:::

Data give systems of this kind all the time. Each measurement gives one equation, and there are more measurements than unknowns, so that the errors of the measurements can cancel. The equations then disagree a little, and no $\mathbf{x}$ satisfies all of them. The method of least squares takes the $\mathbf{x}$ that makes the sum of the squares of the errors as small as possible. In the language of Chapter 10 it projects $\mathbf{b}$ on the column space. This chapter derives the normal equations from that picture, fits lines, polynomials, circles and orbits to data, and solves the problem in a stable way with $A = QR$. It approximates functions by sums of sines and cosines with the same projections, and it ends with a first look at how errors in the data move the solution.

## Goals

After this chapter you can:

- explain what a least squares solution is, and why it is the projection of Chapter 10 in other words;
- write and solve the normal equations $A^{\mathsf T}A\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b}$, and decide when the solution is unique;
- fit a regression line, a polynomial, a circle or a conic to data points;
- solve a least squares problem with the factorization $A = QR$, and explain why a computer prefers it to the normal equations;
- find the best approximation of a sampled function by a sum of sines and cosines with Fourier coefficients;
- estimate how much an error in the data can change a least squares solution.

## Prerequisites

You need the [[inner-product|inner product]], the [[orthogonal-complement|orthogonal complement]], the [[orthogonal-projection|orthogonal projection]] and the [[projection-matrix|projection matrix]] of Chapter 10, with the best approximation theorem and the [[qr-factorization|QR factorization]]. From Chapters 3 to 5 you need the [[transpose]], the [[column-space|column space]], the [[null-space|null space]], [[linear-independence|linear independence]] and the [[rank-of-matrix|rank]]. @sec:normal-equations uses the [[determinant]] of Chapter 7 once, to measure areas.
