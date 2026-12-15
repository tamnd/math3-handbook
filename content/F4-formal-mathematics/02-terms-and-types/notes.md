---
title: Notes
---

## History

Types began as a cure for a paradox. Russell found in 1901 that the set of all sets that are not elements of themselves leads to a contradiction. In 1908 he proposed a hierarchy of types, in which a collection can contain only objects of a lower type [@russell1908]. Church gave the simple theory of types in 1940 as a typed lambda calculus [@church1940]. In it each term has a type, functions have function types, and a statement is a term of a type of truth values. The types `α → β` of @sec:typ-functions come from Church.

The reading of propositions as types came in steps. Curry noticed in 1934 that the types of the basic combinators of his combinatory logic are the axioms of the logic of implication [@curry1934]. Howard extended the match to the natural deduction of all of intuitionistic logic in a manuscript of 1969, with dependent types for the quantifiers; it was printed in 1980 [@howard1980]. In the same years de Bruijn built Automath on the same idea, independently: in Automath a proof is a term of the type of its statement, and checking a proof is checking a type [@debruijn1970].

Martin-Löf gave a dependent type theory as a foundation of constructive mathematics. His first version of 1971 had a type of all types, and Girard showed in his thesis of 1972 that it was inconsistent [@girard1972]. Martin-Löf replaced it by a predicative theory with a sequence of universes [@martinlof1975], and the lectures of 1984 [@martinlof1984] are the standard account. Girard's thesis also gave System F, the calculus of polymorphic functions. Coquand and Huet joined dependent types and the impredicative type of propositions of System F in the calculus of constructions of 1988 [@coquand1988], and Coquand and Paulin added inductive types to it in 1990 [@coquand1990]. The result, the calculus of inductive constructions, is the logic of Rocq (formerly Coq). With changes it is also the logic of Lean, which adds proof irrelevance by definition, quotient types, and universes `Sort u` with `Prop` at the bottom [@demoura2021]. The short form of Girard's paradox in @prop:typ-no-type-in-type is due to Hurkens [@hurkens1995].

## Where it goes

Chapter 3 shows what a tactic adds to the term of a proof, and what the kernel checks when it accepts the term. Chapter 4 builds structures and classes from the inductive types of @sec:typ-inductive. Chapter 8 returns to sets as predicates on types, from @sec:typ-terms. Outside this book, F2 Logic gives the rules of natural deduction, which are the introduction and elimination rules of @fig:typ-connectives-table. F7 Type Theory gives the formal rules of the calculus of inductive constructions, the proof of Girard's paradox, and the theorems about the kernel that this chapter uses without proof.

## Other books

*Theorem Proving in Lean 4* [@avigad2024tpil] covers the material of this chapter in its chapters on dependent type theory, propositions and proofs, inductive types and induction and recursion, in more detail on the syntax. The Natural Number Game [@buzzard2023] builds the natural numbers from `zero` and `succ` as in @sec:typ-inductive, and proves the rules of arithmetic one at a time. For the theory, the lectures of Martin-Löf [@martinlof1984] are short and clear, and the paper of Howard [@howard1980] is worth reading for its own account of propositions as types.
