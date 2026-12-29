---
title: Notes
---

## History

For a presheaf on a space, the associated sheaf came first, through germs and the étale space. Roger Godement's book of 1958 made this construction and the cohomology of sheaves a standard tool [@godement1958]. F6 follows this route. The seminar SGA 4 of 1963 and 1964 needed sheaves on sites, which have no points in general. There Alexander Grothendieck and Jean-Louis Verdier built the associated sheaf from matching families on covering sieves, in two steps. The same seminar proved the comparison lemma and defined a Grothendieck topos as a category that is equivalent to the sheaves on a site [@artingrothendieckverdier1972].

## Where it goes

Chapter 4 proves Giraud's theorem, which describes a Grothendieck topos by properties of the category, with no site given. This chapter gives several of these properties: colimits (@prop:shfs-limits-colimits), the subobject classifier (@thm:shfs-classifier) and the epis (@thm:shfs-epi). Chapter 8 gives a second construction of the associated sheaf, from an operator on $\Omega$. Chapter 10 uses the continuous $G$-sets of the permutations of the positive integers for the Schanuel topos. Section 12.3 comes back to the size conditions of the plus construction, as Mathlib states them. The volume G19 treats the sheaves on the étale site of a scheme.

## Other books

[@maclanemoerdijk1992] builds the associated sheaf with the plus construction and proves that the sheaves on a site form a Grothendieck topos. It is the best next text. [@johnstone2002] treats the same material in greater generality. [@kashiwaraschapira2006] treats sheaves on sites with values in categories other than sets. The Stacks project has the plus construction and sheafification in its chapter on sites and sheaves (Tag 00W1), with full proofs [@stacksproject2026]. Mathlib has the plus construction, sheafification and the comparison lemma in its folder `CategoryTheory/Sites` [@mathlib2026].
