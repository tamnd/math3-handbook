---
title: The argument principle and Rouché's theorem
---

Let $p(z) = z^3 - z + 1/2$, and let $z$ run once around the circle $|z| = 3/2$. The value $p(z)$ runs around the origin three times, as @fig:argp-opening shows. The three turns are no accident: $p$ has three zeros inside the circle. The argument principle of this chapter says that the number of turns of the image curve about $0$ is always the number of zeros inside the curve, minus the number of poles.

::: figure fig:argp-opening {fig=n5-argp-opening width=1}
(a) The circle $|z| = 3/2$ and the three zeros of $p(z) = z^3 - z + 1/2$ inside it. (b) The image of the circle under $p$, which winds three times about $0$ and stays outside the disc of radius $1.375$ about $0$.
:::

The proof is short, given the residue theorem, and the consequences are many. Rouché's theorem counts the zeros of a function by comparing it with a simpler one. The local form shows that a holomorphic function near a zero of order $m$ is an $m$-th power in a new coordinate, and the open mapping theorem follows. Hurwitz's theorem controls the zeros of limits, a tool for the Riemann mapping theorem of Chapter 10. The chapter ends with methods that count and compute zeros from values on a curve, and with the stability of polynomials.

## Goals

After this chapter you can:

- count the zeros minus the poles of a function inside a curve by the integral of $f'/f$ or by the change of the argument;
- count the zeros of a polynomial or another holomorphic function in a disc or an annulus with Rouché's theorem;
- prove the local form of a holomorphic function, the open mapping theorem and the holomorphy of the inverse of a univalent function;
- use Hurwitz's theorem on the zeros of limits and on limits of univalent functions;
- compute the zeros of a holomorphic function in a disc by power sums and Newton's identities, and count zeros in a polygon by the change of argument;
- decide the stability of a real polynomial from the change of argument along the imaginary axis or from the criterion of Routh and Hurwitz.

## Prerequisites

From Chapter 6 you need residues and the residue theorem (@def:res-residue, @thm:res-residue-theorem). From Chapter 5 you need poles, their orders and meromorphic functions (@def:laur-pole, @thm:laur-pole-order, @def:laur-meromorphic). From Chapter 4 you need the order of a zero, the isolation of zeros, the identity theorem and the theorem of Weierstrass on locally uniform limits (@prop:cif-factor, @prop:cif-zeros-isolated, @thm:cif-identity, @thm:cif-weierstrass). From Chapter 3 you need the index of a curve and the logarithm of a function without zeros (@def:cint-index, @thm:cint-index-integer, @cor:cint-log-simply-connected). From N3 you need compactness and the inverse function theorem (@thm:cpt-heine-borel, @thm:bder-inverse-function).
