---
title: Notes
---

## History

The theorem of this chapter carries the name of George Green, but his essay of 1828 does not contain it [@green1828]. Green proved an identity in space for two functions $u$ and $v$ and their Laplacians, the space form of @exr:green-identities, and he used it to study electric and magnetic potentials. The essay was printed privately in Nottingham and was almost unknown until William Thomson found it in 1845. The plane theorem appears first in a short note of Cauchy of 1846, without proof, as a tool for his theorem on the integrals of complex functions around closed curves [@cauchy1846]. Riemann proved it in his doctoral dissertation of 1851, with the method of this chapter: he integrated along lines parallel to an axis by the fundamental theorem of calculus [@riemann1851]. Katz tells this history and the history of the theorems of Gauss and Stokes of Chapter 15 [@katz1979].

Jordan stated and proved the curve theorem in his course of analysis of 1887 [@jordan1887]. For a long time his proof was thought to have gaps, and the proof of Veblen of 1905 was taken as the first complete one [@veblen1905]. In 2005 Hales checked a complete proof by computer, in the proof assistant HOL Light [@hales2007]. Pick found the formula of @exr:green-pick in 1899 [@pick1899].

## Where it goes

Chapter 14 defines surfaces and the integrals over them. Chapter 15 proves the two forms of Green's theorem in space: the circulation form becomes the theorem of Stokes and the flux form becomes the theorem of Gauss. Chapter 16 writes all of them as one statement, $\int_{\partial M} \omega = \int_M d\omega$, for differential forms. In complex analysis Green's theorem gives Cauchy's theorem: the integral of a holomorphic function around a closed curve is 0. Green's identities of @exr:green-identities are the start of the theory of the Laplace equation.

## Other books

[@spivak1965, Chapter 4] proves Stokes' theorem for chains of cubes, which contains Green's theorem for a rectangle and for regions that are images of rectangles. [@hubbard2015, Chapter 6] proves a general Stokes theorem for pieces with boundary of manifolds, which covers the regions of @thm:green-general. In Mathlib, the divergence theorem on a rectangle of the plane is `MeasureTheory.integral2_divergence_prod_of_hasFDerivAt` [@mathlib2026]; it is the flux form of @thm:green-rectangle. Mathlib has no Jordan curve theorem yet.
