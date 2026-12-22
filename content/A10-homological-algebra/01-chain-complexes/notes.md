---
title: Notes
---

## History

Until the 1920s topologists described a space by numbers: ranks and torsion coefficients of incidence matrices. In 1925 Emmy Noether pointed out that these numbers describe a group [@noether1925]. Mayer introduced chain complexes, with their cycles and homology groups, as purely algebraic objects in 1929 [@mayer1929]. Kelley and Pitcher gave the exact sequence its name in 1947 and studied sequences of chain complexes [@kelley1947]. Eilenberg and Steenrod allowed all integers as degrees and read a cochain complex as a chain complex by @eq:chcx-index. Their book also states the five lemma [@eilenbergsteenrod1952]. The snake lemma appears in the book of Cartan and Eilenberg [@cartaneilenberg1956].

Buchsbaum [@buchsbaum1955] and Grothendieck [@grothendieck1957] then found axioms for the categories in which all this works. Their work raised the question of how to prove a diagram lemma without elements. The embedding theorem is one answer, and @sec:chcx-covers is another. Weibel's article [@weibel1999] tells the history in detail, and we follow it here.

## Where it goes

Chapter 2 joins the cohomology of three complexes into one long exact sequence with @thm:chcx-snake. Chapter 3 replaces an object by a complex of projective or injective objects, and Chapter 4 applies functors to it. @cor:chcx-rows-qis is the tool that compares two such replacements, and it makes Tor and Ext symmetric in Chapter 5. Chapter 9 refines @thm:chcx-acyclic-rows to spectral sequences. Chapters 11 and 12 build the derived category from $\mathsf{K}(\mathcal{A})$.

Mathlib [@mathlib2026] defines `CochainComplex`, `Homotopy`, `HomotopyCategory` and `QuasiIso` as here, for complexes in any suitable category. @prop:chcx-covers is `CategoryTheory.epi_iff_surjective_up_to_refinements`, and @prop:chcx-exact-covers is `CategoryTheory.ShortComplex.exact_iff_exact_up_to_refinements`. The file credits the method to unpublished notes of George Bergman. The differential of `CochainComplex.HomComplex` has the sign of @eq:chcx-hom-complex.

## Other books

Chapter 1 of [@weibel1994] covers the same subjects with chain complexes. [@gelfandmanin2003, Chapter III] goes from complexes straight to the derived category. [@kashiwaraschapira2006, Chapter 11] treats complexes in additive categories, with shifts and double complexes. [@maclane1963, Chapter XII] chases subobjects and quotient objects in place of elements.
