---
title: Notes
---

## History

Cartier defined an algebraic group as a representable functor from commutative algebras to groups at the colloquium of Brussels in 1962 [@cartier1962]. In the same lecture he described the duality of which Cartier duality is the finite case. Andruskiewitsch and Ferrer Santos describe both points [@andruskiewitsch2009, Section 3.2]. In a footnote Cartier announced that a group scheme of finite type in characteristic $0$ is reduced [@milne2015a, Aside 3.45]. He only hinted at the proof; [@milne2015a, Aside 3.44] sketches the proof through the graded ring at $e$ that Section 1.6 follows.

The language of functors became the standard frame through the seminar of Demazure and Grothendieck of 1962 to 1964, published in 1970 [@demazuregrothendieck1970], and the book of Demazure and Gabriel of 1970 [@demazuregabriel1970]. In both a group scheme need not be smooth.

## Mathlib

In Mathlib [@mathlib2026] a Hopf algebra is `HopfAlgebra`, the category of commutative Hopf algebras is `CommHopfAlgCat`, and `AlgebraicGeometry.hopfSpec` sends a commutative Hopf algebra to its group scheme. The Hopf algebras of a group algebra and of the Laurent polynomials are `MonoidAlgebra.instHopfAlgebra` and `LaurentPolynomial.instHopfAlgebra`. Mathlib has no Lie algebra of a group scheme, no Frobenius kernel and no Cartier dual.

## Other books

[@milne2017] treats algebraic groups as group schemes of finite type over a field, and its preliminary version [@milne2015a] is free; it treats Cartier duality in Chapter 13 and quotients in Chapter 7. [@demazuregabriel1970] uses the language of functors of this chapter, and [@demazuregrothendieck1970] is the first volume of SGA 3, on group schemes over a base scheme.
