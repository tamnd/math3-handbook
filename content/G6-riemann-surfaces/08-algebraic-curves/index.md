---
title: Compact Riemann surfaces are algebraic curves
---

A smooth projective curve is a compact Riemann surface. This chapter proves the converse. Riemann-Roch gives enough meromorphic functions to embed a compact surface in a projective space (@fig:acrv-opening), and the image is the set of the common zeros of polynomials. The field of the meromorphic functions also determines the surface. So compact Riemann surfaces, smooth projective curves over $\mathbb{C}$ and certain fields are three forms of one theory.

::: figure fig:acrv-opening {fig=g6-acrv-opening width=1}
A surface of genus $2$ and part of its image. (a) The surface as a topological object. (b) The real points of the image of $y^2 = x^5 - 1$ under $(1 : x : x^2 : y)$, a curve in space. The gray curve is its projection to the bottom plane, an arc of the parabola with the points $(x, x^2)$.
:::

Section 8.1 looks at three known curves. Section 8.2 studies the field of the meromorphic functions. Section 8.3 embeds $X$ by a divisor of large degree, and Section 8.4 proves that the image is a smooth algebraic curve. Section 8.5 shows that surfaces and function fields determine each other. Section 8.6 studies the canonical map and the genus of plane curves, Section 8.7 the group law on cubics. Sections 8.8 and 8.9 are links to Galois theory and to elliptic curves.

## Goals

After this chapter you can:

- find a polynomial equation between two meromorphic functions, by hand and with the Go package `curves`;
- decide with dimensions whether a divisor gives an embedding;
- explain why the image of a compact Riemann surface in $\mathbb{P}^n$ is given by polynomials;
- pass from maps of surfaces to homomorphisms of function fields and back;
- describe the canonical map of a surface of genus at least $2$, and tell the hyperelliptic case from the others;
- find the genus of a plane curve from its degree and the numbers $\delta$ of its singular points;
- add points on a smooth cubic.

## Prerequisites

You need smooth plane curves (@def:rsurf-projective-curve), the degree of a map (@thm:brc-degree), hyperelliptic surfaces (@def:brc-hyperelliptic) and the surface of an algebraic function (@thm:brc-algebraic-function). You also need the degree of a differential (@thm:sdf-degree), the map of a linear system (@thm:divl-linear-system-map) and the Riemann-Roch theorem with its consequences (@thm:rroc-riemann-roch). Only Section 8.7 uses Chapter 7, namely Abel's theorem (@thm:ajac-abel) and @thm:ajac-genus-one. From A2 you need the degree of a field extension and the tower law (@thm:fld-tower), and from A4 the irreducible polynomials over a field of fractions (@prop:pring-irreducible-over-fraction-field).
