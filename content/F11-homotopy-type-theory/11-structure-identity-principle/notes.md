---
title: Notes
---

## History

The notes to Chapter 9 of [@hottbook2013] give the history that we follow here. Hofmann and Streicher first considered categories in which isomorphic objects are equal, in their work on the groupoid model [@hofmann1998]. Voevodsky, Shulman and perhaps others found the condition again some years later, and Ahrens and Kapulkin formalized it. Ahrens, Kapulkin and Shulman then published univalent categories and the Rezk completion [@ahrens2015]. The same notes say that Coquand and Danielsson proved a general theorem that isomorphism implies equality for a large class of algebraic structures, with the univalence axiom [@coquanddanielsson2013], and that the form of the structure identity principle in the book is due to Aczel.

The name of the completion comes from homotopy theory. Rezk introduced complete Segal spaces as a model of the homotopy theory of homotopy theories [@rezk2001]. By the notes of the book, univalent categories correspond to complete Segal spaces when the type theory is read in simplicial sets.

## Where it goes

Ahrens, North, Shulman and Tsementzis proved the univalence principle for structures given by signatures, which covers categories and higher categories [@ahrensnorthshulmantsementzis2025]. Buchholtz, van Doorn and Rijke define a group as the loops of a pointed connected type, and so obtain higher groups [@buchholtzvandoornrijke2018]. The libraries UniMath and agda-unimath formalize univalent categories [@unimath2026; @agdaunimath2026].

Chapter 12 compares this volume with Lean and Mathlib, where a proof of an equality carries no data and none of this chapter is a theorem.

## Other books

[@hottbook2013, Chapter 9] is the main source of this chapter: Sections 9.1 and 9.2 for precategories and functors, Section 9.4 for equivalences, Section 9.5 for the Yoneda lemma, Section 9.8 for the structure identity principle and Section 9.9 for the Rezk completion. The book also has a second construction of the completion by a higher inductive type. [@ahrens2015] gives the same theory with more detail. The draft of [@rijke2025] that we opened, of 2020, has a section on the structure identity principle in its chapter on the fundamental theorem of identity types, and a chapter on groups in univalent mathematics with a section on isomorphic groups. The book F6 Category Theory treats categories in set theory.
