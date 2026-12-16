---
title: Affine geometry
---

Put a weight of $1$ at the corner $A$ of a triangle, a weight of $1$ at $B$ and a weight of $2$ at $C$. The centre of mass of the three weights is the point $X = \tfrac14 A + \tfrac14 B + \tfrac12 C$ of @fig:afg-opening. This description of $X$ uses no lengths and no angles. If you move the triangle by a shear, the three weights still describe the image of $X$.

::: figure fig:afg-opening {fig=g2-afg-opening width=0.62}
Barycentric coordinates in a triangle $ABC$. On each line parallel to a side, one weight is fixed. The point $X$ has the weights $(1/4, 1/4, 1/2)$.
:::

Affine geometry drops distance and angle, and keeps lines, parallels and the ratios of parallel segments. The finite affine planes of @sec:hax-finite-models are models too. The tool is linear algebra: the difference of two points is a vector, and a weighted sum of points makes sense when the weights add up to $1$.

## Goals

After this chapter you can:

- find barycentric coordinates, affine spans and the dimension of a join;
- find the affine map that sends an affine basis to given points;
- prove the fundamental theorem of affine geometry over $\mathbb{R}$;
- prove the theorems of Ceva and Menelaus;
- prove the theorems of Radon and Helly, and compute the convex hull of points in the plane.

## Prerequisites

From A1 you need vector spaces, linear maps, bases and dimension, and the affine matrices of @sec:graphics (@prop:affine-matrix). From A3 you need the [[general-linear-group]] and the semidirect product of @sec:sdp-semidirect.
