---
title: Notes
---

## History

Hilbert and Ackermann posed the decision problem in their book on logic of 1928 [@hilbert1928], and called it the main problem of mathematical logic. An answer yes would have needed only an algorithm. The answer no needed a definition of all algorithms. In 1936 Church, with the λ-calculus and the recursive functions, and Turing, with his machines, gave two such definitions and proved that no algorithm decides validity [@church1936; @turing1937]. Chapters 2 to 5 return to their models.

Register machines came later, as a model closer to the computers of the 1950s, which had a few registers and conditional jumps. Melzak, Minsky and Lambek described such machines independently around 1961. Minsky used them in his work on the tag systems of Post, and proved that a machine with two counters can simulate any Turing machine [@minsky1961]. His book [@minsky1967] made the "program machine" with instructions for adding and subtracting one widely known. Lambek's "infinite abacus" has places with counters and a diagram for each program [@lambek1961]. Shepherdson and Sturgis wrote the systematic account [@shepherdson1963]: they defined the unlimited register machine, reduced its instructions to a small set, and proved that it computes exactly the partial recursive functions.

Cutland's textbook [@cutland1980] built a first course on computability on the unlimited register machine, and the notation of this chapter for partial functions, $f(x) \downarrow$, $f(x) \uparrow$ and $\simeq$, follows his. Euclid's algorithm is the oldest algorithm still in use, and Knuth begins his account of algorithms with it [@knuth1968, Section 1.1].

## Where it goes

Chapter 2 defines Turing machines and compiles register programs into them. Chapter 3 defines the primitive recursive functions, and Chapter 4 adds the search of @exr:rgm-search and proves that the partial recursive functions are exactly the computable functions of @def:rgm-computable. Chapter 5 computes with the λ-calculus. The numbering of @sec:rgm-counting becomes the universal program of Chapter 6, which computes $\varphi_e(x)$ from $e$ and $x$, and the diagonal function $d$ becomes the halting problem. The decidable sets of @def:rgm-decidable meet the sets on which a program halts in Chapter 8. Chapter 14 counts the steps that this chapter ignored.

## Other books

[@cutland1980, Chapters 1 and 2] treats the unlimited register machine and its computable functions at the level of this chapter, with joining of programs and subroutines. [@minsky1967, Chapters 11 and 14] treats program machines with registers and their equivalence with Turing machines. [@shepherdson1963] is the primary source and still readable.

Mathlib does not have register machines. It defines computability through `Nat.Partrec`, the partial recursive functions on $\mathbb{N}$, with the type `Nat.Partrec.Code` of their programs and the evaluation `Nat.Partrec.Code.eval` [@mathlib2026]. `Computable f` and `Partrec f` say that a function between types with codes is computable, and `ComputablePred p` says that a predicate is decidable in the sense of @def:rgm-decidable. A partial function $A \rightharpoonup B$ is `PFun A B`, with values in the type `Part B` of values that may be undefined. The pairing is `Nat.pair`, with the inverse `Nat.unpair` and the lemmas `Nat.unpair_pair` and `Nat.pair_unpair` of @exr:rgm-lean, and `Primrec.nat_pair` says that it is primitive recursive. Mathlib's pairing is Szudzik's, not the pairing $\pi$ of F1, which shows that any computable bijection serves.
