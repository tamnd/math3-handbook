---
title: The Cartan-Hadamard theorem
---

Start at the middle of a saddle and walk straight ahead for the length $2$, in each direction. The ends of these walks form a closed curve of length $15.76$. In the plane the same walks end on a circle of length $4\pi \approx 12.57$. @fig:chad-opening shows both. The curvature tensor has the sign $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$, so spheres have $K > 0$ and saddles have $K < 0$.

::: figure fig:chad-opening {fig=g8-chad-opening width=1.0}
(a) The surface $z = \frac{1}{2}(x^2 - y^2)$ with $16$ geodesics of length $2$ from the origin, and the closed curve of all such ends. (b) The same directions in the plane. The curve in (a) is longer than the circle in (b), because $K < 0$ pushes the geodesics apart.
:::

On a sphere the geodesics from a point meet again, and this limits the size and the shape of the manifold. If $K \le 0$ everywhere, the geodesics from a point never come together by the curvature. If two of them meet, only the topology can be the reason. The theorem of Cartan and Hadamard makes this exact: the exponential map $\exp_p \colon T_pM \to M$ is a covering. So the universal cover is $\mathbb{R}^n$ as a manifold, and all of the topology is in the fundamental group.

Sections 8.1 and 8.2 prove the theorem. Sections 8.3 and 8.4 treat simply connected manifolds with $K \le 0$: their distance is convex, and their triangles are thinner than triangles in the plane. This gives fixed points of compact groups (8.5) and the axes of isometries (8.6). Section 8.7 draws a conclusion on the group: if $M$ is compact and $K < 0$, elements of $\pi_1(M)$ commute only if they lie in one cyclic group. Section 8.8 adds points at infinity, and Section 8.9 computes triangles and centres.

## Goals

After this chapter you can:

- prove that $\exp_p$ is a covering map if $K \le 0$;
- show that a given manifold has no metric with $K \le 0$, or none with $K < 0$;
- prove that the distance of two geodesics is a convex function of the time;
- compare a triangle with a triangle in the plane, and say when both are equal;
- find a fixed point of a compact group of isometries;
- find the axis of an isometry, and flat strips between two axes;
- describe the points at infinity of a manifold by rays;
- solve triangles in $\mathbb{H}^2$, and compute the centre of a finite set with a bound for the error.

## Prerequisites

Chapter 5 of this book: Jacobi fields for $K \le 0$, the derivative of $\exp_p$ and the volume density. Chapter 6: the theorem of Hopf and Rinow, local isometries as coverings, [[geodesic-ray|rays]], and shortest closed geodesics. Chapters 2 and 4: the connection and the curvature of a product. Chapter 3: the first variation. Chapter 1: the models of $\mathbb{H}^n$. From G3: the area of a hyperbolic triangle. From G5: coverings, deck transformations, and the homology of spheres and of closed manifolds.
