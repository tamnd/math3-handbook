---
title: Notes
---

## History

Tactics come from the LCF system of Milner and his colleagues at Edinburgh, in the 1970s [@gordon1979]. In LCF a theorem is a value of an abstract type, and only the rules of inference can make values of that type. A tactic is a program that works backwards from a goal: it reduces the goal to subgoals, and it returns a function that turns proofs of the subgoals into a proof of the goal. The *tacticals* combine tactics, as `<;>` and `all_goals` do in Lean. The language ML was made for writing tactics in LCF, and its type system protects the abstract type of theorems. HOL, Isabelle and HOL Light follow this design, and Rocq and Lean took tactics from it.

The other line starts with de Bruijn. In Automath, from the late 1960s, a proof is a term, and a small program checks that the term has the type of its statement [@debruijn1970]. There are no tactics, and the proof terms are written by hand. Lean joins the two lines: its proofs are terms in the style of Automath, and its tactics build them in the style of LCF. Barendregt and Wiedijk gave the name "de Bruijn criterion" to the property that a small independent program can check the proofs. Their survey of 2005 compares the proof assistants of the time by it [@barendregt2005].

The result that choice gives the excluded middle was found more than once. Bishop set a form of it as a problem in his book on constructive analysis of 1967. Diaconescu proved it in 1975 for toposes: in a topos in which the axiom of choice holds, the logic is classical [@diaconescu1975]. Goodman and Myhill gave a short proof for constructive set theory in 1978 [@goodman1978]. The proof of `Classical.em` in the core library of Lean follows the same argument, with `propext` and `funext` in the place of the extensionality of sets.

The tactic framework of Lean 4 is written in Lean itself, so users can write new tactics in the language of their proofs [@demoura2021]. Several tactics of this chapter, such as `use`, `push`, `gcongr` and `positivity`, are part of Mathlib and not of the core library [@mathlib2020].

## Where it goes

Chapter 4 adds structures and type classes, and with them the instance search that the elaborator does in @fig:tac-pipeline. Chapter 6 is about finding lemmas, with `exact?` as one tool among several. Chapter 7 opens the tactics that search, such as `simp`, `omega`, `linarith` and `positivity`, and shows what their terms look like. Outside this book, F2 Logic proves the soundness of a proof system, which is the theorem behind the trust in a kernel. F7 Type Theory gives the rules that the kernel checks, the proof of Diaconescu's theorem, and the consistency of the three axioms with the theory.

## Other books

*Theorem Proving in Lean 4* [@avigad2024tpil] has a chapter on tactics with more of their options, and a chapter on axioms and computation that treats `propext`, `Quot.sound` and `Classical.choice` in more depth. *The Mechanics of Proof* [@macbeth2023] teaches the proofs of a first course with a small set of tactics, and it is a good place to practise the tactics of @sec:tac-basic. The Natural Number Game [@buzzard2023] practises `rw`, `induction` and `intro` on the natural numbers, one level at a time. For the history and the design of proof assistants, the survey of Barendregt and Wiedijk [@barendregt2005] is short and clear.
