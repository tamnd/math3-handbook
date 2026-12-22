---
title: Notes
---

## History

Zariski gave the set of all valuations of a field of algebraic functions a topology, and he proved that this space is quasi-compact [@zariski1944]. Weil put varieties together from affine pieces [@weil1946]. Such a variety need not lie in a projective space. Nagata proved that each of them is an open part of a complete one [@nagata1962b].

Grothendieck spoke of morphisms and not only of varieties. He defined separated morphisms by the diagonal in the first part of the *Éléments* [@grothendieck1960, Chapter I, Definition 5.4.1]. The definition of proper morphisms and the two criteria are in the second part [@grothendieck1961a, Definition 5.4.1 and Sections 7.2 and 7.3]. There Corollary 7.3.10 is a criterion for integral schemes. It asks that a valuation ring of the function field of $X$ dominates a local ring of $X$ if it dominates one of the base. Remark 7.3.12 says that classical algebraic geometry takes this as the definition of a proper morphism.

## Where it goes

Chapter 7 constructs projective schemes over a base, and all of them are proper. Chapter 9 uses the constants of @prop:vlc-constants and separated schemes with their affine covers. In Chapter 12 normal curves and their function fields become two views of one object, by @thm:vlc-extend and @exr:vlc-curves-isomorphic. Valuation rings and the theorem on domination are in Chapter 10 of A7. The topological side is Section 5.6 of G1. The varieties of this chapter are in Sections 3.5, 12.4 and 12.5 of G7.

In Mathlib [@mathlib2026] the properties are `AlgebraicGeometry.IsSeparated`, `UniversallyClosed` and `IsProper`. A valuative diagram is a `ValuativeCommSq`, and `ValuativeCriterion` says that each diagram has exactly one lift. The two theorems are `IsSeparated.eq_valuativeCriterion` and `IsProper.eq_valuativeCriterion`. @prop:vlc-agree is `ext_of_isDominant_of_isSeparated`. @lem:vlc-spread is a case of `spread_out_of_isGermInjective'`, and @exr:vlc-quasi-finite is a case of `IsFinite.iff_isProper_and_locallyQuasiFinite`. We did not find @thm:vlc-extend in the library.

## Other books

Hartshorne proves both criteria for Noetherian schemes in Chapter II, Section 4 [@hartshorne1977]. Vakil starts from the diagonal in Chapter 11, and the criteria come later, in Chapter 13 [@vakil2025]. Görtz and Wedhorn treat separated morphisms in Chapter 9, proper ones in Chapter 12 and the criteria in Chapter 15 [@gortzwedhorn2010]. The Stacks project proves the criteria for quasi-separated and quasi-compact morphisms [@stacksproject2026].
