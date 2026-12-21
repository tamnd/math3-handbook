---
title: Category theory in Mathlib
---

Mathlib, the mathematical library of the proof assistant Lean, has a large library of category theory. It defines categories, functors, natural transformations, limits, adjunctions, monads, abelian categories, monoidal categories, Kan extensions and sheaves. Each chapter of this book has its definitions there, and @fig:ctml-map shows where. The definitions agree with the book's in substance, and they differ in form. Lean writes composites in the order of the arrows, it keeps track of universe levels, and it packs a group with its operations into one object of a category.

::: figure fig:ctml-map {fig=f6-ctml-map width=0.95}
Each chapter of the book against the files and folders of Mathlib that hold its main definitions. The paths are relative to the folder Mathlib/CategoryTheory, except for Chapter 12, whose sheaves on a space are in Mathlib/Topology/Sheaves. A path that ends in a slash is a folder. Chapters 5 and 8 to 12 each fill one or two folders, and each other chapter fits in one or two files.
:::

The chapter reads this library. It shows how Mathlib states the definitions of Chapters 1 to 12 and how it proves the axioms by automation. It also shows how to find a name in the library. The last section builds a small project: the category of a finite poset, a monotone map as a functor, and a Galois connection as an adjunction.

Every Mathlib name of the chapter was checked against the version of Mathlib that the book pins, Mathlib v4.36.0 at the commit `fc4f59e5` [@mathlib2026]. Names in Mathlib change from version to version, so a later version may rename some of them.

## Goals

After this chapter you can:

- read the class `Category` and its universe levels, and the notation `⟶`, `≫` and `𝟙`;
- use the categories of a type universe, of a preorder, of a monoid and the opposite category in Lean;
- work with bundled categories such as `GrpCat`, `RingCat` and `TopCat`, and with their morphisms;
- define functors and natural transformations, and let automation prove their axioms;
- tell the data `IsLimit` from the proposition `HasLimit`, and use `limit.lift` and `limit.hom_ext`;
- state adjunctions, the free group adjunction and the Yoneda lemma in Lean;
- find a name in the library with `#check` and `exact?`;
- turn a Galois connection between finite posets into an adjunction and check its triangle identities.

## Prerequisites

The chapter uses [[universe-level|universe levels]] and the type `Type u` of F3 (@def:stl-universe-level), with the reading of Lean from F1. It uses [[category|categories]] and [[opposite-category|opposite categories]] (@def:cat-category, @def:cat-opposite), and [[functor|functors]] and [[natural-transformation|natural transformations]] (@def:fnt-functor, @def:fnt-natural). It also uses the [[yoneda-lemma|Yoneda lemma]] (@thm:yon-lemma) and limits (@def:lim-limit). From Chapters 6 and 7 it uses [[adjunction|adjunctions]] and [[galois-connection|Galois connections]] (@def:adj-adjunction, @def:adj-galois), and the general adjoint functor theorem (@thm:aft-general).
