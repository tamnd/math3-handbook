---
title: Notes
---

## History

Gödel proved in 1931 that a consistent formal system that contains arithmetic does not prove its own consistency [@godel1931]. Aczel interpreted constructive set theory in Martin-Löf type theory with one universe and W-types, with sets as well-founded trees [@aczel1978]. Martin-Löf gave his type theory in lectures in Padua in 1980, published in 1984 [@martinlof1984]. Griffor and Rathjen measured the strength of Martin-Löf type theories with a universe and W-types against subsystems of second-order arithmetic [@griffor1994]. Werner compared the calculus of inductive constructions with ZFC and inaccessible cardinals in both directions, and checked the encoding of set theory in Coq [@werner1997]. Carneiro wrote down the type theory of Lean 3 in full and built its set model, which makes Lean consistent if ZFC with $n$ inaccessibles is consistent for each $n$ [@carneiro2019].

## Where it goes

F13 measures the strength of theories by ordinals, and gives the analysis of the predicative type theories of @sec:tstr-weak. The groupoid model of Chapter 11 is a model of type theory in which a type is not a set. F11 continues it with the models of homotopy type theory, in which a type is a space.

## Other books

[@girard1989] proves the normalization of System T and of System F, which gives the consistency proofs of @sec:tstr-ways. [@sorensen2006] gives the normalization proofs with the reading of proofs as terms that @sec:tstr-canonicity uses. [@kunen2011] builds the cumulative hierarchy behind the set models of @sec:tstr-set-model and @sec:tstr-strength. [@carneiro2019] gives the rules of Lean 3 and the proofs of @thm:tstr-carneiro.
