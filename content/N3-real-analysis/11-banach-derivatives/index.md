---
title: Derivatives in normed spaces and the inverse function theorem
---

The derivative of a function at a point is the linear map that approximates the function near the point. N1 used this idea for functions of one variable, and the same words make sense for maps between normed spaces. @fig:bder-opening shows the complex square $z \mapsto z^2$ as a map of the plane. It sends a small square to a curved shape, and its derivative sends the square to a parallelogram that almost covers the curved shape. The two shapes differ by a remainder of size $|h|^2$, which is small compared with the size $|h|$ of the square.

::: figure fig:bder-opening {fig=n3-bder-opening width=0.8}
The map $f(x, y) = (x^2 - y^2, 2xy)$ near $a = (1, 0.5)$. (a) A square of side $0.5$ about $a$, with a grid. (b) Its image under $f$, and the parallelogram $f(a) + Df(a) h$, dashed, where $Df(a)$ has the matrix $\begin{pmatrix} 2 & -1 \\ 1 & 2 \end{pmatrix}$. At a corner of the square the two images differ by $|h|^2 = 0.125$.
:::

In a space of infinite dimension a linear map need not be continuous, so the definition asks for a bounded linear map. With this condition the rules of the calculus hold: the chain rule, the product rule and a mean value inequality. The mean value theorem with equality fails for maps into $\mathbb{R}^2$, and the inequality takes its place in all proofs.

The main result is the inverse function theorem in Banach spaces. A $C^1$ map whose derivative at a point has a bounded inverse is a bijection near that point, and its inverse is again $C^1$. The proof solves $f(x) = y$ with the contraction principle of Chapter 8. The implicit function theorem follows, and with it the smooth motion of a simple root of a polynomial when its coefficients move. The chapter ends with Newton's method, which converges quadratically in Banach spaces too. A program solves the boundary value problem $-u'' = e^u$, $u(0) = u(1) = 0$ on a grid, and finds its two solutions.

## Goals

After this chapter you can:

- decide whether a map between normed spaces is differentiable, and compute its derivative from the remainder;
- differentiate bounded linear and bilinear maps, integrals such as $\int_0^1 f^2$, the map $f \mapsto g \circ f$ and the inverse $A \mapsto A^{-1}$ of an operator;
- tell Gâteaux derivatives from Fréchet derivatives, and give a map with all directional derivatives at $0$ that is not continuous there;
- apply the chain rule and the mean value inequality, and show that a map with zero derivative on an open connected set is constant;
- prove the inverse and the implicit function theorems in Banach spaces with the contraction principle;
- prove the quadratic convergence of Newton's method, and solve a boundary value problem with it on a grid.

## Prerequisites

From Chapters 7 and 8 you need normed and Banach spaces, bounded linear maps and their norm, the space $C^1[a, b]$, the contraction principle and the Neumann series (@def:nsp-normed-space, @def:nsp-bounded-operator, @def:nsp-operator-norm, @thm:nsp-bounded-continuous, @prop:nsp-derivative-limit, @thm:cmap-banach, @prop:cmap-neumann). From Chapters 5 and 6 you need uniform continuity on compact sets and connected sets (@thm:mcont-heine-cantor, @def:mcon-connected). From N1 you need the derivative, little-o, the chain rule, the mean value theorem and Newton's method (@def:derivative, @def:little-o-at-point, @thm:chain-rule, @thm:mean-value, @thm:newton-quadratic).
