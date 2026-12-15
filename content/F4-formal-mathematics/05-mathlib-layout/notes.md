---
title: Notes
---

## History

The paper of 2020 by the community describes Mathlib three years after it began [@mathlib2020]. It gives the decision to keep one library, and explains the type classes of Chapter 4, the simp normal form and the command `#lint` of Section 5.6. The port to Lean 4, declared complete on 16 July 2023 [@mathlibport2023], went upwards through the import graph, since a file could be translated only after its imports. With the port came the case conventions of Section 5.5, which replaced the `snake_case` names of mathlib3, such as `nat.prime`, with names such as `Nat.Prime`.

The paper of 2025 by Baanen and others describes how the library is kept whole while it grows: review by area, a merge bot, deprecation with a delay, linters, and faster builds [@baanen2025]. The module system of Section 5.3 is newer still. Its aim is that a change to a part of a file that other files do not see, such as a proof, makes fewer files compile again.

## Where it goes

Chapter 6 uses the conventions of this chapter to find lemmas: by a guess of the name, by `exact?`, by the form of a statement, and by words. Chapter 7 explains `simp`, whose normal form Section 5.6 met. Chapter 9 formalizes a chapter of A1 with the files of `LinearAlgebra` that Section 5.2 located. Chapter 11 shows how math3-lean follows the conventions and the style of Mathlib. In other volumes, F24 treats a large library of proofs as a project to manage. It takes up the problems of review and of builds that this chapter counts.

## Other books

*Mathematics in Lean* [@avigad2020mil] uses Mathlib from its first chapter, and its examples teach the naming conventions by use. *Theorem Proving in Lean 4* [@avigad2024tpil] explains namespaces, sections, `variable` and `open` in its chapter on the interaction with Lean, with more options than Section 5.4 gives. The web pages of the Lean community give the full naming conventions and the style guide. They change with the library, so read them at the version of your pin.
