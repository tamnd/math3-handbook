---
title: Notes
---

## History

The dates below come from the copyright lines at the head of each file, and the names are the authors that these lines give. Sieves, Grothendieck topologies, bases and the sheaf condition for types came in 2020, from Bhavik Mehta and Edward Ayers. The file `Sites/Sheaf.lean` is by Kevin Buzzard and Bhavik Mehta. This was the Lean 3 library that the paper of 2020 describes [@mathlib2020]. In 2021 Adam Topaz wrote the plus construction and its left exactness. In the same year Andrew Yang wrote cover-preserving functors, flat functors and the first file on dense subsites. Dagur Asgeirsson wrote the present file on sheafification in 2023, and Adam Topaz wrote the condensed objects in the same year. Joël Riou wrote continuous functors of sites in 2024 and points of sites in 2025, and in 2026 the points of spaces. The subobject classifier came in 2024, by Charlie Conneen, Pablo Donato and Klaus Gy, and Pablo Donato wrote the presheaf of subobjects in 2025. Edward van de Meent wrote the classifiers of presheaves and sheaves in 2026. Benoît Guillemet and Christian Merten wrote effective equivalence relations in the same year. The library moved to Lean 4 in between, and this book pins one version of it [@mathlib2026].

## Where it goes

For the library, the folders `CategoryTheory/Sites` and `CategoryTheory/Topos` are the place to start, with @fig:tmlb-import-graph as a map. The gaps of Section 12.7 are tasks for contributors, and the structure of geometric morphisms is the natural first step.

## Other books

Ten files of Mathlib on sites cite the *Elephant* [@johnstone2002], among them the file of the comparison lemma. Mac Lane and Moerdijk [@maclanemoerdijk1992] treat sheaves on small sites, as Chapter 3 does. SGA 4 [@artingrothendieckverdier1972] is the source of the words "continuous" and "cocontinuous" in the sense of Section 12.6.
