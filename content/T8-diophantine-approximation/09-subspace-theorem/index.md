---
title: Schmidt's subspace theorem
---

Roth's theorem bounds a product of two linear forms at integer points. Schmidt's subspace theorem bounds a product of $n$ forms in $n$ variables: the points where it is less than $\lvert x\rvert^{-\delta}$ lie in finitely many proper subspaces. It gives the best exponents for simultaneous approximation to algebraic numbers, finiteness for norm form equations, and transcendence for irrational numbers with long repeated blocks of digits. @fig:dsub-planes shows an example: nearly all the small values lie in three planes.

::: figure fig:dsub-planes {fig=t8-dsub-planes width=0.85}
The $24$ integer points $u = (x, y, z)$ with $\lvert u\rvert = \max(\lvert x\rvert, \lvert y\rvert, \lvert z\rvert) \leq 60$ and $\lvert u\rvert\,\lvert L_1L_2L_3(u)\rvert < 1$ for the three forms $x + \sqrt2\,y + \sqrt3\,z$, $x + \sqrt2\,y - \sqrt3\,z$ and $x - \sqrt2\,y - \sqrt3\,z$. Twenty of them lie in the planes $x = 0$, $y = 0$ and $z = 0$, drawn in grey. The other four lie on two lines, drawn dashed.
:::

We prove the theorem for $n = 3$ with a convex body that changes with a parameter $Q$, the polynomial of Roth in blocks of variables, and Roth's lemma for hyperplanes. For $n \geq 4$ and for finitely many places we state it.

## Goals

After this chapter you can:

- reduce the theorem to its parametric form, and compute the minima of the bodies;
- compute the height of a rational hyperplane;
- follow the proof for $n = 3$ with the choices in the right order;
- use the theorem for approximation, norm forms and digits.

## Prerequisites

From Chapter 1 you need successive minima (@def:dgeo-successive-minima), Minkowski's second theorem (@thm:dgeo-second-theorem) and polar bodies (@prop:dgeo-polar). From Chapter 5 you need Siegel's lemma in a number field (@cor:dgsc-siegel-number-field) and Liouville's inequality (@lem:dgsc-liouville). From Chapter 7 you need the lattice of a kernel (@prop:dsie-kernel-lattice), and from Chapter 8 Roth's theorem (@thm:drot-roth) and Roth's lemma (@thm:drot-roth-lemma).
