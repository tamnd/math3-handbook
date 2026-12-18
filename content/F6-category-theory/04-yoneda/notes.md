---
title: Notes
---

## History

Cayley showed in 1854 that every group is a group of permutations, by the left multiplications of @thm:yon-cayley [@cayley1854]. The proof that an object is known by the maps into it is the same argument in a general category. Yoneda found it in the early 1950s. His paper of 1954 on the homology of modules defined the groups $\operatorname{Ext}^n$ by classes of exact sequences, as in @exr:yon-ext, and the bijection of @thm:yon-lemma appears there for functors on modules [@yoneda1954]. Mac Lane heard the lemma from Yoneda in Paris and gave it its name; his book states it in the form of @thm:yon-lemma [@maclane1998]. Grothendieck made representable functors a main tool of algebraic geometry, where a space is studied through the functor of its points. Kelly proved the lemma for enriched categories, such as the linear categories of @exr:yon-enriched [@kelly1982].

Universal properties are older than the lemma. The free groups, the tensor products and the fields of fractions of @ex:yon-universal were each defined by one before 1950, and each uniqueness proof was written out again. @thm:yon-unique is the one proof that covers them all.

## Where it goes

Chapter 5 defines limits and colimits as representations: a limit of a diagram represents the presheaf of the cones on it. The category of elements of @sec:yon-elements is the index of the colimit that builds a presheaf from representable presheaves. Chapter 6 defines adjoint functors by natural bijections of hom-sets, and the Yoneda lemma shows that an adjoint is unique up to natural isomorphism. Chapter 12 studies sheaves, presheaves with a gluing condition, such as the presheaf of continuous functions of @ex:yon-presheaves. Chapter 13 reads the Mathlib names of this chapter.

The package `yoneda` builds presheaves on finite categories, lists natural transformations by a search, and builds the category of elements. With it, @thm:yon-lemma and @thm:yon-elements become finite tests.

In Mathlib [@mathlib2026] the Yoneda embedding is `CategoryTheory.yoneda : C ⥤ Cᵒᵖ ⥤ Type v`, and `Yoneda.fullyFaithful` says that it is fully faithful, as in @thm:yon-embedding. The bijection of @thm:yon-lemma is `yonedaEquiv`, which sends a transformation to its value at `𝟙 X`, and its naturality in both variables is the isomorphism `yonedaLemma`. The covariant versions are `coyoneda` and `coyonedaEquiv`. A representation of a presheaf `F` by `X` is the structure `F.RepresentableBy X`, with the natural bijection `homEquiv`, and `F.IsRepresentable` says that one exists. @thm:yon-unique is `RepresentableBy.uniqueUpToIso`. The category of elements is `Functor.Elements`, with the fields `obj` and `val`. Mathlib turns its arrows the other way: for a presheaf, a morphism of `F.Elements` from `(X, x)` to `(Y, y)` is a morphism `Y ⟶ X` of `C`. So the terminal objects of @thm:yon-elements are initial objects in Mathlib, and the theorem is `Functor.Elements.hasInitial_iff_isRepresentable`, with `Functor.Elements.isInitialOfRepresentableBy`.

## Other books

[@maclane1998, Section III.2] proves the Yoneda lemma and discusses universal elements, and Section III.1 treats universal arrows. [@riehl2016, Chapter 2] is a long treatment of representable functors, the Yoneda lemma and the category of elements, with many examples. [@leinster2014, Chapter 4] gives an elementary account with the same examples as this chapter. [@kelly1982] gives the lemma for enriched categories.
