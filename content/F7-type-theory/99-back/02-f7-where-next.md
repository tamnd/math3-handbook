---
title: Where to go next
---

You can now write λ-terms, type them, and prove that typed terms have no infinite reductions, by Tait's method for simple types and by Girard's reducibility candidates for System F. You can turn a proof into a program and back, eliminate cuts from a sequent derivation, and read a free theorem from a polymorphic type. You have built type checkers for dependent types, written the recursors of inductive types, and followed the calculus of inductive constructions down to the kernel of Lean. You know what Lean checks and what it trusts, and how strong its type theory is. These skills open several roads.

## F13 Proof Theory

Chapters 4 and 6 proved cut elimination for intuitionistic propositional logic and the normalization of System F, and Chapter 13 compared the strength of theories. F13 measures the strength of a theory by the ordinals that it can prove well ordered and by the functions that it can prove total. It proves Gentzen's theorem on the consistency of Peano arithmetic by cut elimination up to the ordinal $\varepsilon_0$. It needs F3 and F5 as well.

## F11 Homotopy Type Theory

Chapter 11 read a proof of an equality as a path, and stated the univalence axiom. F11 builds mathematics on that reading: types behave like spaces, higher inductive types such as the circle are types with paths as constructors, and homotopy groups of spheres are computed by programs. Its milestone is the Freudenthal suspension theorem. It needs G5 as well.

## F24 Large-Scale Formalization

Chapter 12 read the kernel of Lean and the axioms that a theorem uses. F24 is about the other end: how a large project of formal mathematics is designed, planned and checked, with Mathlib as the main example. It needs A10 Homological Algebra as well.

## F3 Set Theory

The Link sections of Chapters 10 and 13 named ZFC, the cumulative hierarchy and inaccessible cardinals, and Chapter 13 placed the type theories of this book among the set theories. F3 develops these from the axioms: ordinals and cardinals, the axiom of choice, and the cumulative hierarchy, in which the stage at an inaccessible cardinal is a model of ZFC. Its last chapter reads sets in Lean.

## F6 Category Theory

The Link sections of Chapters 3, 5 and 11 named cartesian closed categories, natural transformations and equivalences of categories. F6 develops them in full. The simply typed λ-calculus is the internal language of a cartesian closed category, and the free theorems of Chapter 5 are natural transformations. F10 Topos Theory, which builds on F6, studies the toposes, categories with an internal logic in which you can reason as with sets.

## F5 Computability

The Link section of Chapter 1 named the λ-calculus as a model of computation. F5 proves that the λ-calculus computes exactly the partial recursive functions, and that no algorithm decides whether a λ-term has a normal form. Chapter 2 of this book showed why no typed calculus that always stops can compute every computable function.

## Other books

The notes at the end of each chapter name the books and papers that go further on its topic. The book of Girard, Lafont and Taylor is a short companion to Part II. The book of Sørensen and Urzyczyn covers Parts I and II and the λ-cube in more detail, and the book of Nederpelt and Geuvers is a gentle second view of Part III. Barendregt's book is the reference on the untyped λ-calculus. The book on homotopy type theory, written by many authors in 2013, is the base of F11.
