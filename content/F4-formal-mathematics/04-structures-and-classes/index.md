---
title: Structures, classes and instances
---

In A1 a vector space is a set with two operations and eight axioms. In Mathlib it is a structure: a value that holds the operations and the proofs of the axioms in its fields. Lean finds these structures for you. When you write `u + v` for two vectors of `Fin 3 → ℝ`, Lean looks up the addition in a table of instances, and when a lemma about vector spaces needs `Module ℝ (Fin 3 → ℝ)`, Lean builds it from smaller pieces. @fig:cls-opening shows a part of the classes that Mathlib uses for algebra.

::: figure fig:cls-opening {fig=f4-cls-opening width=1.0}
A part of the algebraic hierarchy of Mathlib. A solid arrow goes from a class to a class that extends it, and some classes between them are left out. The dashed arrows show that `Module R M` needs `Semiring R` and `AddCommMonoid M` as arguments. On the right, the eight axioms of a vector space from A1, each with the Mathlib lemma that states it.
:::

The chapter starts with structures, the records of Lean, and with subtypes, which attach a proof to a value. Section 4.3 turns a structure into a class, and Section 4.4 says how Lean finds instances of classes, and why two ways to find one instance must give the same answer. Section 4.5 reads the hierarchy of the figure, and compares `Module` with the axioms of A1. The last two sections treat two families of classes that you meet in each proof: the coercions, which move a number from `ℕ` to `ℝ`, and the decidable propositions, which a program can test.

## Goals

After this chapter you can:

- define a structure with data and proofs, build its values and use its projections;
- use a subtype, and say when Mathlib bundles a map with its proofs;
- define a class and its instances, and write a function that takes an instance argument;
- read the output of `#synth`, and explain how Lean finds an instance and what a diamond is;
- read the fields of `Group` and `Module`, and match them with the axioms of A3 and A1;
- move between `ℕ`, `ℤ`, `ℚ` and `ℝ` with casts, and simplify casts with `push_cast` and `norm_cast`;
- say when a proposition is decidable, and what `decide` and `if` need from it.

## Prerequisites

You need Chapters 2 and 3 of this book: inductive types and their constructors (@def:typ-inductive-type), and tactic proofs. From A1 you need the axioms of a vector space (@def:vector-space). Groups appear as an example; A3 gives their theory, and here you only need the axioms.
