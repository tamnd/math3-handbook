---
title: Terms, types and propositions
---

In Chapter 1 you used Lean as a tool: you typed a proof, and the infoview showed what was left. This chapter opens the tool. Lean knows one kind of object, the term, and each term has a type. A number is a term of type `ℕ`. A function is a term of a function type. A statement is a type too, and a proof of the statement is a term of that type. @fig:typ-opening puts the two readings side by side.

::: figure fig:typ-opening {fig=f4-typ-opening width=1.0}
Two readings of one picture. On the left, set theory: the number 3 is an element of the set $\mathbb{N}$. On the right, type theory: the term `3` has the type `ℕ`, and the term `h` has the type `2 + 2 = 4`. A statement is a type, and a proof of it is a term of that type.
:::

The chapter builds the language of Lean from this one idea. It starts with terms and their types, and with functions. Then come the dependent function types, in which the type of the result depends on the argument, and the universes, the types of types. With these, propositions become types, and each rule of logic of F1 becomes a rule for terms. The last three sections make new types: the inductive types, the recursion and induction on them, and the equality that Lean checks by computation.

Read the chapter with Lean open, as in Chapter 1. Type each listing, put the cursor on each line, and read what Lean answers.

## Goals

After this chapter you can:

- find the type of a term with `#check`, and say why `(2 : ℕ)` and `(2 : ℝ)` are different terms;
- write functions with `fun`, apply them, and read the curried type `α → β → γ`;
- read a dependent function type, and see `∀` as one;
- say what a universe is, and why `Prop` and `Type` are different;
- write a proof as a term, for each connective and quantifier of F1;
- define an inductive type, and functions on it by pattern matching and by recursion;
- read the recursor `Nat.rec`, and see induction as recursion into `Prop`;
- tell when `rfl` proves an equation and when a proof needs induction.

## Prerequisites

You need Chapter 1 of this book: the editor, the infoview and the four kinds of error. From F1 you need the logic of Chapters 1 and 2, the induction of Chapter 7, and the Peano system and the recursion theorem of Chapter 11 (@def:peano-system, @thm:recursion-theorem). F1, @sec:quantifiers-in-lean and @sec:numbers-in-lean showed some of this chapter in Lean already; here it gets its reasons.
