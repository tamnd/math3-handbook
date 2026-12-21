---
title: Notes
---

## History

Frobenius defined induced characters in 1898 by the formula of @def:indr-induced-character, and he proved the reciprocity law @thm:indr-frobenius-reciprocity in the same paper [@frobenius1898]. Burnside's book of 1911 used permutation characters to study doubly transitive groups [@burnside1911]. Artin proved @thm:indr-artin in 1931, and used it to write a power of each of his L-series as a product of integer powers of L-series of linear characters [@artin1931b]. Brauer proved @thm:indr-brauer in 1947, and deduced that these L-series are meromorphic in the whole plane [@brauer1947].

## Where it goes

Chapter 6 computes $\operatorname{Res}\operatorname{Ind}\psi$ with double cosets, which is Mackey theory, and gives a test for $\operatorname{Ind}\psi$ to be irreducible. Chapter 7 uses induced characters to prove the theorem of Frobenius on groups with a subgroup that meets each of its other conjugates only in the identity. Chapter 8 builds the characters of the symmetric groups from permutation characters, induced from products of smaller symmetric groups.

In Mathlib [@mathlib2026], the induced representation is `Representation.ind`, with the functor `Rep.indFunctor` and the restriction `Rep.resFunctor`. The module form of @thm:indr-frobenius-reciprocity is `Rep.indResHomEquiv` and `Rep.indResAdjunction`. The function model of Section 5.7 is coinduction, and `Rep.indCoindIso` and `Rep.coindResAdjunction` give the second adjunction. Multiple transitivity is `MulAction.IsMultiplyPretransitive`, and the character of a tensor product is `Representation.char_tensor`. @thm:indr-induced-character, @thm:indr-doubly-transitive, @thm:indr-artin and @thm:indr-brauer are not yet in Mathlib.

## Other books

[@serre1977, Chapters 7, 9 and 10] proves the formula for induced characters, the reciprocity law, and both induction theorems in full. [@fultonharris1991, Lecture 3] induces representations with many small examples. [@jamesliebeck2001, Chapters 20, 21 and 29] computes induced characters slowly and builds tables with them. [@isaacs1976, Chapters 5 and 8] treats induction, permutation characters and Brauer's theorem with more general coefficients.
