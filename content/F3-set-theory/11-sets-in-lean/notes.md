---
title: Notes
---

## History

Lean is a theorem prover and programming language whose fourth version Leonardo de Moura and Sebastian Ullrich described in 2021 [@demoura2021]. Mathlib, its library of mathematics, was described in 2020 by its community [@mathlib2020]. The pre-sets and the model `ZFSet` of Section 11.5 are in two files of Mathlib by Mario Carneiro. Their copyright line gives the year 2018, and they come from the Lean 3 version of the library.

The core library of Lean proves the law of excluded middle from choice, with an argument that its source names Diaconescu's theorem. The proof uses the axioms of propositional and function extensionality as well, as Section 11.4 says.

The Flypitch project of Jesse Michael Han and Floris van Doorn gave a formal proof, in Lean, of the independence of the continuum hypothesis [@han2020]. Han started the project at the University of Pittsburgh in August 2018. The proof that ZFC does not prove the continuum hypothesis was complete in April 2019, and the proof of both directions in September 2019. It uses Boolean-valued models, with Cohen forcing for the failure of the continuum hypothesis and a forcing that is closed under countable sequences for the hypothesis itself.

## Where it goes

F4 studies the type theory under Lean: terms, types, universes and the rules of the kernel. This chapter used the universes and the quotients of that theory without its rules. F9 proves the independence of the continuum hypothesis on paper, with forcing, which Flypitch did in Lean.

## Other books

The paper on Mathlib [@mathlib2020] explains the design of the library, with its type classes and its conventions for names. The paper on Lean 4 [@demoura2021] describes the system. The Mathlib files `Mathlib/SetTheory/ZFC/PSet.lean` and `Mathlib/SetTheory/ZFC/Basic.lean` are the source for Section 11.5, and their comments explain the construction.
