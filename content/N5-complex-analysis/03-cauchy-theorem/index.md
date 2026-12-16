---
title: Integrals along curves and Cauchy's theorem
---

A function of a complex variable can be integrated along a curve in the plane. The integral of $1/z$ along a circle about $0$ is $2\pi i$, and the integral of $z^2$ along the same circle is $0$. Cauchy's theorem explains the difference. The integral of a holomorphic function along a closed curve is $0$ when the curve can shrink to a point inside the region where the function is holomorphic, and $1/z$ is not defined at $0$. @fig:cint-opening shows a closed curve and three points. The integral of $1/(z - a)$ along the curve, divided by $2\pi i$, counts how often the curve goes around $a$, with a sign for the direction.

::: figure fig:cint-opening {fig=n5-cint-opening width=0.55}
The figure eight $\gamma(t) = \frac32 \sin t + \frac{i}{2} \sin 2t$, $0 \le t \le 2\pi$, and three points. It runs once around $a_1 = -0.75$ counterclockwise, once around $a_2 = 0.75$ clockwise, and not around $a_3 = 1 + i$. The numbers $\frac{1}{2\pi i} \oint_\gamma \frac{dz}{z - a_k}$ are $1$, $-1$ and $0$, the indices of the curve about the three points.
:::

The chapter builds the theory in the order of its proofs. First come curves and the integral along them, which is a pair of line integrals of N2, Chapter 12. A function with a primitive has the integral $0$ along every closed curve. Goursat's theorem shows that a holomorphic function has the integral $0$ along the boundary of every triangle. From triangles we pass to discs and star-shaped regions, where every holomorphic function has a primitive. This is Cauchy's theorem in its first form.

Two notions then measure how a curve sits in a region. The index of a closed curve about a point is the winding number of N2, Chapter 12, written as a contour integral. A homotopy deforms one closed curve into another inside the region. Homotopic curves give equal integrals, and on a simply connected region every holomorphic function has a primitive and, if it has no zeros, a logarithm. The last section states the general form of Cauchy's theorem for sums of closed curves, which Chapter 4 proves.

Two programs come with the chapter. One computes integrals over circles by the trapezoid rule, and the other computes the index of a polygon about a point.

## Goals

After this chapter you can:

- compute contour integrals from the definition or from a primitive, and bound them by the length estimate;
- prove Goursat's theorem for triangles by subdivision, and Cauchy's theorem for discs and star-shaped regions;
- compute the index of a closed curve about a point, and use homotopy to move curves of integration;
- find primitives, logarithms and square roots of holomorphic functions on simply connected regions;
- compute contour integrals over circles with the trapezoid rule, and estimate its error.

## Prerequisites

From N2 you need piecewise smooth curves and line integrals (@def:piecewise-smooth-curve, @def:line-integral-vector, @thm:line-integral-reparametrization), the gradient theorem and star-shaped sets (@thm:gradient-theorem, @def:star-shaped), the winding number (@def:winding-number, @thm:winding-integer) and Green's theorem (@thm:green-general). From N3 you need Cantor's intersection theorem (@thm:cmpl-cantor-intersection), compact sets and uniform continuity (@thm:mcont-extreme-value, @thm:mcont-heine-cantor), the Lebesgue number lemma (@thm:cpt-lebesgue-number) and the components of an open set (@thm:mcon-components). From Chapter 1 you need the [[complex-derivative]], the [[holomorphic-function]] and the [[cauchy-riemann-equations]] (@def:hol-holomorphic, @thm:hol-cauchy-riemann). From Chapter 2 you need power series and the complex exponential (@thm:cps-holomorphic, @thm:cps-exp-periodic), and logarithms (@def:cps-branch-log).
