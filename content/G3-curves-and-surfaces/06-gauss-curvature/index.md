---
title: "Gauss curvature and mean curvature"
---

The shape operator of Chapter 5 is a self-adjoint map of each tangent plane. Its two eigenvalues, the principal curvatures, describe the bending of the surface in two directions. Two symmetric functions of them are often more useful than the pair: the [[determinant|determinant]] $K = k_1k_2$ and the half [[trace|trace]] $H = (k_1 + k_2)/2$. They are smooth where the principal curvatures are not, and their signs tell the shape of the surface near a point. @fig:gcv-opening shows a bump whose cap has $K > 0$ and whose skirt has $K < 0$.

::: figure fig:gcv-opening {fig=g3-gcv-opening width=0.75}
The bump $z = 1.8\,e^{-x^2 - y^2}$. The two colours show the sign of the Gauss curvature. On the cap it is positive and the points are elliptic. On the skirt it is negative and the points are hyperbolic. On the circle where they meet (thick) $K = 0$, and the points are parabolic.
:::

The number $K$ is the Gauss curvature and $H$ is the mean curvature. Gauss defined $K$ in a different way, as the ratio of the area swept out by the normals on the unit sphere to the area on the surface. This chapter proves that the two definitions agree. The mean curvature measures how the area of a surface changes when it moves along its normals, and Steiner's formula for parallel surfaces makes this exact. The last section defines both curvatures for a mesh of triangles, which is how a computer stores a surface, and measures how well they approximate the smooth ones.

## Goals

After this chapter you can:

- define the Gauss curvature and the mean curvature, compute them in a chart from the two fundamental forms, and find the principal curvatures from them;
- compute $K$ and $H$ for graphs and for surfaces of revolution, and use the sign of $K$ to describe the surface near a point;
- prove that $K$ is the limit of the ratio of the area of the Gauss image to the area, and compute total curvatures;
- prove that each compact surface has an elliptic point, and deduce that no compact surface has $K \le 0$ or $H = 0$ at all points;
- compute the curvatures of a parallel surface and use Steiner's formula for the area and the volume of a tube;
- compute the angle defect and the cotangent formula on a triangle mesh, and measure how fast they converge.

## Prerequisites

You need the shape operator (@def:gmap-shape-operator), the second fundamental form (@def:gmap-second-form), the principal curvatures (@def:gmap-principal-curvatures) and the formulas of @eq:gmap-det-trace from Chapter 5, and the area of a region (@def:ffm-area) from Chapter 4. From N2 you need the [[hessian-matrix|Hessian matrix]] with the second derivative test (@thm:second-derivative-test-rn), [[compact-set|compact sets]] with the extreme value theorem (@thm:extreme-value-rn) and the change of variables theorem (@thm:change-of-variables). From A1 you need the [[determinant|determinant]], the [[trace|trace]] and the [[characteristic-polynomial|characteristic polynomial]] of a $2 \times 2$ matrix.
