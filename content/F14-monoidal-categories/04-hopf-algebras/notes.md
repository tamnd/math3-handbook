---
title: Notes
---

## History

In 1941 Hopf studied closed oriented manifolds with a continuous product for which the left and the right multiplications have a nonzero degree [@hopf1941]. He proved that the rational homology ring of such a manifold is that of a product of spheres of odd dimension. In modern words, the product of the manifold gives a coproduct on its cohomology. Milnor and Moore studied the structure of graded Hopf algebras in 1965 [@milnormoore1965]. In 1969 Larson and Sweedler proved that a finite-dimensional Hopf algebra has a nondegenerate associative bilinear form [@larsonsweedler1969], so it is a Frobenius algebra. Taft built his examples in 1971, to show that the antipode can have any even order from 4 on [@taft1971]. They contain Sweedler's algebra as the smallest case.

## Where it goes

Chapter 9 treats the modules and comodules of a Hopf algebra, with their tensor products and duals, and proves the theorem of Larson and Sweedler. In Section 11.2 commutative Hopf algebras are the functions on affine group schemes.

## Mathlib

Mathlib [@mathlib2026] has the classes `Coalgebra`, `Bialgebra` and `HopfAlgebra`, the predicates `IsGroupLikeElem` and `Bialgebra.IsPrimitiveElem`, and `MonObj`, `ComonObj`, `BimonObj` and `HopfObj` in a monoidal category. The independence of group-like elements is `linearIndepOn_isGroupLikeElem`, and part 2 of @thm:hpfm-antipode is `HopfAlgebra.antipode_mul_antidistrib`. A search for the name Taft found nothing.

## Other books

Montgomery [@montgomery1993] and Kassel [@kassel1995] treat Hopf algebras over a field. Joyal and Street [@joyalstreet1991b] connect them with monoidal categories. Heunen and Vicary [@heunenvicary2019] use Frobenius monoids and their pictures in quantum theory.
