---
title: Notes
---

## History

Hilbert proved the theorem of zeros in 1893 as a tool for the theory of invariants [@hilbert1893]. Rabinowitsch derived its strong form from the weak form in a paper of one page, with one extra variable [@rabinowitsch1930]. The same variable makes $D(f)$ an affine variety in @prop:avar-principal. Lasker decomposed ideals of polynomials into primary ideals in 1905 [@lasker1905], and Noether deduced such decompositions from the chain condition in 1921 [@noether1921].

In 1944 Zariski put a topology on the set of valuations of a field of algebraic functions and proved that this space is quasi-compact [@zariski1944]. The topology on varieties by zero sets carries his name.

Motzkin and Taussky proved in 1955 that the variety of commuting pairs of matrices is irreducible [@motzkintaussky1955]. This is @exr:avar-commuting. Ax proved the theorem of @exr:avar-ax by a reduction to finite fields [@ax1969].

## Where it goes

Chapter 2 adds the points at infinity and proves the same dictionary for projective varieties. Chapter 3 defines functions on open sets that are not principal, and maps that are given by fractions. Chapters 4 and 5 treat the dimension and the tangent spaces. The last section of Chapter 12 returns to the closed points of the spectrum, and says what nilpotent functions add.

In Mathlib [@mathlib2026], `MvPolynomial.zeroLocus` and `MvPolynomial.vanishingIdeal` are the maps $V$ and $I$ for polynomials. The strong Nullstellensatz is `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical`, and part 3 of @thm:avar-dictionary for $X = \mathbb{A}^n$ is `MvPolynomial.isMaximal_iff_eq_vanishingIdeal_singleton`. The closed points of a topological space are `closedPoints`.

## Other books

[@shafarevich2013, Chapter I] treats closed sets and polynomial maps in Section 2 and irreducible sets in Section 3. [@reid1988, Chapter II] is a short first course with the same dictionary. [@harris1992, Lectures 1 and 2] gives a large supply of examples, mostly projective. [@mumford1999] starts from varieties with irreducible closed sets and goes on to schemes.
