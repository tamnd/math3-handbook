---
title: Notes
---

## History

Kan introduced adjoint functors in 1958 [@kan1958]. His main example was the pair of the tensor product and Hom of abelian groups, as in @exr:adj-kan, and he described limits and colimits as adjoints of the diagonal functor. Free groups, free modules and abelianization were older, but each had its own universal property. Kan's definition showed that all of them have one form.

Galois connections are older than adjunctions. Ore named them in 1944 and studied the closure operators and the closed elements that they give [@ore1944]. The correspondence of Galois theory between subgroups and intermediate fields is the first example, and the polarity of a relation in @exr:adj-polarity is the general form. Birkhoff used polarities to build complete lattices in the same years.

Lawvere argued that adjointness is a basic notion of the foundations of mathematics [@lawvere1969]. He read the quantifiers $\exists$ and $\forall$ as the left and the right adjoint of substitution, as in @exr:adj-lawvere, and he described the comprehension of set theory by an adjunction as well. Freyd proved the general adjoint functor theorem in his book on abelian categories [@freyd1964]. He also showed that some natural categories have no faithful functor to $\mathsf{Set}$ [@freyd1970], so a forgetful functor is not always available. Mac Lane's book made adjunctions the central notion of the subject, with the slogan that adjoint functors arise everywhere [@maclane1998].

## Where it goes

Chapter 7 proves the adjoint functor theorems: a functor that preserves limits and meets a condition on size has a left adjoint. It constructs free groups and the Stone-Čech compactification of @prop:adj-stone-cech in this way, with no words and no cube. Chapter 8 shows that each adjunction gives a monad $G F$, and the closure operators of @sec:adj-galois are the monads on a poset. Chapter 10 studies the categories in which $- \times Y$ has a right adjoint, as in @prop:adj-exponential, and the tensor-Hom adjunction of @sec:adj-link-a6 in a monoidal category. Chapter 11 defines Kan extensions as adjoints of the restriction along a functor, and Chapter 12 builds the sheaf of a presheaf as a reflection.

The package `galois` computes the lower and the upper adjoints of monotone maps between finite posets by @alg:adj-galois, the closure operator of a Galois connection, and checks the triangle identities of an adjunction between finite categories. Its tests check the floor function, the images of maps between finite sets, the Kuratowski closure of all topologies on $3$ points and the free monoid adjunction on short words.

## Mathlib

In Mathlib [@mathlib2026] an adjunction `F ⊣ G` is the structure `CategoryTheory.Adjunction`, with the fields `unit` and `counit` and the triangle identities `left_triangle_components` and `right_triangle_components` of @def:adj-unit-counit. The bijection of hom-sets of @def:adj-adjunction is `Adjunction.homEquiv`, and `Adjunction.homEquiv_unit` and `Adjunction.homEquiv_counit` are @eq:adj-transpose. The two constructions of @thm:adj-unit-counit are `Adjunction.mkOfHomEquiv` and `Adjunction.mkOfUnitCounit`. @thm:adj-unique is `Adjunction.leftAdjointUniq`, @prop:adj-compose is `Adjunction.comp`, and @thm:adj-preserves-limits is `Adjunction.rightAdjoint_preservesLimits` with `Adjunction.leftAdjoint_preservesColimits`. The free group adjunction is `GrpCat.adj`, abelianization is `abelianizeAdj`, and @prop:adj-discrete-indiscrete is `TopCat.adj₁` with `TopCat.adj₂`. A reflective subcategory is the class `CategoryTheory.Reflective` on the inclusion, and `compHausToTop.reflective` is @prop:adj-stone-cech, with the reflection `topToCompHaus`. A Galois connection is `GaloisConnection`, and `GaloisConnection.adjunction` makes it an adjunction of preorders. The curried map of @prop:adj-exponential is `ContinuousMap.curry`. @thm:adj-adjoint-equivalence is the construction `Equivalence.toAdjunction`, together with `Equivalence.adjointifyη`, which replaces the unit by one that satisfies the triangle identities.

## Other books

[@maclane1998, Chapter IV] defines adjunctions by hom-sets, by units and counits and by universal arrows, and proves @thm:adj-adjoint-equivalence and @thm:adj-preserves-limits. [@riehl2016, Chapter 4] has many examples and proves the uniqueness of adjoints by the Yoneda lemma, as in @thm:adj-unique. [@leinster2014, Chapter 2] is an elementary introduction, with the free functors and the Galois connections of this chapter.
