---
title: Notes
---

## History

Halmos wrote his book on finite-dimensional vector spaces in the language of vector spaces and linear transformations, with matrices as a tool that comes after the maps [@halmos1958]. A1, Chapter 6 follows this order, and so does the file of this chapter: the map comes first, and its matrix is a theorem about it. Axler goes further. He keeps determinants out of the main line, and he calls the rank-nullity theorem the fundamental theorem of linear maps [@axler2024]. The paper on Mathlib describes the design of its linear algebra, with modules over rings and linear maps as bundled structures [@mathlib2020]. Its dimension is a cardinal number, so that spaces of infinite dimension fit in the same theory. The junk value `0` of `Module.finrank` comes from this choice. The proofs of Section 9.6 follow the two proofs that textbooks give, with a complement and with a quotient.

## Where it goes

Chapter 10 takes the plan of Section 9.1 to large projects. There the graph of @fig:fla-opening becomes a blueprint, a document that links each statement of a book to its Lean declaration and shows which parts are done. Chapter 11 shows how math3-lean ties its theorems to the labels of this book and checks them. A2 continues the linear algebra of A1 with quotient spaces, duality and invariant subspaces, and Mathlib has all of them in the forms that Sections 9.5 and 9.6 used.

## Other books

*Mathematics in Lean* [@avigad2020mil] has a chapter on linear algebra, with vector spaces, linear maps, subspaces, bases and dimension in Mathlib, in the library forms that this chapter compares with its own. *Theorem Proving in Lean 4* [@avigad2024tpil] explains the structures and the instances that Section 9.2 uses for `LinMap`.
