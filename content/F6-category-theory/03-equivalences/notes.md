---
title: Notes
---

## History

The first paper on categories, by Eilenberg and Mac Lane in 1945, already had the isomorphism of categories of @def:eqv-isomorphism [@eilenbergmaclane1945]. Its examples of natural isomorphisms, such as a space and its double dual, contained the dualities of @sec:eqv-duality without the word. The notion of an equivalence, with functors that are inverse only up to natural isomorphism, came into use in the following years, as the categories of homological algebra and of sheaves grew. Mac Lane's book [@maclane1998] gives the criterion of @thm:eqv-criterion and the skeletons in their modern form.

Dualities are older than categories. Stone proved in 1936 that every Boolean algebra is an algebra of sets, and he studied Boolean algebras as rings, as in @exr:eqv-stone [@stone1936]. In 1937 he described the spaces of the representation, the compact Hausdorff spaces with a base of closed and open sets [@stone1937]. The dualities of Gelfand for algebras of functions and of Pontryagin for abelian groups came in the same years. In the language of this chapter, each of these results is a dual equivalence. Morita showed in 1958 that two rings can have equivalent categories of modules without being isomorphic, as in @exr:eqv-morita.

## Where it goes

From now on, two categories that are equivalent count as the same, and a construction is good when an equivalence keeps it. Chapter 4 proves the Yoneda lemma, which gives a fully faithful functor from every category to a category of functors, so every category is equivalent to a full subcategory of a functor category. Chapter 5 defines limits, and @prop:eqv-preserves extends to them. Chapter 6 defines adjoint functors, and an equivalence is a special case of an adjunction. Chapter 13 reads the Mathlib names of this chapter.

The package `equiv` sorts the objects of a finite category into classes, builds a skeleton, and decides whether a functor satisfies the two conditions of @thm:eqv-criterion. With it, the criterion of @thm:eqv-criterion becomes a finite computation.

In Mathlib [@mathlib2026] an equivalence is the structure `CategoryTheory.Equivalence`, written `C ≌ D`. It holds the functor, the inverse, and the natural isomorphisms `unitIso : 𝟭 C ≅ functor ⋙ inverse` and `counitIso`, which are the $\eta$ and $\varepsilon$ of @def:eqv-equivalence. It also holds a triangle law that links them, so Mathlib's equivalences are adjoint equivalences, a notion that comes with the adjunctions of Chapter 6. Every equivalence becomes an adjoint one after a change of $\varepsilon$, so nothing is lost. The inverse equivalence is `Equivalence.symm`, and the composite is `Equivalence.trans`, as in @prop:eqv-inverse and @prop:eqv-compose. The class `Functor.IsEquivalence` says that a functor is faithful and full and reaches each object up to isomorphism, and `Functor.asEquivalence` builds the structure from it, as in @thm:eqv-criterion. The second condition is `Functor.EssSurj`. A skeletal category is `CategoryTheory.Skeletal`, the skeleton is `CategoryTheory.Skeleton` with `skeletonEquivalence : Skeleton C ≌ C`, and the skeleton of a preorder is `ThinSkeleton`. The isomorphism of @ex:eqv-isomorphisms for opposites is `opOpEquivalence : Cᵒᵖᵒᵖ ≌ C`.

## Other books

[@maclane1998, Section IV.4] defines equivalences, proves the criterion, and discusses skeletons. [@riehl2016, Chapter 1] treats equivalences with many examples, among them the equivalence of matrices and spaces. [@leinster2014, Chapter 1] has an elementary account with exercises. [@andersonfuller1992] is the standard source for the Morita theory of @exr:eqv-morita.
