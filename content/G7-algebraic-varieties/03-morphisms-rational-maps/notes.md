---
title: Notes
---

## History

Around 1860 geometers knew transformations of the plane that are one-to-one at most points and send lines to conics through three fixed points. The map $\kappa$ of @prop:mrat-cremona is the standard example. From the work of two earlier authors it seemed that there is nothing more general than this. In 1863 Luigi Cremona pointed out that a composition of such maps is again one-to-one at most points, and that it sends lines to curves of a higher degree [@cremona1863]. He found two equations between the degree and the numbers of the common points of these curves. Now all birational maps of the plane to itself have his name.

Giuseppe Veronese described the geometry of spaces of any dimension by projections and sections. His paper is in volume 19 of Mathematische Annalen, issued in 1881 and usually cited as 1882 [@veronese1882]. The surface of the conics in $\mathbb{P}^5$ has his name. Corrado Segre studied in 1891 the varieties whose points stand for the pairs of points of two projective spaces [@segre1891]. Jacob Lüroth proved the theorem that we used in @cor:mrat-luroth in 1876 [@luroth1876]. For a long time it was not known whether unirational varieties of dimension $3$ over $\mathbb{C}$ are rational. Herbert Clemens and Phillip Griffiths gave a negative answer for smooth cubics in 1972 [@clemensgriffiths1972].

## Where it goes

Chapter 4 defines the dimension of a variety. It is the transcendence degree of the function field, so birational varieties have the same dimension. It also computes the dimensions of the preimages of points under a dominant morphism. Chapter 8 proves the statement of @exr:mrat-curve-extend for all smooth curves, and it studies the zeros and poles of rational functions on them. Chapter 9 replaces a point by the lines through it, and it splits the Cremona transformation into steps of this kind. Chapter 12 describes a variety by its regular functions, without a surrounding space.

T4 Elliptic Curves proves with the rational points of the curve that $y^2 = x^3 - x$ has no parametrization over $\mathbb{Q}$ (@thm:cubc-not-rational). It also shows that the points of such a curve form a group.

In Mathlib [@mathlib2026] the maps of this chapter exist for schemes, which generalize varieties. A rational map is `AlgebraicGeometry.Scheme.RationalMap`, and its domain of definition is `AlgebraicGeometry.Scheme.RationalMap.domain`. The function field is `AlgebraicGeometry.Scheme.functionField`. The theorem behind @thm:mrat-function-fields is `AlgebraicGeometry.Scheme.RationalMap.equivFunctionField`: a rational map from $X$ to $Y$ is the same as a map to $Y$ from the spectrum of the function field of $X$. The file `Mathlib/AlgebraicGeometry/ProjectiveSpectrum/Proper.lean` proves that a projective spectrum is proper over the spectrum of its part of degree $0$. This is the general form of @thm:mrat-complete.

## Other books

Shafarevich treats the same subjects in Chapter I, Sections 3 to 5, and also proves @thm:mrat-complete [@shafarevich2013]. Harris gives many examples: Lecture 2 has the Veronese and Segre maps, Lecture 3 has projections, and Lecture 7 has rational maps [@harris1992]. Section 2 of Reid's book contains the descent of @prop:mrat-cubic-not-rational, and his Sections 4 and 5 treat functions and birational maps [@reid1988]. Mumford's first chapter defines varieties by their rings of functions and proves completeness in the language that later leads to schemes [@mumford1999].
