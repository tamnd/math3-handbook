---
title: Notes
---

## History

Russell's hierarchy of types [@russell1908] and Martin-Löf's first theory, with `V : V` [@martinlof1971], are the two answers of @sec:univ-why. Girard showed in his thesis that the system U, and so the second answer, is inconsistent [@girard1972]. Martin-Löf then replaced the type of all types by a hierarchy of universes.

Coquand studied the consistency of extensions of higher-order logic and of the calculus of constructions, and found more systems to which the paradox applies [@coquand1986]. Hurkens cut the term of the paradox down to a short one in λU⁻, built on a universe with the maps $\sigma$ and $\tau$, and studied how it reduces [@hurkens1995]. Harper and Pollack showed how a checker can infer universe levels and solve the constraints between them, which made universe polymorphism practical [@harper1991]. Carneiro wrote down the type theory of Lean, with its levels, the impredicative `Prop`, definitional proof irrelevance and subsingleton elimination, and built a set model of it with inaccessible cardinals [@carneiro2019].

## Where it goes

Chapter 11 reads `Eq` as an identity type, and the irrelevance of @prop:univ-irrelevance gives uniqueness of identity proofs. Chapter 12 shows where the kernel of Lean checks proof irrelevance and levels, and adds `Classical.choice`, the one way out of `Nonempty`. Chapter 13 compares the strength of Lean with that of ZFC.

## Other books

[@avigad2024tpil] introduces the universes of Lean, universe polymorphism and the impredicative `Prop` from the side of the user. [@carneiro2019] gives the full rules of the type theory of Lean, with the conditions on large elimination.
