---
title: Notes
---

## History

Remak proved in 1911 that the decomposition of a finite group into a direct product of indecomposable groups is unique up to isomorphism [@remak1911]. Krull extended the result in 1925 to abelian groups with operators that satisfy both chain conditions, which are modules of finite length in the language of this chapter [@krull1925]. Schmidt gave in 1928 a proof for groups with operators that need not be abelian [@schmidt1928]. Noether had used the ascending chain condition for ideals in 1921 [@noether1921], and the chain conditions became the frame of the theory.

Fitting proved the lemma of @thm:flen-fitting in 1933, in his study of the rings of endomorphisms of groups [@fitting1933]. Azumaya saw in 1950 that the proof of uniqueness needs only that the endomorphism rings of the summands are local, and he proved the theorem in that form for direct sums of any size [@azumaya1950].

## Where it goes

Chapter 10 studies simple and semisimple modules, the modules whose composition series split. Chapter 11 uses the length of a ring as a module over itself to prove the Artin-Wedderburn theorem, and Chapter 12 shows that a left Artinian ring is left Noetherian. In A7, the length of modules over a Noetherian local ring measures multiplicities, and Artinian rings are the rings of dimension zero. A8 decomposes the representations of a finite group. When the characteristic of the field divides the order of the group, the summands are indecomposable but not always simple, and @thm:flen-krull-schmidt still makes them unique.

In Mathlib [@mathlib2026], `IsArtinian` is @def:flen-artinian-module and `IsNoetherian` is the Noetherian condition. `Module.length` is @def:flen-length, with values in $\mathbb{N} \cup \{\infty\}$, and `isFiniteLength_iff_isNoetherian_isArtinian` is @thm:flen-finite-length, for the predicate `IsFiniteLength`. `Module.length_eq_add_of_exact` is @thm:flen-length-additive. `CompositionSeries.jordan_holder` is @thm:flen-jordan-holder, for each lattice with the structure `JordanHolderLattice`. `LinearMap.eventually_isCompl_ker_pow_range_pow` is @thm:flen-fitting, and `IsLocalRing` is @def:flen-local-ring in the form of part 1 of @exr:flen-local-one-minus. We found no Krull-Schmidt theorem in this Mathlib, so @thm:flen-krull-schmidt is new there.

## Other books

[@lam2001, Section 19] treats local rings, Fitting's lemma and the Krull-Schmidt-Azumaya theorem. [@andersonfuller1992, Chapter 3] treats chain conditions, length and the decomposition of modules.
