---
title: Notes
---

## History

Hurwitz built invariants of a continuous group in 1897 by integration over the group, with the rotation groups as the main example [@hurwitz1897]. Weyl used such integrals for the representations of the semisimple groups [@weyl1925]. Haar constructed an invariant measure on each locally compact group with a countable base [@haar1933]. Weil proved existence and uniqueness for all locally compact groups [@weil1940].

Crofton studied straight lines drawn at random in a plane [@crofton1868]. Stewart wrote random orthogonal matrices as products of Householder reflections [@stewart1980]. Diaconis and Shahshahani gave an algorithm that uses a chain of subgroups of a compact group [@diaconisshahshahani1987]. For large $n$ Weingarten compared the means of products of entries with those of independent normal numbers [@weingarten1978]. Collins and Śniady have exact formulas for polynomials in the entries of a random unitary matrix, for every $n$ [@collinssniady2006].

## Other books

[@knapp2023, Chapter VIII] and [@lee2013, Chapter 16] treat integration on Lie groups and on manifolds. For compact groups see [@broeckertomdieck1985, Chapter I] and [@duistermaatkolk2000, Chapter 3].

Some authors call the inverse of our $\Delta_G$ the modular function. Mathlib does so in `MeasureTheory.Measure.modularCharacter` [@mathlib2026]. It also has `MeasureTheory.Measure.haarMeasure` and `haarMeasure_unique`, and measures on quotients in `Haar/Quotient.lean`.

Chapter 6 uses the averages for $SU(2)$, and Chapter 7 for all compact groups.
