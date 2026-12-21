---
title: Notes
---

## History

Young put the numbers $1, \dots, n$ into diagrams in his papers on substitutional analysis from 1900 on [@young1901], and found the natural representation with integer matrices. Frobenius had computed the characters in the same year [@frobenius1900]. Specht built the modules $S^\lambda$ from polytabloids in 1935 [@specht1935], and Garnir found the relations that carry his name in 1950 [@garnir1950]. James proved the submodule theorem and wrote the theory over any field in his lecture notes [@james1978]. Frame, Robinson and Thrall found the hook length formula in 1954 [@frame1954], and Greene, Nijenhuis and Wilf gave the proof by the hook walk in 1979 [@greenenijenhuiswilf1979]. Murnaghan [@murnaghan1937] and Nakayama [@nakayama1940] found the rule of @sec:ytab-mn. Vershik and Kerov [@vershik1977], and Logan and Shepp [@logan1977], found the limit shape of the Link section. Okounkov and Vershik rebuilt the theory from the Jucys-Murphy elements of @exr:ytab-jucys-murphy [@okounkovvershik1996].

## Where it goes

Chapter 10 uses the rational matrices of @cor:ytab-rational to show that each $\chi^\lambda$ has the Frobenius-Schur indicator $1$, and so counts the permutations with square $1$ as $\sum_\lambda f^\lambda$. Chapter 11 studies representations over a field whose characteristic $p$ divides $|G|$, among them those of $S_3$ and $S_4$, where the proofs of @sec:ytab-submodule fail as in @exr:ytab-submodule-field. The Kostka numbers and the characters $\chi^\lambda$ return in D6 as the coefficients of Schur functions, and the representations of $\mathrm{GL}_n$ in A15 are indexed by the same diagrams.

In Mathlib [@mathlib2026], diagrams are `YoungDiagram`, with the conjugate `YoungDiagram.transpose` and the lemma `YoungDiagram.transpose_transpose` of @exr:ytab-lean-transpose. The fillings of @def:ytab-kostka are `SemistandardYoungTableau`. Standard tableaux, Specht modules, the hook length formula and the Murnaghan-Nakayama rule are not yet in Mathlib.

## Other books

[@sagan2001, Chapter 2] builds the Specht modules from polytabloids. It proves the submodule theorem, the standard basis, the branching rule and Young's rule. [@sagan2001, Chapter 3] proves the hook length formula and the Robinson-Schensted correspondence. [@james1978] treats the same objects over any field. [@fultonharris1991, Lecture 4] works with Young symmetrizers in the group algebra and derives the hook length formula from the formula of Frobenius.
