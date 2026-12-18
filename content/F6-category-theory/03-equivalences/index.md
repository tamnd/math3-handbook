---
title: Equivalences of categories
---

When are two categories the same? Chapter 2 gave a first answer: an isomorphism of categories, a functor with an inverse functor. For small categories it is an isomorphism in $\mathsf{Cat}$. That answer is too strict for most of the cases that matter. @fig:eqv-opening shows the main example. The category $\mathrm{Mat}_K$ has one object $n$ for each dimension, and a matrix is a morphism. The category $\mathsf{FinVect}_K$ of the spaces of finite dimension has many objects of each dimension, all isomorphic. A functor from the first to the second cannot have an inverse functor, and still both categories describe the same linear algebra.

::: figure fig:eqv-opening {fig=f6-eqv-opening width=0.85}
Left: the category $\mathrm{Mat}_K$, with one object $n$ for each dimension. Right: the category $\mathsf{FinVect}_K$, where each dimension has many objects, here grouped in classes of isomorphic spaces. The dashed arrows send $n$ to $K^n$. The program counts, over the field with two elements and for $m, n \le 2$, the linear maps $K^m \to K^n$, and checks that there are $2^{mn}$ of them, one for each matrix.
:::

The repair is to ask for less. An equivalence of categories is a pair of functors whose composites are not equal to the identity functors, but naturally isomorphic to them. Isomorphic objects can then go to one object, and one object can come back as any of its isomorphic copies. This chapter shows that $\mathrm{Mat}_K$ and $\mathsf{FinVect}_K$ are equivalent, that a preorder is equivalent to the poset of its classes of isomorphic elements, and that every category is equivalent to a skeleton. A skeleton is a full subcategory with one object in each class of isomorphic objects.

A functor is part of an equivalence exactly when it is fully faithful and each object of the target is isomorphic to an image. This criterion is the tool of the chapter. An equivalence with an opposite category is a duality. The finite sets are dual to the finite Boolean algebras, the spaces of finite dimension are dual to themselves by $V \mapsto V^{*}$, and the finite abelian groups are dual to themselves by their character groups. The last section asks which properties an equivalence keeps. Its answer is a rule for the rest of the book: a notion of category theory should not change when a category is replaced by an equivalent one.

A Go package `equiv` sorts the objects of a finite category into classes of isomorphic objects, builds a skeleton, tests the criterion, and computes with the inverse image of subsets.

## Goals

After this chapter you can:

- decide whether a functor is an isomorphism of categories, and show that $\mathsf{Ab}$ and $\mathsf{Mod}_{\mathbb{Z}}$ are isomorphic;
- define an equivalence of categories by natural isomorphisms $G \circ F \cong 1$ and $F \circ G \cong 1$, and give equivalences from linear algebra, from orders and from groups;
- prove that a functor is an equivalence exactly when it is fully faithful and each object of the target is isomorphic to an image;
- build a skeleton of a category, and use skeletons to compare categories;
- show that finite sets are dual to finite Boolean algebras, and that the spaces of finite dimension and the finite abelian groups are dual to themselves;
- list what an equivalence keeps, and explain why the number of objects is not one of these things.

## Prerequisites

From Chapter 1 you need [[category-isomorphism|isomorphisms in a category]], [[groupoid|groupoids]], the category of a [[preorder|preorder]], the [[matrix-category|category of matrices]], the [[opposite-category|opposite category]], [[full-subcategory|full subcategories]] and [[small-category|small categories]]. From Chapter 2 you need [[functor|functors]], [[contravariant-functor|contravariant functors]], [[fully-faithful-functor|fully faithful functors]], [[natural-isomorphism|natural isomorphisms]], the [[functor-category|functor category]] and the [[category-of-categories|category of small categories]]. From A1 you need the [[dimension|dimension]] (A1, Chapter 5) and [[isomorphism|isomorphisms]] of vector spaces (A1, Chapter 6). From A2 you need the [[dual-space|dual space]], the [[dual-map|dual map]] and the [[double-dual|double dual]] (A2, Chapter 3). From A3 you need the [[symmetric-group|symmetric groups]] (A3, Chapter 1) and the [[abelian-invariant-factors|invariant factors]] of a finite abelian group (A3, Chapter 8). From A4 you need [[module|modules]] (A4, Chapter 8). From F1 you need the [[power-set|power set]], the [[preimage|preimage]], [[equivalence-relation|equivalence relations]] and [[quotient-set|quotient sets]] (F1, Chapter 6).
