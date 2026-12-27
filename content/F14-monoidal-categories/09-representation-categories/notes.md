---
title: Notes
---

## History

Larson and Sweedler proved the structure theorem for Hopf modules in 1969, and used it for the integrals of finite-dimensional Hopf algebras [@larsonsweedler1969]. Radford proved in 1976 that the antipode of such an algebra has finite order [@radford1976]. The theorem on $S^2$ in @sec:rphf-integrals is from two papers of Larson and Radford in 1988. The first one assumes that $H$ and $H^*$ are semisimple [@larsonradford1988]. The second one shows that in characteristic 0 one of the two conditions is enough [@larsonradford1988b].

Tambara and Yamagami classified in 1998 the semisimple linear monoidal categories whose simple objects are the elements of a finite group and one more object $X$ [@tambarayamagami1998]. Here $X \otimes X$ is the sum of the elements of the group, and the group must be abelian. For the group $(\mathbb{Z}/2)^2$ and the complex numbers there are four of them. Three come from Hopf algebras of dimension 8: $\mathbb{C}[D_4]$, $\mathbb{C}[Q_8]$ and an algebra of Kac and Paljutkin. Etingof and Gelaki studied isocategorical groups in 2001 [@etingofgelaki2001].

## Where it goes

Chapter 10 finds a finite group again from its representations, with their tensor product, the flip and the forgetful functor. Chapter 11 does this for commutative Hopf algebras, and there @thm:rphf-finiteness is one of the first steps. Chapter 12 uses the braiding of @prop:rphf-super.

## Mathlib

Mathlib [@mathlib2026] has the categories `Rep` and `FDRep` of representations, characters in `RepresentationTheory/Character.lean`, Maschke's theorem in `RepresentationTheory/Maschke.lean`, and the classes `Coalgebra`, `Bialgebra` and `HopfAlgebra`. We found no comodules, Hopf modules, integrals of Hopf algebras or R-matrices there. @exr:rphf-lean builds the action on a tensor product.

## Other books

[@etingof2015] treats representation categories of Hopf algebras in Chapter 5 and quasitriangular Hopf algebras in Section 8.3. [@montgomery1993] is a survey of the algebra of Hopf algebras in ten chapters, with references for the longer proofs. [@kassel1995] treats the Yang-Baxter equation and universal R-matrices in Part Two, and knots and tensor categories in Part Three.
