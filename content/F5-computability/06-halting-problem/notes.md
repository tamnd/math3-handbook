---
title: Notes
---

## History

Turing built the universal machine in 1936. In the same paper he proved that no machine decides whether a machine prints infinitely many digits, and drew from it that the Entscheidungsproblem has no solution [@turing1937]. Church had reached the same answer a few months earlier [@church1936]. The halting problem in the form of this chapter, about programs that halt, is a later rephrasing of Turing's result. Kleene introduced the indices of partial recursive functions and the s-m-n theorem in 1938, in a paper on notations for ordinals [@kleene1938]. Radó defined the busy beaver functions in 1962 and proved that they grow faster than every computable function [@rado1962]. The Collatz problem goes back to the 1930s, and Lagarias surveyed what is known about it [@lagarias1985].

## Where it goes

Chapter 7 reduces other problems to $K$ with the s-m-n theorem and proves Rice's theorem, that every nontrivial property of the functions computed by programs is undecidable. Chapter 8 studies the sets that dovetailing lists, the computably enumerable sets, and proves the recursion theorem with the padding lemma. Chapter 9 draws Gödel's incompleteness theorem from the undecidability of $K$, and Chapter 10 places $K$ and the set of total programs in the arithmetical hierarchy. Chapter 14 turns from whether a program halts to how many steps it takes, the question that @prop:halt-time-bound leaves open.

## Other books

[@cutland1980] proves the universal program, the s-m-n theorem and the undecidability of the halting problem for unlimited register machines, close to the form here. [@kleene1952] gives the same results for general recursive functions and Turing machines. Mathlib has the universal function as `Nat.Partrec.Code.eval`, the s-m-n theorem as `Nat.Partrec.Code.smn` and the halting problem as `ComputablePred.halting_problem` [@mathlib2026].
