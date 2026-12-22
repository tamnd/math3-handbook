---
title: Notes
---

## History

Poincaré worked in 1900 with infinitesimal transformations of a continuous group. He stated that the relations bring every polynomial in them to exactly one normal form [@poincare1900a]. His normal forms are the symmetric tensors of @exr:pbw-poincare. In 1937 Birkhoff and Witt proved the theorem for Lie algebras over a field, without a mention of the older work [@tonthattran1999]. Birkhoff rewrote words as in @alg:pbw-rewrite, and he showed that two ways of rewriting always meet again [@birkhoff1937]. Witt used the relations between the transpositions in the symmetric group. In the same paper he embedded the free Lie algebra in the free associative algebra and found the formula of Section 10.6 [@witt1937a]. Cartan and Eilenberg called it the Poincaré-Witt theorem in 1956, and the name with all three seems to come from Bourbaki in 1960 [@tonthattran1999]. Grivel tells this history in detail [@grivel2004].

## Where it goes

Chapter 11 uses the PBW basis to build the Verma modules, which are quotients of $U(L)$ by left ideals. A10 Homological Algebra uses it for the cohomology of Lie algebras.

In Mathlib [@mathlib2026] the algebra is `UniversalEnvelopingAlgebra`, with the map `UniversalEnvelopingAlgebra.ι`. @thm:pbw-universal is `UniversalEnvelopingAlgebra.lift`, with `UniversalEnvelopingAlgebra.ι_comp_lift` and `UniversalEnvelopingAlgebra.lift_unique`. The free Lie algebra is `FreeLieAlgebra`, with the universal property `FreeLieAlgebra.lift`. The first part of @thm:pbw-free-envelope is `FreeLieAlgebra.universalEnvelopingEquivFreeAlgebra`. @thm:pbw-theorem, @prop:pbw-witt and @prop:pbw-center-sl2 are not yet in Mathlib.

## Other books

[@humphreys1972, Chapter V] proves the PBW theorem in Section 17 with the same action on polynomials. It uses the theorem in Section 18 for the Serre relations. [@jacobson1962, Chapter V] treats the enveloping algebra and free Lie algebras over any field, with characteristic $p$.
