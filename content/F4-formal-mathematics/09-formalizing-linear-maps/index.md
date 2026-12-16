---
title: Formalizing a chapter of A1 end to end
---

The chapters before this one taught the parts of Lean one at a time. This chapter puts them together on one piece of real mathematics. It takes Chapter 6 of A1, on linear maps, and turns its definitions, theorems and proofs into one Lean file that the checker accepts. On the way it meets the questions of each formalization. What do we build, and what do we take from the library? How do we state a theorem so that it says what the book says? How do we change a proof on paper into a proof that a machine can check? @fig:fla-opening shows the statements of A1 that the chapter formalizes, and the order in which it does so.

::: figure fig:fla-opening {fig=f4-fla-opening width=1.0}
The statements of A1, Chapter 6 that this chapter formalizes, with an arrow from each statement to each statement that its proof uses. The small label at a node gives the section of this chapter that proves it, or Ex. for an exercise. The two grey nodes come from A1, Chapter 5, and the chapter takes them from Mathlib. The rank-nullity theorem sits in the middle: all corollaries depend on it.
:::

Section 9.1 makes the plan: the statements, their order, what the chapter builds and what it takes from Mathlib, and the layout of the file. Section 9.2 defines linear maps twice, once as an own structure and once as the maps of Mathlib, and proves that the two are the same. Section 9.3 defines the kernel and the image, and proves that they are subspaces and that a map is injective exactly when its kernel is zero. Section 9.4 proves that each linear map of $K^n$ to $K^m$ is a matrix. Section 9.5 explains why the chapter takes dimension theory from Mathlib, and shows the extension of a basis. Section 9.6 proves the rank-nullity theorem twice, once along the proof of A1 and once in five lines with a quotient. Section 9.7 proves the corollaries, and looks at the whole file.

## Goals

After this chapter you can:

- split a chapter of mathematics into statements, find the order in which they depend on each other, and decide what to build and what to take from Mathlib;
- write formal statements for definitions and theorems of a book, with the correct hypotheses, and check them before any proof;
- define a structure for an algebraic notion, prove that it matches the notion of Mathlib, and move between the two;
- use `LinearMap.ker`, `LinearMap.range`, `Submodule`, `Matrix.mulVecLin` and `Module.finrank` in statements and proofs;
- change a proof on paper into a Lean proof, step by step with `have`, and choose objects that make the proof short;
- compare your own proofs with those of Mathlib, and find the lemma of Mathlib that a step needs.

## Prerequisites

You need Chapters 1 to 8 of this book. In particular, you need structures and classes from Chapter 4 (@def:cls-subtype), the hierarchy of algebraic classes from Chapter 5, the searches of Chapter 6, the tactics of Chapter 7, and quotients from Section 8.6. From mathematics you need A1, Chapters 4 to 6: vector spaces, subspaces, bases and dimension (@thm:basis-exists), and linear maps with the rank-nullity theorem (@thm:rank-nullity-maps). Section 9.6 uses quotient spaces from A2, Chapter 2 (@def:quo-quotient-space), but it explains what it needs.
