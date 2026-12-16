---
title: Cauchy's integral formula and its consequences
---

Let $f$ be holomorphic on a neighbourhood of the closed unit disc, and let $z$ be a point inside the unit circle. Cauchy's theorem, applied to the quotient $f(\zeta)/(\zeta - z)$, gives the value $f(z)$ as an integral over the circle. The integral is a mean of the values of $f$ on the circle with the weights $1/(\zeta - z)$, and @fig:cif-opening shows these weights. At the centre all points of the circle count equally. Near the circle the closest values count most.

::: figure fig:cif-opening {fig=n5-cif-opening width=1}
(a) The unit circle and three points $z = 0$, $0.5$ and $0.8$ inside it. (b) For $\zeta = e^{it}$, the formula multiplies $f(\zeta) \, d\zeta$ by $1/(\zeta - z)$, whose modulus is shown for the three points. For $z = 0$ all points of the circle count equally. As $z$ moves towards the circle, the values of $f$ near $z$ count more, up to $1/(1 - z)$, and those on the far side count less.
:::

This one formula changes the theory. The variable $z$ appears only in the factor $1/(\zeta - z)$, and that factor is a geometric series in $z$. So a holomorphic function has derivatives of all orders and a Taylor series on every disc in its domain. The bound on the integral gives bounds on all the derivatives. From these come Liouville's theorem, a proof of the fundamental theorem of algebra, the isolation of zeros, the identity theorem and the maximum modulus principle. The chapter ends with Dixon's proof of Cauchy's theorem for cycles and with a program that computes Taylor coefficients from values on a circle.

## Goals

After this chapter you can:

- compute integrals of the form $\oint f(\zeta) (\zeta - z)^{-n-1} \, d\zeta$ with Cauchy's formula for $f$ and its derivatives;
- prove that a holomorphic function is analytic, and find the radius of its Taylor series from the distance to the nearest singular point;
- use Cauchy's estimates to prove Liouville's theorem and its polynomial form, and prove the fundamental theorem of algebra;
- prove that a function is holomorphic with Morera's theorem, and that a locally uniform limit of holomorphic functions is holomorphic;
- find the order of a zero, and use the identity theorem to extend identities from the real line to the plane;
- locate the maximum and minimum of $|f|$ on a compact set with the maximum modulus principle;
- state and prove Cauchy's theorem and formula for cycles with Dixon's argument;
- compute Taylor coefficients with the discrete Cauchy formula, and choose the radius and the number of points from the aliasing and the rounding error.

## Prerequisites

From Chapter 3 you need contour integrals and their estimate, Cauchy's theorem on a disc with one exceptional point, Goursat's theorem and the index of a curve (@thm:cint-estimate, @thm:cint-cauchy-disc, @thm:cint-goursat, @def:cint-index, @thm:cint-index-integer, @thm:cint-general). From Chapter 2 you need power series and their derivatives (@thm:cps-holomorphic, @prop:cps-m-test). From Chapter 1 you need holomorphic functions and the Cauchy-Riemann equations (@def:hol-holomorphic, @thm:hol-cauchy-riemann). From N3 you need compactness, connectedness and uniform convergence (@thm:cpt-heine-borel, @def:mcon-connected, @thm:mcont-heine-cantor, @def:nsp-uniform-convergence, @thm:nsp-uniform-limit).
