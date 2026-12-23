---
title: Notes
---

## History

Schur gave the theory of characters of finite groups a new foundation in 1905 [@schur1905]. His lemma is the start of Section 7.2. With the integral of Hurwitz [@hurwitz1897] the same proofs hold for compact Lie groups. Weyl used it for the semisimple groups [@weyl1925]. In 1927 Peter and Weyl proved the completeness of the matrix coefficients for a closed continuous group, by means of integral operators [@peterweyl1927]. Tannaka's paper of 1939 is about a duality theorem for noncommutative topological groups [@tannaka1939]. @exr:pewe-tannaka is a theorem of this kind.

Diaconis and Shahshahani used characters to find the speed of a walk on permutations: how many random transpositions mix a deck of cards [@diaconisshahshahani1981]? The book [@diaconis1988] has a chapter on random walks on groups. Rosenthal carried the method to $SO(n)$, with turns by a fixed angle in random planes [@rosenthal1994]. In some cases he finds a cutoff: the distance from Haar measure stays near its maximum for a long time, and then it falls in a short time.

## Recent work

Our bound needs a law that is invariant under conjugation. Suppose instead that each step is one of finitely many rotations, chosen with equal probability from $a_1, \dots, a_k$ and their inverses. Then there is never a density (@pit:pewe-finite-steps). But on $L^2(SU(2))$ we can look at the operator $h \mapsto \frac1{2k}\sum_i (R_{a_i}h + R_{a_i^{-1}}h)$. It has a spectral gap if on the functions of mean $0$ its norm is less than $1$. Then the means of each $h \in L^2$ converge exponentially fast. Bourgain and Gamburd proved the gap for elements that generate a free subgroup and have algebraic entries [@bourgaingamburd2008]. Their theorem has a weaker hypothesis, a noncommutative diophantine property.

## Other books

[@broeckertomdieck1985, Chapter III] is about representative functions, and [@knapp2023, Chapter IV] and [@duistermaatkolk2000, Chapter 4] treat compact Lie groups. [@folland2016, Chapter 5] has the theory for all compact groups. For finite groups see A8. The general theory of unitary representations is the subject of N26.

Mathlib has compact operators as `IsCompactOperator`, and the orthogonality of the characters of a finite group as `FDRep.char_orthonormal` [@mathlib2026].

Chapter 8 studies the maximal tori of a compact connected group, and Chapter 9 finds the characters of all its irreducible representations.
