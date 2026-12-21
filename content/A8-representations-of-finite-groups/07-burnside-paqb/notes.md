---
title: Notes
---

## History

Burnside proved @thm:bpq-burnside in 1904 by showing, with characters, that a class of prime power size rules out a simple group [@burnside1904]. The second edition of his book, of 1911, included the theory of characters and this proof [@burnside1911]. Frobenius proved @thm:bpq-frobenius-kernel in 1901 for transitive groups in which no element other than the identity fixes two symbols [@frobenius1901]. The proofs of Burnside's theorem without characters came more than sixty years later, from Goldschmidt [@goldschmidt1970], Bender [@bender1972] and Matsuyama [@matsuyama1973]. Feit and Thompson proved in 1963 that each group of odd order is solvable [@feitthompson1963].

## Where it goes

Chapter 8 builds the characters of the symmetric groups, whose values are all integers. The integrality of characters returns in the theory of blocks, where character values are reduced modulo a prime. A15 proves Frobenius's theorem again by characters, and studies Frobenius groups further with the tools of group theory.

In Mathlib [@mathlib2026], an algebraic integer is an element with `IsIntegral ℤ`, and `IsIntegral.add` and `IsIntegral.mul` give @thm:bpq-ring. `Representation.isIntegral_character` is @prop:bpq-character-values. A solvable group is `IsSolvable`, and the center of a nontrivial $p$-group is handled by `IsPGroup.center_nontrivial`. @thm:bpq-degree-divides, @thm:bpq-class-lemma, @thm:bpq-burnside and @thm:bpq-frobenius-kernel are not yet in Mathlib.

## Other books

[@serre1977, Section 6.5] proves that degrees divide the order and the index of the center, by the tensor powers of @exr:bpq-tate. [@isaacs1976, Chapters 3 and 7] proves Burnside's theorem and Frobenius's theorem, with more on integrality. [@jamesliebeck2001, Chapters 22 and 31] proves the divisibility of degrees and Burnside's theorem with many worked tables.
