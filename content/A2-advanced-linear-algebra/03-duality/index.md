---
title: Duality
---

A linear function $\varphi(x, y) = x + 2y$ on the plane is a measuring device. It takes a vector and returns a number. @fig:dual-opening draws it as a stack of parallel lines, the lines where $\varphi$ takes the values $\dots, -1, 0, 1, 2, \dots$. To read $\varphi(v)$, count the lines that the arrow $v$ crosses. These devices can be added and scaled, so they form a vector space of their own, the dual space $V^{*}$.

::: figure fig:dual-opening {fig=a2-dual-opening width=0.8}
The functional $\varphi(x, y) = x + 2y$ as its level lines $\varphi = k$ for the integers $k$. The arrow $v = (1, 1)$ ends on the line 3, so $\varphi(v) = 3$. The arrow $u = (2, -1)$ lies on the line 0, the kernel of $\varphi$, so $\varphi(u) = 0$.
:::

Duality turns questions about vectors into questions about the functions that measure them. A subspace becomes the set of measurements that are zero on it. A linear map $T$ becomes a map $T'$ that goes the other way. The transpose of a matrix, which A1 used as a formal operation on rows and columns, gets a meaning: it is the matrix of $T'$. With this view the equality of row rank and column rank has a short proof.

Duality is also a practical tool. Evaluation at a point, the integral over an interval and the trace of a matrix are all functionals. The last section shows that Lagrange interpolation is a dual basis, and that a quadrature rule such as Simpson's rule is a functional written in that basis.

## Goals

After this chapter you can:

- give examples of linear functionals and compute with them as rows;
- find the dual basis of a basis of $F^n$ from one inverse matrix;
- describe the map from $V$ to its double dual, and explain why it needs no basis and why it fails to be onto in infinite dimension;
- compute annihilators and use the formula $\dim W + \dim W^0 = \dim V$;
- define the dual map, find its matrix, and prove with it that row rank equals column rank;
- see Lagrange interpolation and quadrature rules as statements about a dual basis.

## Prerequisites

From A1 you need [[linear-map|linear maps]] and their [[matrix-of-map|matrices]] (Chapter 6), the [[transpose]] (Chapter 3), the [[row-space|row space]] and the theorem that row rank equals column rank (Chapter 5), and the [[trace]] (Chapter 8). From Chapter 1 you need [[hom-space|the space of linear maps]], bases of infinite-dimensional spaces and @thm:fld-free-on-basis. From Chapter 2 you need [[quotient-space|quotient spaces]] and the first isomorphism theorem. The last section uses the [[interpolating-polynomial>|interpolating polynomial]] and [[simpson-rule>|Simpson's rule]] from the volumes on functions and on calculus.
