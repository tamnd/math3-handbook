---
title: Notes
---

## History

Exact sequences came from topology. Hurewicz used sequences of homology and homotopy groups in which each image is the next kernel in the early 1940s, and Kelley and Pitcher named them *exact* in 1947. Eilenberg and Steenrod made the long exact sequence of a pair one of the axioms of homology in their book of 1952. The five lemma and the diagram chase became the daily tools of algebraic topology. Cartan and Eilenberg then built homological algebra for modules over any ring [@cartaneilenberg1956]. Their book gives the connecting homomorphism, the long exact sequence of @thm:exsq-long-exact, and the theory of derived functors that A10 develops.

Extensions are older. Baer studied the extensions of groups in 1934 and defined the sum of two extensions of abelian groups that now bears his name [@baer1934]. Mac Lane's *Homology* [@maclane1963] gives the group of classes of extensions of modules and proves that it is the first Ext group. It also states the lemmas of this chapter in a form that works in any abelian category, among them the $3 \times 3$ lemma of @exr:exsq-three-by-three.

## Where it goes

Chapter 3 uses the splitting lemma to describe projective modules, and Chapters 5 and 6 ask which exact sequences stay exact after a tensor product or after $\operatorname{Hom}$. Chapter 9 uses short exact sequences to define the length of a module, which adds along them, as the order multiplies along them in @lem:exsq-alternating-product. A10 turns the classes of @prop:exsq-zp-extensions into the group $\operatorname{Ext}^1$, and G5 computes the homology of spaces with @alg:exsq-homology.

In Mathlib [@mathlib2026], `Function.Exact f g` says that the range of `f` is the kernel of `g`, and `LinearMap.exact_iff` turns it into `LinearMap.ker g = LinearMap.range f` for linear maps. `LinearMap.exact_subtype_mkQ` is the exact sequence $0 \to N \to M \to M/N \to 0$. The snake lemma is `CategoryTheory.ShortComplex.SnakeInput`, with the connecting map `SnakeInput.δ`, stated in any abelian category. The five lemma is `CategoryTheory.Abelian.isIso_of_epi_of_isIso_of_isIso_of_mono`, and the first half of the four lemma is `CategoryTheory.Abelian.mono_of_epi_of_mono_of_mono`. Mathlib has no index of a map in the sense of @def:exsq-index.

## Other books

[@maclane1963, Chapters I to III] treats exact sequences, extensions and the Baer sum with full proofs. [@cartaneilenberg1956, Chapters III to V] gives the connecting homomorphism and the long exact sequence for modules over any ring.
