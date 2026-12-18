---
title: Functors and natural transformations
---

A category has arrows between its objects. This chapter puts arrows between categories, and then arrows between those arrows. @fig:fnt-functor shows the first kind on a small case. The category $\mathsf{3}$ of the order $0 < 1 < 2$ is sent to the category $\mathsf{2}$ of the order $0 < 1$: each object goes to an object, each arrow to an arrow, and identities and composites are kept.

::: figure fig:fnt-functor {fig=f6-fnt-functor width=0.8}
A functor from $\mathsf{3}$ to $\mathsf{2}$. The objects $0, 1, 2$ go to $0, 1, 1$. Each arrow $x \to y$ goes to the arrow from the image of $x$ to the image of $y$, so the arrow $1 \to 2$ goes to the identity of $1$, drawn as a loop. The program checks that identities go to identities and composites to composites.
:::

Such a map is a functor. Functors were already everywhere in the earlier books, without the name. A group has an underlying set, and a homomorphism has an underlying map: that is a functor from $\mathsf{Grp}$ to $\mathsf{Set}$. A set $S$ gives the free group $F(S)$, and a map of sets gives a homomorphism of free groups: that is a functor in the other direction. A vector space $V$ gives its dual space $V^{*}$, and a linear map $T$ gives its dual map $T'$, which goes the other way. A space gives its set of path components, and a group gives its largest abelian quotient. Each of these is a rule on objects that also acts on maps, and keeps identities and composites.

The second kind of arrow answers an old question of A2. There, the map from a space $V$ to its double dual $V^{**}$ was defined without a basis, while every isomorphism from $V$ to $V^{*}$ needed one. The word "natural" for the first map gets its definition here: a natural transformation is a family of maps, one for each object, that commutes with every morphism. The double dual map is natural, and over $\mathbb{Q}$ no isomorphism from $V$ to $V^{*}$ is. The determinant, the quotient map $G \to G/G'$ and the map $x \mapsto \{x\}$ into the power set are natural too.

Functors from a category $\mathcal{C}$ to a category $\mathcal{D}$, with the natural transformations between them, form a new category, the functor category. A group action is a functor out of the one-object category of the group, and an equivariant map is a natural transformation, so the actions of a group form a functor category. The chapter ends with the category $\mathsf{Cat}$ of small categories and with functors of two variables, such as $\operatorname{Hom}$.

A Go package `functors` adds functors to the package `fincat` of Chapter 1. It checks the laws of a functor, decides whether a functor is faithful or full, and lists the natural transformations between two functors.

## Goals

After this chapter you can:

- check that a rule on objects and morphisms is a functor, and give the forgetful, free, power set, abelianization and path component functors;
- recognize a contravariant functor, such as the dual space, the inverse image and $\operatorname{Hom}(-, X)$, as a functor out of the opposite category;
- decide whether a functor is faithful, full or fully faithful, and use a faithful functor to $\mathsf{Set}$ to call a category concrete;
- read a group action, a representation and a diagram of sets as a functor;
- prove that a family of maps is a natural transformation, and show that the double dual map is natural while over $\mathbb{Q}$ no isomorphism $V \to V^{*}$ is;
- compose natural transformations vertically and horizontally, and use the interchange law;
- work in the functor category $[\mathcal{C}, \mathcal{D}]$ and in $\mathsf{Cat}$, and handle functors of two variables.

## Prerequisites

From Chapter 1 you need [[category|categories]], [[morphism|morphisms]], [[identity-morphism|identities]], [[commutative-diagram|commutative diagrams]], [[category-isomorphism|isomorphisms in a category]], the category $\mathsf{B}M$ of a [[monoid|monoid]], the category of a [[preorder|preorder]], the [[matrix-category|category of matrices]], the [[opposite-category|opposite category]] and the [[product-category|product category]]. From A2 you need the [[dual-space|dual space]], the [[dual-map|dual map]] and the [[double-dual|double dual]] (A2, Chapter 3). From A4 you need the [[ring-unit|units]] of a ring (A4, Chapter 1). From A3 you need the [[general-linear-group|general linear group]] (A3, Chapter 1), the [[center-of-group|center]] of a group and the [[abelianization|abelianization]] (A3, Chapter 3), and [[group-action|group actions]] (A3, Chapter 4). From A1 you need the [[determinant|determinant]] (A1, Chapter 7). From G1 you need [[path-component|path components]] (G1, Chapter 4). From F1 you need the [[power-set|power set]] and the [[preimage|preimage]].
