---
title: De Rham cohomology
---

A closed form that is not exact detects a hole. The angle form on the circle, the forms $d\theta$ and $d\varphi$ on the torus and the area form on the sphere are closed. Stokes's theorem shows that none of them is exact, since each has a nonzero integral over a closed curve or surface. De Rham cohomology is the vector space of the closed forms modulo the exact forms. Its dimensions, the Betti numbers, count the holes of each dimension. @fig:drc-opening shows the three examples.

::: figure fig:drc-opening {fig=g4-drc-opening width=1.0}
Closed forms that are not exact. (a) The circle with the angle form $d\theta$, drawn as tick marks of equal angle, and its integral $2\pi$. (b) The torus with its two loops $a$ and $b$. The forms $d\theta$ and $d\varphi$ have the integrals $2\pi$ and $0$ over $a$, and $0$ and $2\pi$ over $b$. (c) The sphere with the outward flux of the inverse square field, whose $2$-form has the integral $4\pi$ over each sphere about the origin.
:::

Section 10.1 defines the de Rham groups, the induced maps and the product of classes, and computes the circle. Section 10.2 proves that homotopic maps induce the same maps, with a homotopy operator, and derives the Poincaré lemma. Section 10.3 builds the Mayer-Vietoris sequence of a union of two open sets, and computes its connecting map for the circle. Section 10.4 computes the spheres and the torus and defines the Betti numbers and the Euler characteristic.

Section 10.5 computes the projective spaces from the sphere and shows that the top degree detects orientability. Section 10.6 defines the degree of a map by integration, proves that it counts preimages with signs, and derives the hairy ball theorem and the fundamental theorem of algebra. Section 10.7 states de Rham's theorem, which identifies the de Rham groups with singular cohomology over $\mathbb{R}$, and Poincaré duality. Section 10.8 proves that the Euler characteristic $V - E + F$ of G3 is the alternating sum of the Betti numbers, and reads the Gauss-Bonnet theorem as an identity of classes.

## Goals

After this chapter you can:

- compute de Rham groups with the Poincaré lemma, homotopy invariance and the Mayer-Vietoris sequence;
- find the de Rham groups of spheres, tori, surfaces, projective spaces and open sets with holes;
- decide whether a closed form is exact, by its integrals over closed curves and surfaces;
- compute the degree of a map by integration and by counting preimages with signs;
- prove the hairy ball theorem and the fundamental theorem of algebra with the degree;
- state de Rham's theorem and Poincaré duality, and use them to check Betti numbers;
- compute Betti numbers of triangulated surfaces from boundary matrices, and degrees of maps of $S^2$, by computer.

## Prerequisites

Chapter 8: closed and exact forms, the pullback, and Cartan's formula. Chapter 9: orientations, integration and Stokes's theorem. Chapter 4: partitions of unity, smooth homotopies, Sard's theorem and the degree modulo $2$. From A2, quotient spaces and exact sequences. From N2, the Poincaré lemma and integration over chains of cubes. From G3, the Euler characteristic and the Gauss-Bonnet theorem, for @sec:drc-link-g3.
