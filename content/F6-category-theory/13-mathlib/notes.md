---
title: Notes
---

## History

The Mathlib paper of 2020 describes the library in Lean 3 [@mathlib2020]. In December 2019 its folder `category_theory` had $6299$ lines of code and $1560$ declarations, with limits and colimits, monadic adjunctions and monoidal categories. The paper explains the choices of @sec:ctml-bundled: classes of structures in the semi-bundled form `group X`, and morphisms bundled with their proofs. It also names the automation of @sec:ctml-automation. The axioms of many structures of the category theory library had the auto-param `obviously`, which ran the tactic `tidy`, so that proofs of functoriality and naturality could be left out. The attribute `reassoc` made the `_assoc` lemmas for `simp`.

Mathlib was then ported to Lean 4, and the book pins a version of the Lean 4 library [@mathlib2026]. There the default proof of the axioms is `cat_disch`, which runs `aesop_cat`, a rule set of the tactic `aesop`. The morphisms of `Type u` and of the bundled categories are structures, such as `TypeCat.Hom` and `GrpCat.Hom`, around the functions and homomorphisms. A `TypeCat.Hom` holds a `TypeCat.Fun`, a one-field structure that holds the function.

## Where it goes

F7 Type Theory states the rules that Lean checks, among them the universes of @sec:ctml-categories, and F24 Large-Scale Formalization treats the management of a large library such as Mathlib. The Lean files of `Math3/F6` tie each chapter of the book to the names of this chapter. To read further in Mathlib, start from a file of @fig:ctml-map and follow its imports.

## Mathlib

Each section of the chapter names its own definitions. The definitions are tied as follows: `CategoryTheory.Category` to @def:ctml-category; `CategoryTheory.Bundled`, `CategoryTheory.ConcreteCategory` and `GrpCat` to @def:ctml-bundled; `CategoryTheory.Limits.HasLimit` to @def:ctml-has-limit. The results are tied as follows: `CategoryTheory.Limits.Types.limitCone` to @prop:ctml-types-limits, `GrpCat.adj` to @thm:ctml-free-group-adjunction, and `CategoryTheory.yonedaEquiv` to @thm:ctml-yoneda. The project ties `Monotone.functor` to @prop:ctml-functor-monotone and `GaloisConnection.adjunction` to @thm:ctml-galois-adjunction.

## Other books

The Mathlib paper [@mathlib2020] is an account of the design of the library by its authors, with its type classes and its conventions for names. The documentation of Mathlib, generated from the source of the version that the book pins [@mathlib2026], lists each name of the chapter with its statement and its file.
