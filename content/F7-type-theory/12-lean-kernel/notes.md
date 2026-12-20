---
title: Notes
---

## History

De Bruijn designed Automath so that a small checker would read every proof, and his account of the language states the idea that F4 calls the de Bruijn criterion [@debruijn1970]. Diaconescu proved in 1975 that a topos in which the axiom of choice holds is Boolean [@diaconescu1975], and Goodman and Myhill gave the argument for constructive set theory [@goodman1978]. De Moura, Kong, Avigad, van Doorn and von Raumer described the first Lean in 2015, with a small kernel kept apart from the elaborator [@demoura2015]. De Moura and Ullrich described Lean 4, a new implementation in which most of the system is written in Lean itself [@demoura2021]. Carneiro wrote down the type theory of Lean 3 in full and built its model in set theory [@carneiro2019], and later wrote the kernel of Lean 4 again in Lean as `lean4lean` [@carneiro2024].

## Where it goes

Chapter 13 measures the strength of the type theory whose kernel this chapter read: the consistency of Lean relative to set theory with inaccessible cardinals, stated here with @thm:lkern-carneiro, is its subject.

## Other books

[@leanreference2026] gives the axioms of Lean, the export format and the external kernels, with the advice on validating a proof. [@avigad2024tpil] introduces the axioms and quotients of Lean from the side of the user. [@carneiro2019] gives the full rules of the kernel of Lean 3 and the proofs of the facts in @thm:lkern-carneiro.
