---
title: Notes
---

## History

The theorem is due to Jean Giraud, a student of Alexander Grothendieck, and dates from the seminar SGA 4 of 1963 and 1964. His memoir on descent of 1964 already works with sums that are disjoint and universal. It notes that a category with a zero object has such sums only if each object is zero [@giraud1964, Remarque 9.26]. The theorem appears in SGA 4, Exposé IV, as Théorème 1.2, credited to Giraud [@artingrothendieckverdier1972]. There the conditions are finite limits, disjoint and universal sums, universal effective equivalence relations, and a generating family. The same exposé defines a topos as a category that is equivalent to the sheaves on a site [@artingrothendieckverdier1972, Exposé IV, Définition 1.1]. It also builds the site with finite limits of @cor:gira-good-site as a countable union.

## Where it goes

Chapter 5 drops the generating set and the infinite sums and keeps finite limits and a subobject classifier. These are the elementary toposes of Lawvere and Tierney, and each Grothendieck topos is one. Chapter 7 uses the site with finite limits of @cor:gira-good-site to describe geometric morphisms by flat functors. It also proves that the maps of frames are the geometric morphisms of localic toposes. The descent of @ex:gira-double-cover returns in the volume G13 for modules over rings. The volume F23 meets toposes of higher groupoids, for which a form of the theorem holds.

## Other books

[@maclanemoerdijk1992] proves Giraud's theorem in its appendix, "Sites for Topoi". It is the best next text. [@johnstone2002] also treats the theorem. [@borceux1994] treats it in Chapter 3, Section 3.6. Mathlib has disjoint coproducts, finitary extensive categories, effective epimorphisms and separating sets, but not Giraud's theorem [@mathlib2026].
