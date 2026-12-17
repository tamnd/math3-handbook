---
title: Summary
---

- The universal properties of the free group, the polynomial ring, the product of spaces and the least upper bound have one shape: given arrows, and one more arrow that exists and is unique (@sec:cat-opening).
- A category has objects, hom-sets $\mathcal{C}(X, Y)$ of morphisms, an associative composition and identities $1_X$ (@def:cat-category). An equation between composites is drawn as a commutative diagram (@def:cat-commutative-diagram). The identity of an object is unique (@prop:cat-identity-unique).
- Sets, groups, abelian groups, rings, vector spaces, modules, spaces, posets and monoids, with their maps, form the categories $\mathsf{Set}$, $\mathsf{Grp}$, $\mathsf{Ab}$, $\mathsf{Ring}$, $\mathsf{Vect}_K$, $\mathsf{Mod}_R$, $\mathsf{Top}$, $\mathsf{Pos}$ and $\mathsf{Mon}$. A morphism carries its source and target.
- A monoid is a category $\mathsf{B}M$ with one object, and a preorder is a category with at most one morphism between two objects (@prop:cat-thin). The divisors of $12$ give $6$ objects and $18$ morphisms. The matrices over $K$ form $\mathrm{Mat}_K$, with the numbers $n$ as objects. The categories $\mathsf{1}$, $\mathsf{2}$, $\mathsf{3}$ and the parallel pair have $1$, $3$, $6$ and $4$ morphisms.
- An isomorphism is a morphism with an inverse, and the inverse is unique (@def:cat-isomorphism, @prop:cat-inverse-unique). In $\mathsf{Top}$ and $\mathsf{Pos}$ a bijective morphism need not be one. In a partial order the only isomorphisms are the identities (@prop:cat-poset-iso). A groupoid is a category in which every morphism is an isomorphism.
- A monomorphism cancels on the left and an epimorphism on the right (@def:cat-mono-epi). In the categories of sets with structure the monomorphisms are the injective morphisms (@thm:cat-mono-concrete). The epimorphisms of $\mathsf{Set}$ and $\mathsf{Grp}$ are the surjective ones (@thm:cat-epi-grp), but $\mathbb{Z} \to \mathbb{Q}$ is mono and epi in $\mathsf{Ring}$ and not an isomorphism (@thm:cat-epi-ring), and a map with dense image is epi in $\mathsf{Haus}$.
- A split monomorphism has a retraction and a split epimorphism has a section (@def:cat-split). In $\mathsf{Set}$ every surjection splits exactly when the axiom of choice holds (@prop:cat-split-choice). A monomorphism that is a split epimorphism is an isomorphism (@thm:cat-split-iso).
- The opposite category $\mathcal{C}^{\mathrm{op}}$ reverses every arrow. A statement true in all categories has a dual that is true in all categories (@thm:cat-duality), so mono and epi, retraction and section, are proved together.
- The product category $\mathcal{C} \times \mathcal{D}$, the slice category $\mathcal{C}/X$ of objects over $X$, and subcategories such as $\mathsf{Ab}$ in $\mathsf{Grp}$ and $\mathsf{Haus}$ in $\mathsf{Top}$ make new categories from old ones. Whether a morphism is mono, epi or iso depends on the category.
- The objects of $\mathsf{Set}$ form a proper class (@prop:cat-no-set-of-sets). A small category has a set of objects, and every category of the book is locally small (@def:cat-small). Universes, from inaccessible cardinals, and the universe levels of Lean make the sizes precise.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{ob} \mathcal{C}$ | the class of the objects of a category C | @sec:cat-definition |
| $\mathcal{C}(X, Y)$ | the hom-set of a category C, the set of its morphisms from X to Y, as C(X, Y) | @sec:cat-definition |
| $\operatorname{Hom}(X, Y)$ | the hom-set of two objects of a category, the set of the morphisms from X to Y | @sec:cat-definition |
| $g \circ f$ | the composite of two morphisms of a category, first the right one and then the left one | @sec:cat-definition |
| $1_X$ | the identity morphism of an object X, as 1_X | @sec:cat-definition |
| $\mathsf{Set}$ | the category of sets and functions | @sec:cat-definition |
| $\mathsf{Grp}$ | the category of groups and group homomorphisms | @sec:cat-definition |
| $\mathsf{Ab}$ | the category of abelian groups and group homomorphisms | @sec:cat-definition |
| $\mathsf{Ring}$ | the category of rings and ring homomorphisms | @sec:cat-definition |
| $\mathsf{CRing}$ | the category of commutative rings and ring homomorphisms | @sec:cat-definition |
| $\mathsf{Vect}_K$ | the category of vector spaces over a field K and linear maps, as Vect_K | @sec:cat-definition |
| $\mathsf{Mod}_R$ | the category of modules over a ring R and module homomorphisms, as Mod_R | @sec:cat-definition |
| $\mathsf{Top}$ | the category of topological spaces and continuous maps | @sec:cat-definition |
| $\mathsf{Pos}$ | the category of partially ordered sets and monotone maps | @sec:cat-definition |
| $\mathsf{Mon}$ | the category of monoids and monoid homomorphisms | @sec:cat-definition |
| $\mathsf{B}M$ | the category with one object of a monoid M, as B M | @sec:cat-small |
| $\mathrm{Mat}_K$ | the category of matrices over a field K, as Mat_K | @sec:cat-small |
| $\mathsf{1}$ | the category with one object and one morphism | @sec:cat-small |
| $\mathsf{2}$ | the category with two objects 0 and 1 and one morphism from 0 to 1 besides the identities | @sec:cat-small |
| $\mathsf{3}$ | the category of the order 0 < 1 < 2, with six morphisms | @sec:cat-small |
| $X \cong Y$ | two objects of a category are isomorphic | @sec:cat-isomorphisms |
| $\mathsf{Haus}$ | the category of Hausdorff spaces and continuous maps | @sec:cat-mono-epi |
| $\mathcal{C}^{\mathrm{op}}$ | the opposite category of a category C, as C^op | @sec:cat-constructions |
| $\mathcal{C}/X$ | the slice category of a category C over an object X, as C/X | @sec:cat-constructions |
| $\mathsf{FinSet}$ | the category of finite sets and functions | @sec:cat-constructions |
