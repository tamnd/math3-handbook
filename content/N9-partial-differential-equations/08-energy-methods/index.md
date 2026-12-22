---
title: "Energy methods and uniqueness"
---

A hot rod and a stretched string start with the same shape, and the ends of both are held at $0$. The rod cools and forgets its shape. The string swings, and without friction it swings for ever. One number tells the two apart. For the rod it is the integral of $u^2$, for the string the sum of its kinetic and its elastic energy. @fig:pne-opening shows both numbers. The first one falls at once, and the second one does not change.

::: figure fig:pne-opening {fig=n9-pne-opening width=0.75}
Two energies on the interval $(0, 1)$ with the values $0$ at the ends, each divided by its value at $t = 0$. The start is $g(x) = \sin \pi x + \frac12 \sin 3\pi x$. The heat equation $u_t = u_{xx}$ gives $\frac12 \int_0^1 u^2 \, dx$, and the wave equation $u_{tt} = u_{xx}$ with $u_t = 0$ at $t = 0$ gives $\frac12 \int_0^1 (u_t^2 + u_x^2) \, dx$.
:::

Such an integral is easy to compute from the equation, also when no formula for $u$ is known. It bounds the solution by its data. A solution with the data $0$ has the energy $0$, so it is $0$, and this proves that a problem has at most one solution. This chapter uses the idea for all three model equations, and always in the same way: multiply, integrate by parts, and look at the sign.

## Goals

After this chapter you can:

- prove uniqueness for the Dirichlet, Neumann and Robin problems, and for heat and waves on a bounded set;
- characterize a harmonic function as the function with the least Dirichlet integral, and say when this fails;
- find the minimum of an energy with the Riesz-Fréchet theorem;
- prove that waves have finite speed in every dimension, and that the Cauchy problem in $\mathbb{R}^3$ is well posed;
- bound the decay of heat and of damped waves, and prove that the past of a heat flow is unique;
- find the energy that a difference scheme keeps or loses.

## Prerequisites

From this book: the maximum principle for harmonic functions (Chapter 3), Kirchhoff's formula and the leapfrog scheme (Chapter 6), and the energy space with the eigenvalues of the Laplacian (Chapter 7). Sections 8.1, 8.4 and 8.5 do not use Chapter 7. From N6: differentiation under the integral (@thm:mct-parameter-derivative). From N7: the Riesz-Fréchet theorem (@thm:hilb-riesz-frechet).

$U$ is an open subset of $\mathbb{R}^n$, $n \ge 1$. If we use the outward unit normal $\nu$ or an integral over $\partial U$, then $U$ is bounded and $\partial U$ is smooth. For $n = 1$ this means a finite union of intervals at a positive distance from each other, and the integral over $\partial U$ is a sum over the end points. *Of class $C^k$ on $\bar U$* means: of class $C^k$ on an open set that contains $\bar U$. For $\bar U \times [0, T]$ and $\bar U \times (0, T]$ we take an open subset of $\mathbb{R}^{n+1}$ in the same way. The divergence theorem @eq:plp-divergence holds for such functions. For $\mathbb{R}^n \times [0, T]$ we keep the convention of Chapter 6: the derivatives for $0 < t < T$ extend to continuous functions for $0 \le t \le T$. Functions are real, and $\lVert \cdot \rVert$ and $\langle \cdot, \cdot \rangle$ belong to $L^2(U)$.
