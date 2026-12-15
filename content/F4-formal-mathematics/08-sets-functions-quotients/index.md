---
title: Sets, functions and quotients in Lean
---

F1 built mathematics on sets, functions and equivalence relations. Lean builds it on types. This chapter shows how the notions of F1 live inside type theory. A set is a predicate on a type, and a bijection is a structure with an inverse. A finite set is a list without order and repetition, and a quotient is a new type with its own rule of equality. @fig:sfq-opening shows the first of these ideas.

::: figure fig:sfq-opening {fig=f4-sfq-opening width=1.0}
The set of even numbers below 8 drawn three ways. Left: a region of the type `ℕ`. Middle: the predicate that sends each number to the statement `Even x`, true or false. Right: the subtype `↥s`, whose terms are pairs of a number and a proof that it is in `s`.
:::

Section 8.1 defines sets as predicates and proves the identities of F1 again. Section 8.2 treats images and preimages. Section 8.3 treats injective, surjective and bijective maps, and the structure `Equiv` that holds a map together with its inverse. Section 8.4 treats finite sets, finite types and the principle of the pigeonhole. Section 8.5 turns a set into a type. Section 8.6 builds quotients, the integers modulo $n$ and the rationals. Section 8.7 explains the two principles of extensionality, for functions and for propositions, and shows that the first is a theorem in Lean.

## Goals

After this chapter you can:

- read and write sets in Lean, and prove identities of sets with `ext`, `rintro` and `simp`;
- prove facts about images and preimages with the pattern `⟨x, hx, rfl⟩`;
- prove that a map is injective or surjective, and build an `Equiv` with its inverse;
- explain why a bijection gives an `Equiv` only with the axiom of choice;
- compute with `Finset`, prove sums by induction, and use the principle of the pigeonhole;
- use a set as a type, with its coercion to the ambient type;
- build a quotient from a setoid, define a function on it with `Quotient.lift`, and prove that it is well defined;
- explain function extensionality and propositional extensionality, and prove the first from `Quot.sound`.

## Prerequisites

You need Chapters 1 to 7 of this book. In particular, you need structures and subtypes from Chapter 4 (@def:cls-subtype), the axioms of the kernel from Section 3.7 (@def:tac-standard-axioms), and the tactics of Chapter 7. From F1 you need sets (Chapter 4), functions (Chapter 5), equivalence relations and quotients (Chapter 6), and finite sets and counting (Chapter 10).
