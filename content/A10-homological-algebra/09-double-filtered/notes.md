---
title: Notes
---

## History

Leray found spectral sequences in 1946 for sheaves [@leray1946]. Cartan and Eilenberg gave the theory of filtered complexes and double complexes its algebraic form. Their book has the two filtrations and the change of rings [@cartaneilenberg1956, Chapters XV and XVI]. Godement used double complexes for the cohomology of sheaves [@godement1958].

## Where it goes

Chapter 10 applies the two sequences to a resolution of a whole complex, and gets the spectral sequence of a composite of two functors. In G5 a fibration gives a filtration of the cochains of a space, and in G8 a cover gives the double complex of Čech and de Rham. Over the quotient of a regular local ring by one element every minimal resolution of a finite module becomes periodic, as in @ex:dbcx-dual-numbers. The failure in @sec:dbcx-fails is one reason why Chapter 13 works with special resolutions of unbounded complexes.

Mathlib [@mathlib2026] has the total complex of a double complex as `HomologicalComplex₂.total` and spectral objects in abelian categories. We found no convergence theorem for a filtered complex there.

## Other books {#sec:dbcx-other-books}

Weibel [@weibel1994, Sections 5.4 to 5.6] has the same theorems for homology, and complete filtrations as well. There $p$ also counts the filtration in the second sequence.
