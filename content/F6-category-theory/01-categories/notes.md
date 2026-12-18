---
title: Notes
---

## History

Samuel Eilenberg and Saunders Mac Lane defined categories, functors and natural transformations in 1945 [@eilenbergmaclane1945]. Their aim was the word "natural": they wanted to say why the isomorphism of a finite dimensional space with its double dual is natural, while the isomorphism with its dual is not. Functors were needed to state this, and categories were needed as the sources and targets of functors. They later said that the category was defined to define the functor, which was defined to define the natural transformation. Their paper already contains the category of groups, the category of spaces, the opposite category, the product of two categories and the duality of arrows, and it notes the problem of size that @sec:cat-size discusses.

Mac Lane saw in 1950 that much of group theory can be stated with arrows only [@maclane1950]. He wrote the direct product and the free product of groups as dual notions, and he looked for the axioms that a category of groups satisfies. In the older algebra books the words "monomorphism" and "epimorphism" meant an injective and a surjective homomorphism. The meanings by cancellation of @def:cat-mono-epi came with the study of categories, and the two meanings separated when examples such as @thm:cat-epi-ring appeared.

The question whether every epimorphism of groups is surjective was open for some years. A proof by free products with amalgamation was known, and in 1970 C. E. Linderholm gave the short proof by permutations of cosets that @thm:cat-epi-grp uses [@linderholm1970]. In the same year Peter Freyd proved that the homotopy category of pointed spaces has no faithful functor to sets [@freyd1970]. So a category can be large and natural without its arrows being maps of sets. @exr:cat-freyd-outline reads his argument in outline.

Grothendieck introduced universes in the early 1960s, for the large categories of sheaves of algebraic geometry. They answer the problem of size of @sec:cat-size at the price of inaccessible cardinals.

## Where it goes

Chapter 2 defines functors, the arrows between categories, and natural transformations, the arrows between functors. The forgetful functors from $\mathsf{Grp}$ and $\mathsf{Top}$ to $\mathsf{Set}$ explain the remark of @sec:cat-opening that the free group has two kinds of arrow. Chapter 3 asks when two categories have the same shape, and shows that $\mathrm{Mat}_K$ and the finite dimensional vector spaces do. Chapter 4 proves the Yoneda lemma and turns the four triangles of @fig:cat-opening into one statement, a representation of a functor. Chapter 5 defines limits as limits over the small categories of @sec:cat-small, and Chapter 6 adjunctions. Monomorphisms and epimorphisms come back in Chapter 9, where an abelian category is a category in which every monomorphism is a kernel and every epimorphism a cokernel.

The package `fincat` is used by the programs of the later chapters, which add functors, natural transformations and limits of finite categories. In Mathlib [@mathlib2026], a category structure on a type `C` is `CategoryTheory.Category C`, with the composite written `f ≫ g` in diagram order and the laws `Category.assoc` and `Category.id_comp`. An isomorphism is a structure `CategoryTheory.Iso` and the property is `CategoryTheory.IsIso`. Monomorphisms and epimorphisms are the classes `CategoryTheory.Mono` and `CategoryTheory.Epi`, and split ones are `CategoryTheory.SplitMono` and `CategoryTheory.SplitEpi`. The opposite category is `Cᵒᵖ`, the product is `CategoryTheory.prod`, the slice category is `CategoryTheory.Over X`, a groupoid is `CategoryTheory.Groupoid`, and a full subcategory is `CategoryTheory.ObjectProperty.FullSubcategory`.

## Other books

[@maclane1998, Chapter I] is the classical source for this chapter. It is short, it assumes a reader who knows groups, rings and spaces, and it has many examples. [@riehl2016, Chapter 1] covers the same ground with more examples from topology, and discusses size in detail. [@leinster2014, Chapter 1] is written for a reader who meets categories for the first time and has a good set of exercises. All three contain the facts about epimorphisms of rings and groups that the exercises of this chapter ask for.
