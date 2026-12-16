---
title: Conformal maps and Möbius transformations
---

A holomorphic function with a nonzero derivative keeps angles. Near a point $a$ it acts like multiplication by $f'(a)$, which turns the plane and scales it. So two curves that meet at $a$ at some angle go to two curves that meet at $f(a)$ at the same angle. Such maps are called conformal, and a conformal map of one region onto another lets us move a problem from a region where it is hard to a region where it is easy.

@fig:conf-opening shows a map of this kind that changed engineering. Joukowski's map $z \mapsto z + \frac1z$ takes circles about $0$ to ellipses. It takes a circle that passes through $-1$ and contains $1$ to a closed curve with a sharp edge, the profile of a wing. The flow of air past a circle is known in closed form, and the map carries it to the flow past the wing.

::: figure fig:conf-opening {fig=n5-conf-opening width=0.66 panels=2}
(a) Circles through $-1$ that contain $1$, with centres $0.1 + 0.1i$, $0.15 + 0.2i$ and $0.05 + 0.25i$, and the unit circle (dashed). (b) Their images under the Joukowski map $J(z) = z + \frac1z$, which takes the unit circle to the segment $[-2, 2]$ and the three circles to wing profiles. Since $J'(-1) = 0$, each profile has a sharp edge at $J(-1) = -2$.
:::

The simplest conformal maps of the extended plane are the Möbius transformations $z \mapsto \frac{az + b}{cz + d}$. They form a family that is closed under composition and inversion, and they correspond to $2 \times 2$ matrices. They take circles and lines to circles and lines, and one of them sends any three points to any three points. With them we find all the conformal maps of the disc onto itself, and the Schwarz lemma shows that there are no other ones. The lemma also gives a distance on the disc that no holomorphic map of the disc into itself can increase.

The second half of the chapter is a catalogue. Powers, the exponential, the sine and Joukowski's map take sectors, strips and half strips to half planes and discs. The Schwarz-Christoffel formula maps the half plane onto polygons, and a program computes the map onto a rectangle. The last section moves harmonic functions and the Dirichlet problem from one region to another.

## Goals

After this chapter you can:

- decide where a map is conformal, and explain why a holomorphic map with $f'(a) \ne 0$ keeps angles;
- compute with Möbius transformations as matrices, find the map that sends three points to three points, and use the cross-ratio and symmetric points;
- write down the conformal maps of the disc and the half plane onto themselves, and prove the Schwarz lemma and the Schwarz-Pick lemma;
- classify a Möbius map by its trace, and describe its iterates;
- build conformal maps of sectors, strips, half discs and polygons, and use them to solve Dirichlet problems.

## Prerequisites

From Chapter 1 you need the [[extended-complex-plane]] and the [[riemann-sphere]] (@def:hol-extended-plane, @thm:hol-stereographic-circles), the Cauchy-Riemann equations (@thm:hol-cauchy-riemann) and the Wirtinger derivatives (@def:hol-wirtinger). From Chapter 2 you need the exponential, the logarithm and powers (@prop:cps-exp-strip, @def:cps-principal-log, @def:cps-power). From Chapter 4 you need the maximum modulus principle (@thm:cif-maximum-modulus, @cor:cif-maximum-boundary) and power series of holomorphic functions (@thm:cif-analytic). From N2 you need the [[jacobian-matrix]], the inverse function theorem (@thm:inverse-function) and [[harmonic-function]] (@def:harmonic). From A1 you need $2 \times 2$ matrices, their products and the [[determinant]].
