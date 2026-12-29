---
title: Hyperbolic polynomials and hyperbolic programming
---

The determinant of a symmetric matrix $X - t I$ has only real roots in $t$. Many other polynomials share this property along one direction: products of linear forms, the Lorentz form $t^2 - \lVert x \rVert^2$, and the elementary symmetric polynomials. Such a polynomial is called hyperbolic, and its roots behave like eigenvalues. The points with all roots $\ge 0$ form a closed convex cone. For $x_1 x_2 x_3$ and its derivatives the cones are $\mathbb{R}^3_+$, a round cone and a half-space (@fig:hpbl-elementary). Gårding found this in 1959, and Güler showed in 1997 that these cones carry good barriers for interior point methods.

::: figure fig:hpbl-elementary {fig=c17-hpbl-elementary width=0.9}
The plane $x_1 + x_2 + x_3 = 1$ cuts the cone of $e_3$ in the triangle with corners $(1, 0, 0)$, $(0, 1, 0)$, $(0, 0, 1)$, and the cone of $e_2$ in the disc $x_1^2 + x_2^2 + x_3^2 \le 1$. The disc has centre $(\frac13, \frac13, \frac13)$ and radius $\sqrt{2/3}$, and its circle passes through the corners. The half-space of $e_1$ contains the whole plane.
:::

This chapter proves Gårding's theorem with its consequences: concave functions from roots, convex functions of the eigenvalues, nested derivative cones, exposed faces and the barrier $-\log p$. It ends with the question whether every such cone is a slice of a cone of positive semidefinite matrices. In three variables the answer is yes, by the theorem of Helton and Vinnikov, which is stated without proof. In general it is the generalized Lax conjecture.

The programs are in `examples/C17/hyperbolic/`.

## Goals

After this chapter you can:

- test whether a polynomial is hyperbolic in a direction, and compute the eigenvalues of a point;
- prove Gårding's theorem, that the hyperbolicity cone is convex and the same for each direction inside it;
- prove that $p^{1/m}$ is concave on the cone, and that convex symmetric functions of the eigenvalues are convex;
- use the derivative cones of $p$ and the multiplicity of a point, and prove that all faces of the cone are exposed;
- prove that $-\log p$ is a self-concordant barrier with parameter $m$, and write a hyperbolic program;
- write the determinant of a symmetric pencil for $e_{n-1}$, and state the theorems of Helton and Vinnikov and of Brändén and the generalized Lax conjecture.

## Prerequisites

From Chapter 8: spectrahedra and conic programs (@def:cprg-spectrahedron, @def:cprg-conic-program). From C4: separation (@thm:cvxs-separation), the Hessian test (@prop:cvxf-hessian-test), log-concave functions (@def:cvxf-log-concave), self-concordant functions (@def:ipm-self-concordant) and the barriers of linear and conic programs (@def:ipm-log-barrier, @prop:ipm-socp-barrier, @def:ipm-sdp). From N1 to N3: Rolle's theorem (@thm:rolle), the inequality of the means (@prop:lag-am-gm), Euler's identity (@prop:euler-homogeneous), the theorem of Bolzano and Weierstrass (@thm:bolzano-weierstrass-rn) and connected components (@def:mcon-component, @thm:mcon-components). From A1 and A2: the spectral theorem (@thm:spectral-real) and square roots of positive semidefinite matrices (@thm:spec-square-root).
