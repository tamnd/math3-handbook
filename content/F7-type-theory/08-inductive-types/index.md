---
title: "Inductive types and recursors"
---

F4 met the inductive types of Lean as a reader of declarations: a type is given by its constructors, and a function out of it by its recursor. This chapter turns the reading into the rules of formation, introduction, elimination and computation. The type of the recursor is read off from the constructors, one case for each constructor and one induction hypothesis for each recursive argument (@fig:indt-opening).

::: figure fig:indt-opening {fig=f7-indt-opening width=1.0}
The declaration of binary trees and the type of its recursor. Each constructor gives one case of the recursor, and each argument of type `Tree α` adds an induction hypothesis for it. The motive may depend on the tree, so the same recursor defines functions and proves theorems.
:::

The chapter starts from Gödel's System T, whose recursor is the case of ℕ. It then proves the type of the general recursor correct and shows why a constructor may not take an argument of the new type to the left of an arrow. It builds the other types from Martin-Löf's W-types. Families with indices give `Vec α n` and evenness, and structures are inductive types with one constructor. The last section follows Lean as it compiles pattern matching to the recursor.

The Go package `examples/F7/indt` checks strict positivity, writes the recursor and its ι-rules from a declaration, and evaluates System T with a count of the steps. Lean 4.36.0 checks each declaration of the chapter, and its recursors are compared with those of the program.

## Goals

After this chapter you can:

- write terms of System T, count their steps, and prove that they are strongly normalizing;
- read an inductive declaration as rules, and write its recursor and ι-rules;
- use the recursor into `Prop` as induction;
- check strict positivity, and say why a negative constructor breaks normalization;
- write ℕ, lists and trees as W-types, and say where function extensionality is needed;
- tell indices from parameters, and read structures as inductive types with one constructor;
- read the terms that Lean makes from pattern matching, with `brecOn` or `WellFounded.fix`.

## Prerequisites

From F4 you need inductive types and their recursors in Lean (@sec:typ-inductive, @def:typ-recursor, @thm:typ-nat-rec) and structures ([[structure-type|structure types]]). From Chapter 2 you need Tait's method (@sec:stlc-tait) and the step to System T (@sec:stlc-expressive). From Chapter 7 you need the dependent function type $(x : A) \to B$ (@def:dept-pi) and the Σ-type (@def:dept-sigma), from F1 recursion on ℕ, and from F3 well-founded relations.
