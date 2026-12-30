---
title: Notes
---

## History

N. Jacobson published three papers in 1945 that this chapter uses. In "The radical and semi-simplicity for arbitrary rings" he defined the radical of a ring without chain conditions and studied semiprimitive rings, which he called semi-simple [@jacobson1945]. The density theorem appears in his paper "Structure theory of simple rings without finiteness assumptions" [@jacobson1945b]. In "Structure theory for algebraic algebras of bounded degree" he proved that a ring in which every $x$ satisfies $x^{n(x)} = x$ is commutative [@jacobson1945c]. Some authors call the density theorem the Chevalley-Jacobson density theorem; L. Rowen used this name for his short proof of the theorem in 1978 [@rowen1978].

S. A. Amitsur proved in 1956 that the radical of an algebra over a large field is nil [@amitsur1956]. G. M. Bergman published his example of a ring that is primitive on one side only in 1964 [@bergman1964]. A list of corrections to his paper appeared in the same volume.

The ring of @exr:prmt-cube satisfies $x^3 = x$, and the proof there is a chain of equations. The plan of Volume A14 has a place for such proofs in its Section 7.7, on equational logic, with an exercise that derives commutativity from $x^3 = x$.

## Where it goes

Chapter 8 applies @thm:prmt-structure to left primitive rings with a polynomial identity and proves Kaplansky's theorem. Chapter 12 returns to the radical of algebras over large fields in its study of Köthe's problem. The Weyl algebras of Chapter 1 and the free algebras are left primitive rings that are not left Artinian.

## Other books

[@lam2001, Sections 11 and 12] treats primitive rings, the density theorem, subdirect products and the commutativity theorems. [@herstein1994] builds the structure theory of rings from the radical and the density theorem. Mathlib has a form of the density theorem for semisimple modules, `jacobson_density` [@mathlib2026]. It has no name for primitive rings.
