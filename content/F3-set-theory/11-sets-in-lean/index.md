---
title: "Sets in Lean: types, Set, Cardinal, Ordinal and ZFSet"
---

Each chapter of this volume ended with a section in Lean. This chapter collects those sections and explains the foundation under them. Lean is not built on ZFC. Its objects are terms, and each term has a type. So the questions of this volume, about sets, sizes and well-orders, take four different forms in Lean, and @fig:stl-opening shows them.

::: figure fig:stl-opening {fig=f3-stl-opening width=0.95}
The four ways of this chapter to talk about size in Lean. A `Set α` is a predicate on a type. A `Cardinal` is a type up to equivalence, an `Ordinal` is a well-order up to isomorphism, and a `ZFSet` is a pre-set up to extensional equality.
:::

Section 11.1 explains `Set α`, the type of predicates on a type, and how it differs from a set of ZFC. Sections 11.2 and 11.3 build cardinals and ordinals as quotients, and they meet the universes of Lean. Section 11.4 is about choice, which is an axiom of Lean. Section 11.5 builds `ZFSet`, a model of ZFC inside Lean. Section 11.6 proves the milestone of this volume again in Lean, and Section 11.7 compares the classes of ZFC with the universes of Lean.

All the listings of this chapter were checked with Lean 4 and Mathlib. Each exercise is a piece of Lean to complete, and each solution compiles.

## Goals

After this chapter you can:

- read `Set α` as the type of predicates on `α`, and prove small facts about sets with `ext` and `simp`;
- explain how Mathlib builds `Cardinal` and `Ordinal` as quotients, and why they live one universe up;
- read the Burali-Forti paradox as the statement `not_small_ordinal` about universes;
- find the three axioms of Lean with `#print axioms`, and tell where a proof uses choice;
- explain how pre-sets and their quotient `ZFSet` give a model of ZFC, and find the axioms of ZFC as theorems of Mathlib;
- follow the Lean proof that $2^{\aleph_0} \ne \aleph_\omega$ step by step;
- compare the proper classes of ZFC with the universes of Lean.

## Prerequisites

You need the axioms of Chapter 1, with classes and the theorem that there is no universal set (@def:zfc-class, @thm:zfc-no-universal-set, @def:zfc-zfc). You need order types and the Burali-Forti paradox from Chapter 3 (@def:wo-order-type, @thm:wo-burali-forti), cardinals from Chapter 6 (@def:crd-cardinal, @thm:crd-hessenberg), and Zorn's lemma from Chapter 7 (@thm:cho-zorn). Section 11.6 uses König's theorem and its corollary from Chapter 8 (@thm:cof-konig, @cor:cof-continuum-not-aleph-omega). You need to read short Lean proofs, as F1, Chapter 12 teaches.
