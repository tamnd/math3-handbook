---
title: The Yoneda lemma
---

An object of a category has no inside. A set has elements and a group has a multiplication table, but an object $X$ of an abstract category is only a point that arrows enter and leave. This chapter shows that the arrows are enough. An object is known, up to isomorphism, by the morphisms into it from all objects, itself included. @fig:yon-cayley draws the idea for a group, where it is Cayley's theorem.

::: figure fig:yon-cayley {fig=f6-yon-cayley width=0.85}
The group $S_3$, with $s = (1\,2)$ and $t = (1\,2\,3)$, acts on its own six elements by left multiplication. Left: the permutation $h \mapsto s h$. Right: the permutation $h \mapsto t h$. Each element is a permutation of the six elements, as in Cayley's theorem. The program computes all six permutations, and checks that $g \mapsto (h \mapsto g h)$ is an injective homomorphism $S_3 \to S_6$ and that each left multiplication commutes with each right multiplication.
:::

The morphisms into $X$ form a functor $\operatorname{Hom}(-, X)$ from the opposite category to $\mathsf{Set}$, a presheaf. The Yoneda lemma says that a natural transformation from $\operatorname{Hom}(-, X)$ to any presheaf $F$ is determined by one element of $F(X)$, and that each element gives one. As a first consequence, $X \mapsto \operatorname{Hom}(-, X)$ is a fully faithful functor from a small category to a category of presheaves, the Yoneda embedding. For a group it is Cayley's theorem. For a poset it embeds the poset in its down-sets.

The second consequence is a language for universal properties. Earlier volumes proved several of them: the free group, the polynomial ring, the field of fractions, the quotient ring, the tensor product, the product and the quotient of spaces. Each one says that a certain functor to $\mathsf{Set}$ is isomorphic to a hom-functor. The Yoneda lemma then proves once, for all of them, that the object with the property is unique up to exactly one isomorphism.

The last sections turn the lemma into a test and a computation. A presheaf is representable exactly when its category of elements has a terminal object. On a finite category a presheaf is a finite table, and a Go package `yoneda` lists the natural transformations by search and compares their number with the lemma.

## Goals

After this chapter you can:

- define presheaves and representable functors, and show that the power set, the open sets, the units of a ring and the underlying set of a group are representable;
- state and prove the Yoneda lemma, and say in which sense the bijection is natural;
- prove that the Yoneda embedding is fully faithful, and read Cayley's theorem and the down-set embedding of a poset as two cases of it;
- write a universal property as a representation, and prove that a representing object is unique up to a unique isomorphism;
- build the category of elements of a presheaf, and use it to decide whether the presheaf is representable;
- compute the natural transformations between presheaves on a finite category, and check the count of the lemma.

## Prerequisites

From Chapter 1 you need [[category|categories]], [[hom-set|hom-sets]], the category of a [[preorder|preorder]], the [[opposite-category|opposite category]] and [[small-category|small categories]]. From Chapter 2 you need [[contravariant-functor|contravariant functors]], [[hom-functor|hom-functors]], [[fully-faithful-functor|fully faithful functors]], [[natural-transformation|natural transformations]], [[natural-isomorphism|natural isomorphisms]] and the [[functor-category|functor category]]. From Chapter 3 you need [[equivalence-of-categories|equivalences of categories]]. From A3 you need [[group-action|group actions]] and Cayley's theorem (A3, Chapter 4), and [[free-group|free groups]] (A3, Chapter 11). From A4 you need [[ring-unit|units of a ring]] (A4, Chapter 1), [[quotient-ring|quotient rings]] (A4, Chapter 2), the [[field-of-fractions|field of fractions]] (A4, Chapter 3) and [[polynomial-ring|polynomial rings]] (A4, Chapter 5). From A2 you need the [[dual-space|dual space]] (A2, Chapter 3) and the [[tensor-product|tensor product]] (A2, Chapter 11). From G1 you need [[topology|topologies]], the [[sierpinski-space|Sierpiński space]] (G1, Chapter 1), and the [[product-topology|product]] and [[quotient-topology|quotient]] topologies (G1, Chapter 3).
