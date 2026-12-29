---
title: Notes
---

## History

Jean Leray introduced sheaves in 1946, in notes on the homology of a continuous map [@leray1946]. In his seminar of 1950 and 1951, Henri Cartan defined a sheaf on a space by its stalks [@cartan1951]. Alexander Grothendieck began to use topologies on categories around 1961, for the étale cohomology of schemes. In 1964 Jean Giraud published a memoir on the method of descent [@giraud1964]. The seminar SGA 4 of 1963 and 1964 set out the theory of sites, sheaves on sites and Grothendieck toposes, with sieves, which are *cribles* in French. It appeared as a book in 1972 [@artingrothendieckverdier1972].

## Where it goes

Chapter 3 makes each presheaf into a sheaf and shows that each category $\mathsf{Sh}(\mathcal{C}, J)$ is a Grothendieck topos. Chapter 7 treats frames as spaces, and Section 7.7 comes back to the regular open sets of the line. Chapter 8 describes a topology by an operator on the object of truth values. Section 8.8 shows that the dense topology is the topology of "not not". Chapter 10 uses the site $\mathsf{FinInj}^{\mathrm{op}}$ and the cover of the zero ring by the empty family. The volumes G13 and G19 use the Zariski site and the étale site of schemes, and X6 uses a site of compact spaces.

## Other books

[@maclanemoerdijk1992] treats Grothendieck topologies and sheaves on a site in a chapter of its own, and it is the best next text. [@johnstone2002] gives the general theory, with coverages, which play the part of our bases. SGA 4 [@artingrothendieckverdier1972] is the original source. It works with universes, so that it can use sites that are not small. Mathlib has sites, sheaves on sites and the canonical topology in its folder `CategoryTheory/Sites` [@mathlib2026].
