---
title: "Homotopy type theory and Lean"
---

Lean checks proofs in a type theory with Π-types, Σ-types, inductive types and universes. It has an equality `Eq` with a constructor `rfl` and with path induction. So we could hope to type this book into Lean, chapter by chapter. The first definition of Chapter 6 already shows that this fails. In Lean every loop is `rfl`, the circle has one point, and univalence is false. One rule of the kernel does all this, and this chapter finds it.

Then we look at what stays. Some theorems of the book are theorems of Lean, others are true there for a trivial reason, and some are false. Lean can still speak about spaces, but it builds them from sets: as groupoids, as simplicial sets, or as topological spaces. We prove that the nerve of a groupoid fills all horns, and we list what Mathlib knows about the homotopy groups of spaces. A small type checker in Go shows a type theory without the rule. The last section is a map of the volume, with the axioms of each main theorem. @fig:hlea-two-equalities shows the difference that everything else rests on.

::: figure fig:hlea-two-equalities {fig=f11-hlea-two-equalities width=0.9}
Two equalities with the same introduction rule and the same induction principle. On the left the equality of Lean, a proposition: two proofs $p$ and $q$ of $a = b$ are equal by a rule of the kernel. On the right the identity type of this book, a type like any other: between two of its elements there is again an identity type, and it can be empty.
:::

## Goals

After this chapter you can:

- name the rule of Lean that makes every type a set, and prove that univalence is false in Lean;
- prove that a type of Lean with the universal property of the circle has one element, and say which half of the property the proof uses;
- say for a theorem of this book if it is false, trivial or useful in Lean, and why;
- carry an algebraic structure along an `Equiv`, and compare this with transport along a path of types;
- fill the horns in the nerve of a groupoid, and find the places where the proof needs inverses;
- read the rules of a small checker for identity types, and explain why it rejects a proof of axiom K;
- find for each main theorem of the volume the axioms that its proof uses.

## Prerequisites

From F7 you need the [[identity-type|identity types]] with [[path-induction|path induction]], [[axiom-k]] and the [[uniqueness-of-identity-proofs|uniqueness of identity proofs]] (@def:idty-uip). You also need the [[definitional-proof-irrelevance|proof irrelevance]] of the kernel of Lean (@prop:lkern-proof-irrelevance). From F4 you need to read small programs and proofs in Lean. From this volume you need Sections 1.2 to 1.6, the action groupoids of @sec:pths-groupoid-models and the transport of structure of @sec:uafe-structure. You also need the [[h-set|sets]] of Chapter 5, and the circle and the suspension of Chapter 6. The tables of @sec:hlea-sets and @sec:hlea-known name theorems of all chapters, and you can read the rows that you know.
