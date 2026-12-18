---
title: Categories from groups, rings, spaces and orders
---

Four theorems from four earlier books have the same picture (@fig:cat-opening). A function from a set $S$ to a group extends to exactly one homomorphism from the free group $F(S)$. A ring homomorphism from $R$ and a choice of an element extend to exactly one ring homomorphism from $R[x]$. Two continuous maps into $X$ and $Y$ combine to exactly one continuous map into $X \times Y$. Two relations $a \le c$ and $b \le c$ give $a \vee b \le c$. In each picture some arrows are given, and one dashed arrow exists and is unique.

::: figure fig:cat-opening {fig=f6-cat-opening width=1}
Four universal properties drawn as arrows. (a) The free group of A3. (b) The polynomial ring of A4. (c) The product of spaces of G1. (d) The least upper bound in a poset of F1. In each panel the solid arrows are given and the dashed arrow is the one that exists and is unique. The program checks each property on a small case, for example evaluation at $3$ from $\mathbb{Z}[x]$ to $\mathbb{Z}/7$.
:::

The four proofs in the earlier books were separate, and each used the elements of its objects: words in the generators, coefficients, points, numbers. The pictures use no elements. They use only arrows and the composition of arrows. This chapter sets up the language in which such a picture is a statement: a category is a collection of objects and arrows with an associative composition and identities. Groups and homomorphisms form a category, and so do rings, vector spaces, topological spaces and posets. A single group, a single poset and the matrices over a field are categories too, and these small categories are the first examples that you can check by hand.

Then the chapter takes the first notions that a category defines with arrows only. An isomorphism is an arrow with an inverse, and it gives back the bijections, the isomorphisms of groups, the linear isomorphisms and the homeomorphisms. A monomorphism and an epimorphism are arrows that cancel, on the left or on the right. They are the injective and the surjective maps in many categories, but not in all: the inclusion of $\mathbb{Z}$ in $\mathbb{Q}$ cancels on the right in the category of rings, though it is not onto. Opposite, product and slice categories make new categories from old, and the opposite category halves the work of every later chapter. The chapter ends with the question of size: the sets do not form a set, so a category needs a little care with classes.

A Go package `fincat` stores a finite category as a table of composition. It checks the axioms, builds the category of a poset and of a monoid, and decides which arrows are monomorphisms, epimorphisms or isomorphisms. Later chapters import it.

## Goals

After this chapter you can:

- check the axioms of a category for a given collection of objects, arrows and composition, and draw its axioms as commutative diagrams;
- describe a monoid, a group, a preorder and the matrices over a field as categories, and write the composition table of a small category;
- find the isomorphisms of a category, and decide whether a category is a groupoid;
- decide whether a morphism is a monomorphism, an epimorphism, split or an isomorphism, in categories of sets, groups, rings and spaces;
- form the opposite, product and slice categories, and use duality to turn a theorem into its dual;
- tell small, locally small and large categories apart.

## Prerequisites

From F1 you need [[function|functions]], their [[composition|composition]] and the [[identity-function|identity function]], [[injective|injective]], [[surjective|surjective]] and [[bijective|bijective]] maps, [[partial-order|partial orders]] with their [[hasse-diagram|Hasse diagrams]] (Chapter 6), and the [[least-upper-bound|least upper bound]]. From A3 you need [[group|groups]] and their [[group-homomorphism|homomorphisms]] (A3, Chapters 1 and 3) and the [[free-group|free group]] (A3, Chapter 11). From A4 you need [[ring|rings]] and [[ring-homomorphism|ring homomorphisms]] (A4, Chapter 1), the [[polynomial-ring|polynomial ring]] (A4, Chapter 5), [[ring-of-fractions|rings of fractions]] (A4, Chapter 3) and [[module|modules]] (A4, Chapter 8). From A1 you need [[vector-space|vector spaces]], [[linear-map|linear maps]] and [[matrix|matrices]] (A1, Chapters 3, 4 and 6). From G1 you need [[topological-space|topological spaces]], [[continuous-map|continuous maps]] and [[homeomorphism|homeomorphisms]] (G1, Chapters 1 and 2), the [[product-topology|product topology]] (G1, Chapter 3) and [[hausdorff-space|Hausdorff spaces]] (G1, Chapter 5). From F3 you need [[class-of-sets|classes]], the [[axiom-of-choice|axiom of choice]], [[inaccessible-cardinal|inaccessible cardinals]] and [[universe-level|universe levels]].
