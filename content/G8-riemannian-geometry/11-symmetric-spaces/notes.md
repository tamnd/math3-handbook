---
title: Notes
---

## History

Cartan [@cartan1926] studied the Riemannian spaces whose curvature is kept by parallel transport, and set out to find all that are not products. He writes that a problem of Schouten and himself on absolute parallelism led him to them. Levy had asked for these spaces independently and named only those of constant curvature. Cartan proves that such a space has a symmetry at each point, and the converse, which is @thm:rsym-parallel-curvature. One of his two methods uses the list of the simple real groups that he had made in 1914. The proof of @thm:rsym-maximal-flats goes back to Hunt's short note [@hunt1956b] on compact groups. Helgason's book [@helgason2001] is the standard account of the theory.

Karcher [@karcher2014] tells the history of the centre of mass. He reports that Cartan used minima of convex functions on manifolds of negative curvature much earlier. Grove and Karcher gave the construction in 1973 for small sets in general manifolds, and [@karcher1977] has better estimates. Moakher [@moakher2005] compares the two means of matrices: the arithmetic mean belongs to the Euclidean metric, and the geometric mean to the metric @eq:rsym-spd-metric.

## Where it goes

Chapter 12 finds the harmonic forms and the Killing fields of a compact manifold, and symmetric spaces are its test cases. The planned volume G30 studies quotients of the spaces of noncompact type with finite volume. G12 takes from here the maximal tori and the rank.

## Other books

[@helgason2001, Chapter IV] introduces symmetric spaces, Chapter V splits them, and Chapters VI and VII treat the noncompact and the compact type. [@oneill1983, Chapters 8 and 11] and [@petersen2016, Chapter 10] are shorter. [@milnor1963, Part IV] uses the symmetry for the geodesics of compact groups. [@kobayashinomizu1963] proves the theorem of de Rham.

Mathlib has Lie algebras as `LieAlgebra`, their homomorphisms as `LieHom`, and positive definite matrices as `Matrix.PosDef`. It does not yet have symmetric spaces [@mathlib2026].
