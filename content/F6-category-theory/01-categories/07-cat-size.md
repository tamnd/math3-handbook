---
title: How big is a category?
---

@def:cat-category asked for a class of objects and a set of morphisms between each two objects. This section explains the difference between the class and the set, and fixes the convention that the rest of the book uses. The reason for care is the paradox of Russell, which F3 met in its first chapter.

## The objects of Set do not form a set

::: proposition prop:cat-no-set-of-sets (The sets do not form a set)
The objects of $\mathsf{Set}$ do not form a set. The same holds for $\mathsf{Grp}$, $\mathsf{Ring}$, $\mathsf{Vect}_K$ and $\mathsf{Top}$.
:::

::: proof
The objects of $\mathsf{Set}$ are all sets, and no set contains every set (F3, @thm:zfc-no-universal-set). For $\mathsf{Grp}$, each set $S$ gives the trivial group on the one-point set $\{S\}$. If the groups formed a set, then the union of their underlying sets would be a set. It would contain each set $S$, since $S \in \{S\}$, and this is again impossible. The other categories have the same proof, with the trivial ring, the zero space and the one-point space on $\{S\}$.
:::

::: lean prop:cat-no-set-of-sets
:::

So $\operatorname{ob} \mathsf{Set}$ is a proper class (F3, @def:zfc-class). A class is given by a formula, and we may speak of its members, but we may not collect it into a set or take its power set. A category such as $\mathsf{Set}$ is therefore not a set with structure, as a group is. It is a class of objects with a family of hom-sets.

## Small and locally small

::: definition def:cat-small (Small and locally small categories)
A category $\mathcal{C}$ is a **small category** when its objects form a set. It is a **locally small category** when each hom-set $\mathcal{C}(X, Y)$ is a set. A category that is not small is *large*.
:::

::: lean def:cat-small
:::

@def:cat-category already asks that each $\mathcal{C}(X, Y)$ be a set, so in this book every category is locally small. Books that allow classes as hom-sets call our categories locally small and add the word when it matters.

::: example ex:cat-size (Sizes)
1. The categories of @sec:cat-small are small: $\mathsf{B}M$ has one object, the category of a preorder has its elements as objects, and $\mathrm{Mat}_K$ has the objects $0, 1, 2, \dots$.
2. $\mathsf{Set}$, $\mathsf{Grp}$, $\mathsf{Ring}$, $\mathsf{Vect}_K$, $\mathsf{Mod}_R$ and $\mathsf{Top}$ are large and locally small. For sets $X$ and $Y$, the functions $X \to Y$ form a subset of the power set of $X \times Y$, so a set. The homomorphisms and the continuous maps are subsets of it.
3. $\mathsf{FinSet}$ is large, since each one-point set $\{S\}$ is a finite set. The finite sets $\{0, 1, \dots, n - 1\}$ and all maps between them form a small full subcategory of $\mathsf{FinSet}$. Chapter 3 shows that it has the same shape as $\mathsf{FinSet}$.
4. If $\mathcal{C}$ is small, then $\mathcal{C}^{\mathrm{op}}$, $\mathcal{C} \times \mathcal{D}$ for a small $\mathcal{D}$, the slices $\mathcal{C}/X$ and every subcategory of $\mathcal{C}$ are small.
:::

The small categories form a category in their turn, with the functors of Chapter 2 as morphisms. That category is large. A category of all categories would contain itself as an object, and it meets the same paradox as the set of all sets. So the book uses the following convention.

1. Every category is locally small.
2. Every diagram is small: when Chapter 5 takes the limit of a diagram, the diagram has a set of objects and a set of morphisms.
3. A category whose objects are categories has small categories as objects.

## Universes

The convention works, but it is awkward in one place. Chapter 4 studies the category of functors from $\mathcal{C}^{\mathrm{op}}$ to $\mathsf{Set}$, and Chapter 2 forms categories of functors in general. When $\mathcal{C}$ is large, such a category may have hom-sets that are proper classes. One way out is to work inside a large set that behaves like the universe of all sets.

A *Grothendieck universe* is a set $U$ that contains $\mathbb{N}$ and is closed under the operations of set theory. That is, elements of members of $U$, pairs, power sets and unions of families indexed by a member of $U$ are again in $U$. F3 gave the source of such sets. If $\kappa$ is an inaccessible cardinal (F3, @def:cum-inaccessible), then $V_\kappa$ is a model of ZFC (F3, @thm:cum-inaccessible-model), and it is a universe. Fix a universe $U$, and call a set *small* when it is a member of $U$. Then $\mathsf{Set}$ can mean the category of the small sets, whose objects form the set $U$. Every construction of the book stays in the sets, and the categories of all small things become sets one level up.

The price is an axiom beyond ZFC: ZFC does not prove that an inaccessible cardinal exists. Grothendieck accepted the axiom that every set is a member of some universe. Most theorems in this book do not need it, and the convention above suffices. We name universes only where a construction would otherwise go out of the classes.

## Universes in Lean

Lean has the same problem and solves it with universe levels (F3, @def:stl-universe-level). Each type lives in a universe `Type u`, and `Type u : Type (u + 1)`. Mathlib's definition of a category has two universe levels:

1. the objects of `C` form a type `C : Type u`;
2. each hom-set `X ⟶ Y` is a type in `Type v`.

`Category.{v} C` is the class of category structures on `C` with hom-sets in `Type v`. `SmallCategory C` is the case $v = u$ for `C : Type u`: the hom-sets live in the same universe as the objects, as for a small category. `LargeCategory C` is the case `C : Type (u + 1)` with hom-sets in `Type u`, as for the category of all types in `Type u`, the Lean form of $\mathsf{Set}$. So Lean's universe levels play the part of the universe $U$, with one level for each size. Chapter 13 returns to the universe levels of Mathlib's category theory.

::: pitfall pit:cat-size-paradox (Not every collection is a category of the book)
"The category of all categories" and "the set of objects of $\mathsf{Set}$" do not exist. When a construction needs the objects of a category as a set, check that the category is small, or fix a universe. When a Lean proof fails with an error about universe levels, the same issue has come up in Lean's form.
:::

::: check chk:cat-size
1. Is the category of the open sets of $\mathbb{R}$ small?
2. Is $\mathsf{B}M$ small for the monoid $M$ of all maps $\mathbb{R} \to \mathbb{R}$?
3. Why is $\mathsf{Vect}_{\mathbb{R}}$ locally small?
:::
