---
title: Notes
---

## History

Mac Lane looked for a duality that exchanges subgroups and quotient groups. In 1950 he defined abelian bicategories, an early form of the axioms of this chapter [@maclane1950]. Buchsbaum defined exact categories in 1955, with axioms close to those of an abelian category today [@buchsbaum1955].

Grothendieck gave the name abelian category in his Tôhoku paper of 1957 [@grothendieck1957]. He listed the axioms AB3 to AB5 on infinite sums of @exr:abc-grothendieck. He proved that a category with AB5 and a generator has enough injective objects, so that the sheaves of abelian groups on a space have derived functors.

The full embedding theorem appeared in 1964, in a paper by Mitchell [@mitchell1964] and in the book of Freyd [@freyd1964]. It turned the element chases of module theory into proofs for every small abelian category.

## Where it goes

Chapter 12 proves that the sheaves of abelian groups on a space form an abelian category, where the cokernel is not the cokernel of presheaves. The volume A6 proves the five lemma and the snake lemma for modules and builds tensor products, projective modules and injective modules, as the link section at the end of @sec:abc-embedding describes. The volume A10 builds derived functors and cohomology on these foundations.

The package `abelian` finds kernels and cokernels of integer matrices by @alg:abc-kernel, with the Smith normal form of A4. It checks the exactness of a sequence of finite abelian groups by @alg:abc-exact, and it builds the connecting map of the snake lemma by @alg:abc-snake. Its tests check the five lemma on random diagrams and the six-term sequence of the snake lemma.

## Mathlib

In Mathlib [@mathlib2026] a zero object is `Limits.HasZeroObject`, zero morphisms are `Limits.HasZeroMorphisms`, and a preadditive category is `Preadditive`. @prop:abc-mono-kernel is `Preadditive.mono_iff_cancel_zero`. Biproducts are `Limits.biprod`, with the classes `HasBinaryBiproducts` and `HasFiniteBiproducts`, and an additive functor is `Functor.Additive`. Kernels and cokernels are `Limits.kernel` and `Limits.cokernel`.

The class `Abelian` extends `Preadditive` with finite products, kernels and cokernels, and asks that each monomorphism is a kernel and each epimorphism is a cokernel. The coimage and the image are `Abelian.coimage` and `Abelian.image`, and @thm:abc-coimage-image gives `Abelian.coimageIsoImage`. The categories `ModuleCat R` and the functor categories into an abelian category are abelian instances.

A left exact functor is a functor with `Limits.PreservesFiniteLimits`, and a right exact functor is one with `Limits.PreservesFiniteColimits`. Exact sequences are `ShortComplex.Exact` and `ShortComplex.ShortExact`. The four lemma is in `Abelian.mono_of_epi_of_mono_of_mono` and `Abelian.epi_of_epi_of_epi_of_mono`, and @thm:abc-five is `Abelian.isIso_of_epi_of_isIso_of_isIso_of_mono`. The snake lemma is `ShortComplex.SnakeInput`, with the map `SnakeInput.δ`. The embedding of @thm:abc-freyd-mitchell is `CategoryTheory.Abelian.freyd_mitchell`, and the embedding functor is `Abelian.FreydMitchell.functor`.

## Other books

[@maclane1998, Chapter VIII] treats additive and abelian categories and proves the diagram lemmas. [@freyd1964] develops abelian categories from the axioms and proves the embedding theorem.
