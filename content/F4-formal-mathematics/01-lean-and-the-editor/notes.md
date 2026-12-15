---
title: Notes
---

## History

The first program built to check mathematics line by line was Automath. N. G. de Bruijn started it at Eindhoven in 1967, and the first description in print is from 1970 [@debruijn1970]. Its users wrote definitions, statements and proofs in a formal language, and a program checked each line against the rules of the language. The largest early text was the thesis of L. S. van Benthem Jutting, finished in 1977 [@vanbenthemjutting1977]. It put all of Landau's *Grundlagen der Analysis*, the construction of the number systems from the natural numbers to the complex numbers, into Automath, and the computer checked it. Chapter 2 comes back to the ideas of Automath, which live on in Lean.

Leonardo de Moura started Lean in 2013 at Microsoft Research. Lean 4, a new version in which most of Lean is written in Lean itself, was described in 2021 [@demoura2021]. Mathlib began in 2017 as the library of Lean 3, written by a community of mathematicians and computer scientists [@mathlib2020]. Its move to Lean 4 was declared complete on 16 July 2023. Since then Mathlib has grown each week, and its version is named after the version of Lean that it needs, as in @sec:ide-project.

The habits of @sec:ide-help, the chat, the minimal working example and the free documentation, come from the community around Mathlib [@leancommunity2026].

## Where it goes

Chapter 2 opens the box that this chapter used as a tool. It says what a term and a type are, why `2 + 2 = 4` has the type `Prop`, and why a proof is a term. Chapter 3 says what a tactic builds, and what the kernel of Lean checks when it accepts a proof; there you meet `propext` and the other axioms of `#print axioms` again. Chapter 6 turns the help of @sec:ide-help into a method to find any lemma of Mathlib. Chapter 11 shows a large Lake project, the Lean library of this series, and how its versions are kept in step with the books. Outside this book, F7 Type Theory gives the rules that Lean checks.

## Other books

*Theorem Proving in Lean 4* [@avigad2024tpil] is the standard guide to the language, and the companion of Chapters 2 to 4 of this book. *Mathematics in Lean* [@avigad2020mil] teaches proofs with Mathlib, from inequalities to topology, with a project of exercises. Both are free, and both start with the install of this chapter. The community web site [@leancommunity2026] lists more courses, and the language reference at `lean-lang.org` describes the language in full. Heather Macbeth's *The Mechanics of Proof* [@macbeth2023] is a first course in proofs in Lean, at the level of F1. The Natural Number Game [@buzzard2023] runs in the web browser and needs no install; it is a good place to practise reading the infoview. For the version of Mathlib that you use, the documentation [@mathlib2026] is the reference for names and statements.
