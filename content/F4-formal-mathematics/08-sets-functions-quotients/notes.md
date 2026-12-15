---
title: Notes
---

## History

Church's simple theory of types of 1940 treated a set as a function from a type to the type of truth values, as Section 8.1 does. It had an axiom of extensionality for functions [@church1940]. Bishop wrote in 1967 that a set is given by a rule for its members together with a relation of equality between them [@bishop1967]. Type theory took up this idea: a type with an equivalence relation, later called a setoid, plays the part of a quotient in theories without quotient types. The type theory of Martin-Löf [@martinlof1984] has no quotient types, and in its intensional form function extensionality is not provable. Lean gives the kernel the quotient types of Section 8.6, and function extensionality becomes a theorem. *Theorem Proving in Lean 4* explains the construction in its chapter on axioms and computation [@avigad2024tpil]. Mathlib built finite sets on multisets, and multisets as a quotient of lists, from its first years [@mathlib2020]. The diagonal argument of @exr:sfq-cantor is from Cantor's paper of 1891 [@cantor1891].

## Where it goes

A2, Chapter 2 builds quotient spaces, and A3, Chapter 3 builds quotient groups. Mathlib builds both on the quotient types of Section 8.6, and writes them `V ⧸ W` and `G ⧸ N`. F3 returns to sets as the basic notion, with the axioms of Zermelo and Fraenkel, and compares them with the types of this book. Chapter 9 formalizes a chapter of linear algebra, with sets of vectors, linear maps as bundled structures, and equivalences.

## Other books

*Mathematics in Lean* [@avigad2020mil] treats sets and functions in its chapter on sets and functions, with many exercises on images and preimages, and returns to finite sets and quotients later. *Theorem Proving in Lean 4* [@avigad2024tpil] gives the primitives `Quot`, `Quot.lift` and `Quot.sound`, and the proof of `funext` from them.
