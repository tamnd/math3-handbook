---
title: Mixed volumes and Steiner's formula
---

Put a ball of radius $t$ around each point of the unit cube in $\mathbb{R}^3$. The union is the parallel body $Q + tB$, and its volume is
$$ \operatorname{vol}(Q + tB) = 1 + 6t + 3\pi t^2 + \frac{4\pi}{3} t^3 . $$
The body falls into the cube, six slabs on the faces, twelve quarters of a cylinder along the edges and eight eighths of a ball at the vertices, as in @fig:mixv-cube. So the coefficients $1$, $6$ and $3\pi$ measure the volume, the surface and the edges of the cube.

::: figure fig:mixv-cube {fig=g26-mixv-cube width=0.9}
(a) The square $Q = [0, 1]^2$ and $Q + tB$, cut into $Q$, four rectangles of area $t$ and four quarter discs. (b) The cube $Q = [0, 1]^3$ and, near one vertex, the parts of $Q + tB$: three slabs on the faces, three quarters of a cylinder along the edges and one eighth of a ball at the vertex.
:::

This chapter shows that the volume of $K + tB$ is a polynomial in $t$ for each convex body $K$. This is Steiner's formula. Its coefficients are special cases of the mixed volumes of Minkowski. For convex bodies $K_1, \dots, K_m$ the volume of $\lambda_1 K_1 + \dots + \lambda_m K_m$ is a homogeneous polynomial of degree $n$ in the numbers $\lambda_i \ge 0$, and the mixed volume $V(K_1, \dots, K_n)$ is one of its coefficients. We prove this first for polytopes, by induction on the dimension and the facets of a sum, and then for all bodies by a limit.

Mixed volumes have simple rules. They are symmetric, linear in each body, monotone and continuous, and they are positive exactly when the bodies contain segments in independent directions. For boxes they give the permanent of a matrix, and for sums of segments they give sums of determinants. They also count solutions: Bernstein's theorem, which we state without proof, bounds the number of common zeros of $n$ polynomials in $n$ variables by a mixed volume of their Newton polytopes.

The mixed volume $V(K_1, \dots, K_{n-1}, L)$ is an integral of $h_L$ against a measure on the sphere, the mixed area measure. From it come the surface area of every convex body and the intrinsic volumes. It also gives the formula of Cauchy for the mean area of a shadow and the formula of Kubota for the mean volume of a projection. The last section computes the area measure of a smooth body from the second derivatives of its support function.

## Goals

After this chapter you can:

- compute the volume of a body from its facets, and show that the areas of the facets are balanced;
- prove that the volume of a sum of bodies is a polynomial, and find mixed volumes by alternating sums;
- use the rules for mixed volumes, decide when a mixed volume is positive, and prove Minkowski's first inequality;
- compute mixed volumes of boxes, of zonotopes and of polygons, and compare Bernstein's bound with the true number of zeros of a system;
- describe the mixed area measures and their values for polytopes and for the ball;
- compute the quermassintegrals and the intrinsic volumes of boxes, of polytopes and of the ball, and show that the intrinsic volumes do not depend on the space around the body;
- find the surface area and the intrinsic volumes as means of the volumes of projections;
- compute the volume and the mixed volumes of smooth bodies from the second derivatives of the support function.

## Prerequisites

From Chapter 1 of this book you need convex hulls, affine hulls and relative interiors (@prop:cvxh-combinations, @def:cvxh-affine-hull, @def:cvxh-relative-interior, @prop:cvxh-relative-interior) and the nearest point (@prop:cvxh-nearest). From Chapter 2 you need convex bodies, their sums and their support functions (@def:cbod-convex-body, @def:cbod-minkowski-sum, @def:cbod-support-function, @def:cbod-width, @thm:cbod-support, @prop:cbod-support-rules, @cor:cbod-cancellation). You also need the distance of bodies and the continuity of the volume (@prop:cbod-metric, @prop:cbod-volume), approximation by polytopes and by smooth bodies (@thm:cbod-polytopes, @thm:cbod-smooth-approximation, @prop:cbod-differences), and the faces of a sum (@cor:cbod-face-sum, @cor:cbod-gradient). From Chapter 3 you need polytopes, their faces and facets (@thm:pltp-main, @def:pltp-face, @prop:pltp-faces, @thm:pltp-facets), the faces of a sum (@prop:pltp-sum) and zonotopes (@def:pltp-zonotope, @prop:pltp-zonotope). From Chapter 5 you need the first variation of the volume (@thm:brmk-first) and the Minkowski content (@def:brmk-content).

From N2 you need the volume of the ball (@thm:volume-ball), Euler's rule for homogeneous functions (@prop:euler-homogeneous) and the inverse function theorem (@thm:inverse-function). From N3 you need the theorem of Stone and Weierstrass (@thm:sw-stone-weierstrass). From N6 you need Lebesgue measure and its dilations (@prop:omeas-dilation), the convergence theorems (@thm:mct-monotone, @thm:mct-dominated) and the theorems of Tonelli and Fubini (@thm:fub-tonelli, @thm:fub-fubini). You also need changes of variables (@thm:cvar-linear, @prop:cvar-rotation, @thm:cvar-change-of-variables) and the surface measure of the sphere and polar coordinates (@def:cvar-surface-measure, @thm:cvar-polar, @prop:cvar-sphere-area), and the theorem of Riesz with its supplements (@thm:rmk-riesz, @thm:rmk-regular, @def:rmk-weak-convergence). Sections 6.6 and 6.8 use the Haar measure of the group of rotations (@def:rmk-haar, @thm:rmk-haar).
