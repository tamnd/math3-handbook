---
title: Notes
---

## History

Dedekind proved in 1888 that a function on the natural numbers may be defined by giving its value at $0$ and a rule for the next value, and he defined addition, multiplication and powers in this way [@dedekind1888]. Skolem built the arithmetic of the natural numbers in 1923 from such definitions and proofs by induction, without quantifiers over all numbers [@skolem1923]. His paper is the start of what is now called primitive recursive arithmetic.

Gödel used the class in 1931 to number the formulas and proofs of a formal system, and showed that "$x$ is the number of a proof of the formula with number $y$" is in it [@godel1931]. He called these functions recursive; the name primitive recursive came later, to tell them apart from wider classes, among them the μ-recursive functions of Chapter 4.

Ackermann, working on Hilbert's program for the foundations of arithmetic, gave in 1928 a function of three arguments, whose first levels are addition, multiplication and powers, and proved that it grows too fast for the class [@ackermann1928]. Péter turned it into a function of two arguments in 1935, defined by a nested recursion, and left the class both by its growth and by a diagonal argument [@peter1935]. Robinson gave in 1948 the simple form of @def:prec-ackermann [@robinson1948], which most books use.

Meyer and Ritchie defined the LOOP programs in 1967 [@meyer1967]. They proved @thm:prec-loop, and sorted the primitive recursive functions by the depth of the loops into a hierarchy in which the depth bounds both the growth of the values and the time of a run.

## Where it goes

Chapter 4 adds an unbounded search to the rules of this chapter and gets the μ-recursive functions, which are partial, and proves that they are the functions that register programs compute. Its normal form theorem uses that the steps of a run are a primitive recursive predicate, which rests on @prop:prec-coding. Chapter 6 builds a universal program, the way out of the diagonal argument of @sec:prec-diagonal. Chapter 9 proves Gödel's theorem, with the primitive recursive predicates of @sec:prec-predicates to say "$x$ codes a proof of $y$". The analysis of union-find in D12 uses the inverse of an Ackermann function, and @sec:prec-ackermann compares that function with $A$.

## Other books

[@cutland1980, Chapter 2] proves that the primitive recursive functions are computable by unlimited register machines, as @thm:prec-computable does. Mathlib defines `Nat.Primrec` for functions `ℕ → ℕ`, with several arguments coded by a pairing, and `Primrec` for functions between types with a coding [@mathlib2026]. `Nat.Primrec'.prim_iff` shows that a version with vectors of arguments, close to @def:prec-primitive-recursive, gives the same functions. `PrimrecPred` is the primitive recursive predicate of @def:prec-bounded-minimization. The file `Mathlib/Computability/Ackermann.lean` defines `ack` by the equations @eq:prec-ackermann, proves `exists_lt_ack_of_nat_primrec`, the form of @thm:prec-ackermann-dominates for one argument, and concludes `not_primrec₂_ack` and `computable₂_ack`: $A$ is computable and not primitive recursive.
