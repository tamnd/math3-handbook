---
title: Laurent series and isolated singularities
---

The function $f(z) = 1/(z(z - 1))$ is holomorphic on the plane without the two points $0$ and $1$. No power series about $0$ can represent it, since it is not bounded near $0$. But a series with negative powers can. For $0 < |z| < 1$ we have $f(z) = -z^{-1} - 1 - z - z^2 - \cdots$, and for $|z| > 1$ we have $f(z) = z^{-2} + z^{-3} + \cdots$. Each series converges on a ring about the centre, and the ring ends at a point where $f$ is not defined. @fig:laur-opening shows the rings.

::: figure fig:laur-opening {fig=n5-laur-opening width=0.9}
Three rings where $f(z) = 1/(z(z - 1))$ is a sum of powers of $z - c$. (a) About $c = 0$: the punctured disc $0 < |z| < 1$ and the outside $|z| > 1$ of the unit circle, which passes through the point $1$. (b) About $c = 1$: the punctured disc $0 < |z - 1| < 1$. Each ring ends at the points $0$ and $1$, where $f$ is not defined.
:::

Such a series is a Laurent series. The first section shows that each holomorphic function on a ring is the sum of a Laurent series, with coefficients given by integrals over circles. The second section computes Laurent series from known power series. It finds the Bernoulli numbers as the coefficients of $z/(e^z - 1)$.

A point where a function is not defined, but where it is holomorphic on a small punctured disc, is an isolated singularity. The Laurent series on the punctured disc sorts these points into three types. At a removable singularity the function extends to a holomorphic function. At a pole it tends to $\infty$ like a power of $1/(z - a)$. At an essential singularity its values come near every complex number. The point $\infty$ fits into the same scheme. As a consequence, a function that is meromorphic on the whole Riemann sphere is a rational function, and the proof gives its partial fractions.

## Goals

After this chapter you can:

- find the Laurent series of a function on each ring where it is holomorphic, and find its coefficients as integrals;
- decide whether an isolated singularity is removable, a pole or essential, and find the order of a pole;
- use the theorems of Riemann and of Casorati and Weierstrass to find the behaviour of a function near a singularity;
- find the singularity of a function at $\infty$, and write a rational function as a polynomial plus its principal parts;
- compute Laurent coefficients from values on a circle with the trapezoid rule.

## Prerequisites

From N1 you need the geometric series and partial fractions (@thm:partial-fractions). From Chapter 2 you need power series and their discs of convergence (@thm:cps-cauchy-hadamard, @thm:cps-holomorphic), and the exponential and the sine (@thm:cps-exp-periodic). From Chapter 3 you need integrals over circles (@prop:cint-circle-powers), the length estimate (@thm:cint-estimate) and the limit of integrals of a uniform limit (@prop:cint-uniform-limit). From Chapter 4 you need [[cauchy-integral-formula]] on an annulus (@eq:cif-annulus), the Taylor series of a holomorphic function (@thm:cif-analytic), the [[order-of-zero]] (@def:cif-order-of-zero, @prop:cif-factor) and [[liouville-theorem]] (@thm:cif-liouville).
