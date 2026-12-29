---
title: Notes
---

## History

Burris and Sankappanavar trace the idea of a lattice back to Boole's analysis of thought and to Dedekind's study of divisibility, with C. S. Peirce and E. Schröder as pioneers at the end of the nineteenth century. In their account the subject gained momentum in the 1930s, and Birkhoff's book Lattice Theory promoted it in the 1940s [@burrissankappanavar1981, p. 3]. They also say that Birkhoff introduced complete lattices in the 1930s to study the combinations of subalgebras, and that Tarski applied closure operators to the consequences of sets of sentences in the same decade [@burrissankappanavar1981, Sections I.4 and I.5]. They credit algebraic lattices to Komatu and Nachbin in the 1940s and to Büchi in the early 1950s, with a different first definition.

Tarski published the fixed point theorem in its general form in 1955 [@tarski1955, Theorem 1]. In a footnote he says that he found it in 1939, and that Knaster and he had proved the case of power sets in 1927. Knaster published that case in 1928, with an application to a generalization of the theorem of Cantor and Bernstein [@tarski1955, p. 286]. In the same issue of the same journal, Anne C. Davis proved the converse: a lattice in which each order-preserving map has a fixed point is complete [@davis1955, Theorem 2]. @exr:ltc-davis follows her plan.

H. M. MacNeille published a paper with the title "Partially ordered sets" in 1937 [@macneille1937]. The completion of @sec:ltc-polarities carries his name and Dedekind's, since for the rational numbers it gives the cuts with which Dedekind built the real numbers. Dana Scott published "Continuous lattices" in 1972 [@scott1972].

## Where it goes

Chapter 2 asks which laws hold in a lattice, and it proves the criteria of Dedekind and Birkhoff for the modular and the distributive laws. The lattices of congruences and of subalgebras of later chapters are algebraic, by @thm:ltc-algebraic-lattice. Chapter 7 uses the polarity between identities and algebras to define varieties and equational theories. Chapter 11 uses the polarity between operations and relations on a finite set to study clones.

Outside this volume, the volume on posets, lattices and matroids (D13) treats finite posets and finite lattices with the tools of combinatorics. The volume on category theory (F6) defines Galois connections between partially ordered sets as a case of adjoint functors.

## Other books

Burris and Sankappanavar give a short course on lattices in their first chapter, with closure operators and algebraic lattices [@burrissankappanavar1981, Chapter I]. The books of B. A. Davey and H. A. Priestley on lattices and order and of G. Grätzer on lattice theory give longer introductions.

Mathlib has complete lattices, least fixed points, closure operators, compact elements and the Dedekind-MacNeille completion [@mathlib2026], and @sec:ltc-next lists the names. @exr:ltc-lean-lfp uses `OrderHom.lfp`.
