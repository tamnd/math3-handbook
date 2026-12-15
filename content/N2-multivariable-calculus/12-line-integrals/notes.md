---
title: Notes
---

## History

The test $\partial P / \partial y = \partial Q / \partial x$ for an exact expression $P \, dx + Q \, dy$ is older than vector fields. It appears in the papers of Clairaut of 1739 and 1740 on differential equations [@katz1981], where it decides if the equation $P \, dx + Q \, dy = 0$ has a solution of the form $f(x, y) = \text{const}$. Line integrals along curves became a tool of their own in the nineteenth century. Green, Cauchy and Riemann used them for integrals in the plane, and they are part of the potential theory of gravity and electricity. The word potential for a function whose gradient is a force goes back to Green in 1828 and to Gauss in 1840 [@green1828; @gauss1840].

The proof of @thm:poincare-lemma by the integral along segments from a centre is the standard proof of the Poincaré lemma for differential forms. Poincaré studied integrals of this kind over surfaces in his papers of 1886 and 1887 on double integrals [@poincare1887]. Vito Volterra stated and proved the lemma in $n$ dimensions in 1889 [@volterra1889; @samelson2001]. The angle field is the first example of a closed field that is not exact. The number of independent examples of this kind on an open set measures its holes, and this idea grew into the de Rham cohomology of the twentieth century.

Gauss's thesis of 1799 gave a proof of the fundamental theorem of algebra that rests on the geometry of plane curves [@gauss1799]. He looked at the curves on which the real part and the imaginary part of the polynomial are 0, far from the origin and inside a large circle, and argued that they must meet. Some steps about the behaviour of these curves were not proved, even by the standards of his time [@smale1981]. Alexander Ostrowski closed the gap in 1920 [@ostrowski1920]. The proof of @exr:li-fta, with the winding number and a homotopy of curves, is a modern form of the same idea. The thesis of 1799 is the first proof of Gauss. He gave two more proofs in 1816, by other methods, and a fourth proof in 1849, which returns to the curves of the first.

## Where it goes

Chapter 13 proves Green's theorem, which turns a line integral around the boundary of a plane region into a double integral over the region. It explains @exr:li-ellipse-circulation and @ex:li-square, and it computes the winding number of a simple closed curve. Chapters 14 and 15 integrate over surfaces and prove the theorems of Stokes and Gauss in space. Chapter 16 writes $P \, dx + Q \, dy$ as a differential form of degree 1, the closed fields of this chapter as closed forms, and the conservative fields as exact forms. A volume on complex analysis uses line integrals in the complex plane, and the winding number gives the argument principle and the theorem of residues. In topology, the winding number is the degree of a map of the circle to itself, and it shows that in the plane without a point some loops cannot be shrunk to a point.

## Other books

[@fulton1995, Part I] builds a first course in topology on the line integrals and winding numbers of plane sets, and proves the fundamental theorem of algebra and the Jordan curve theorem with them. [@spivak1965, Chapter 4] proves the Poincaré lemma for forms of all degrees on star-shaped sets, by the same integral along segments. [@munkres1991, Chapter 6] and [@hubbard2015, Chapter 6] treat line integrals as integrals of forms over curves and prove the lemma in the same way. Mathlib has the line integral of a $1$-form along a path as `curveIntegral`, and the derivative of an integral with respect to a parameter as `hasFDerivAt_integral_of_dominated_of_fderiv_le` [@mathlib2026].
