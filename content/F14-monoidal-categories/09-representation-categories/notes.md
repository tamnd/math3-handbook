---
title: Notes
---

## History

Larson and Sweedler proved the structure theorem for Hopf modules in 1969, and used it for the integrals of finite-dimensional Hopf algebras [@larsonsweedler1969]. Radford proved in 1976 that the antipode of such an algebra has finite order [@radford1976]. The theorem on $S^2$ in @sec:rphf-integrals is from two papers of Larson and Radford in 1988 [@larsonradford1988; @larsonradford1988b].

Tambara and Yamagami classified in 1998 the semisimple linear monoidal categories in which the simple objects are the elements of a finite abelian group and one more object [@tambarayamagami1998]. For the group $(\mathbb{Z}/2)^2$ and the complex numbers there are four of them. Three come from Hopf algebras of dimension 8: $\mathbb{C}[D_4]$, $\mathbb{C}[Q_8]$ and an algebra of Kac and Paljutkin. Etingof and Gelaki studied isocategorical groups in 2001 [@etingofgelaki2001].

## Where it goes

Chapter 10 finds a finite group again from its representations, with their tensor product, the flip and the forgetful functor. Chapter 11 does this for commutative Hopf algebras, and there @thm:rphf-finiteness is one of the first steps. Chapter 12 uses the braiding of @prop:rphf-super.

## Mathlib

Mathlib [@mathlib2026] has the categories `Rep` and `FDRep` of representations, characters in `RepresentationTheory/Character.lean`, Maschke's theorem in `RepresentationTheory/Maschke.lean`, and the classes `Coalgebra`, `Bialgebra` and `HopfAlgebra`. We found no comodules, Hopf modules, integrals of Hopf algebras or R-matrices there. @exr:rphf-lean builds the action on a tensor product.

## Other books

[@etingof2015] treats representation categories of Hopf algebras in Chapter 5 and quasitriangular Hopf algebras in Section 8.3. [@montgomery1993] is a survey of the algebra of Hopf algebras in ten chapters, with references for the longer proofs. [@kassel1995] treats the Yang-Baxter equation and universal R-matrices in Part Two, and then quantum groups and knots.
