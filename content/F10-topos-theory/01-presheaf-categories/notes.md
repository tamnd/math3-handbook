---
title: Notes
---

## History

In 1964 Lawvere gave axioms for the category of sets that speak only of maps [@lawvere1964]. In his approach a set is an object of a category, and an element is a map from the terminal object, as in @def:pshf-global-element. The categories of this chapter satisfy many of these axioms but not all of them. They have too few global elements, and their logic is not classical, as @thm:pshf-boolean shows.

Lawvere returned to this theme in a paper of 1976 on variable quantities and variable structures in toposes [@lawvere1976]. Its title gives the point of view of this chapter. A presheaf is a set that varies, and a map of presheaves is a function that varies with it.

The logic of stages is older than toposes. Heyting published formal rules for intuitionistic logic in 1930 [@vanatten2008, Section 4.4], and the algebras of @def:pshf-heyting-algebra carry his name. In 1965 Kripke gave models of intuitionistic logic with a set of states of knowledge, ordered by growth [@kripke1965]. The model tells which formulas are known at each state. A formula that is known at a state stays known at each later state, as an element of a subpresheaf stays in it under restriction. Kripke proved that intuitionistic predicate logic is sound and complete for these models. @prop:pshf-implication is the clause of these models for implication, read for subpresheaves.

The notes of Moerdijk and van Oosten start with presheaves [@moerdijkvanoosten2007, Chapter 1]. Their Section 1.1 asks how much of a category its presheaves determine, and @exr:pshf-cauchy follows it.

## Where it goes

Chapter 5 takes the properties of Sections 1.2 to 1.6 as axioms, and the presheaf categories are its first examples. Chapter 6 reads formulas in a topos, and for presheaves the reading by stages of @prop:pshf-implication comes back there.

Chapter 2 chooses some of the sieves of @def:pshf-sieve and calls them covering. Chapter 3 then asks of a presheaf that its elements can be glued from compatible pieces on a covering sieve. The functors $f_! \dashv f^* \dashv f_*$ of @thm:pshf-change-of-base are the first examples of the geometric morphisms of Chapter 7. F7 treats the Kripke models of intuitionistic logic in their own right. D3 treats graphs as sets with a relation. That is a different category from the graphs of this chapter, which can have many edges between two vertices.

The package `examples/F10/sieves` lists the sieves on each object of a finite category and builds $\Omega$ as a presheaf. It also computes the classifying map of a subpresheaf. Its tests check the counts of @sec:pshf-omega-examples and several exercises.

In Mathlib [@mathlib2026] a sieve is `CategoryTheory.Sieve`, and a subpresheaf is `CategoryTheory.Subfunctor`, with its complete lattice. A subobject classifier is the structure `CategoryTheory.Subobject.Classifier`, and `CategoryTheory.Presheaf.classifier` gives one for the presheaves on a small category, as in @thm:pshf-classifier. Heyting algebras are the class `HeytingAlgebra`. The equivalence of @thm:pshf-slice is `CategoryTheory.overEquivPresheafCostructuredArrow`.

## Other books

Chapter I of [@maclanemoerdijk1992], "Categories of Functors", is the standard account of the subject of this chapter. The first chapter of the notes of Moerdijk and van Oosten covers the same ground in a short form, with exercises [@moerdijkvanoosten2007, Chapter 1]. Leinster gives a short informal introduction for readers who know some category theory [@leinster2011]. The book of Riehl gives the Yoneda lemma and the category of elements that this chapter uses [@riehl2016].
