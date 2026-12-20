---
title: "Universes, impredicativity and proof irrelevance"
---

F4 met the universes of Lean as a stack: `Prop`, then `Type`, then `Type 1`, each one a term of the next. It stated that a type theory with a type of all types is inconsistent, and left the proof to this volume (@prop:typ-no-type-in-type). This chapter gives the proof, and it explains the rules that Lean uses in place of a type of all types (@fig:univ-opening).

::: figure fig:univ-opening {fig=f7-univ-opening width=1.0}
The universes of Lean with some of their types. `Prop` holds the statements, among them `∀ p : Prop, p → p`, which quantifies over `Prop` and stays in it. `Type` holds `ℕ`, `ℕ → Prop` and `Bool`. `Type 1` holds `Type` and `∀ α : Type, α → α`, which quantifies over `Type` and so moves up one level. Each universe is a term of the universe above it.
:::

The Go package `examples/F7/univ` decides inequalities of level expressions and runs the test for large elimination on inductive declarations. It also checks Hurkens's term in the checker of Chapter 7 with a type of all types, where the term reduces with no end. Lean 4.36.0 checks the universes of the chapter, and it checks a proof that a universe with a code for each type gives `False`.

## Goals

After this chapter you can:

- tell universes as types from universes as codes, and say what cumulativity adds and what `ULift` does in its place;
- compute the universe of a Π-type in Lean with `imax`, and decide an inequality between level expressions;
- explain why a Π-type into `Prop` is a proposition, and what this gives and costs;
- follow Hurkens's form of Girard's paradox term by term, and say why its term has no normal form;
- state definitional proof irrelevance, and decide which inductive propositions may eliminate into `Type`;
- read a universe as a set of inaccessible size.

## Prerequisites

From F4 you need the universes of Lean (@def:typ-universe), proof irrelevance (@prop:typ-proof-irrelevance) and inductive types. From Chapter 5 you need the encodings of data and connectives in System F (@def:sysf-encoding, @prop:sysf-connectives). From Chapter 7 you need pure type systems (@def:dept-pts), their properties (@lem:dept-pts-basic, @thm:dept-subject-reduction) and the calculus of constructions (@def:dept-coc). From Chapter 8 you need inductive declarations and recursors (@def:indt-declaration, @def:indt-recursor).
