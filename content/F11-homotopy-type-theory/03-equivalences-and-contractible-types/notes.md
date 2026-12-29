---
title: Notes
---

## History

Voevodsky began a library of formalized mathematics in Coq in February 2010. In it a map is a weak equivalence when all its homotopy fibers are contractible [@voevodsky2015]. This was the first definition of an equivalence in homotopy type theory, and with function extensionality the data of a contractible map form a proposition. The library also proves that an equivalence gives equivalences of path types, as in @thm:eqvt-ap-equivalence.

The other definitions came later, and Joyal suggested bi-invertible maps as the definition. The half adjoint form and @thm:eqvt-adjointify adapt standard facts about adjoint equivalences in higher category theory and in homotopy theory. The notes to Chapter 4 of the book of 2013 give this history [@hottbook2013].

## Where it goes

Chapter 4 adds the univalence axiom and proves function extensionality from it. With function extensionality the three types of data of @sec:eqvt-adjoint become propositions, so they are equivalent types. Part 3 of @prop:eqvt-type-formers becomes an equivalence of $\Pi$-types. Chapter 4 also proves that families over $A$ are the same as maps into $A$, with the fibers and total spaces of @sec:eqvt-fibres and @sec:eqvt-families. Chapter 5 computes path types in subtypes, and proves that types with decidable equality are sets.

## Other books

The book of 2013 [@hottbook2013, Sections 4.2, 4.4 and 4.7] treats half adjoint equivalences, contractible fibers and the calculus of equivalences, with a concatenation defined by induction on both paths. Its Theorem 4.7.7 is our @thm:eqvt-total. Rijke [@rijke2025] gives the fundamental theorem of identity types a chapter of its own, after contractible maps and before propositions and sets. He uses it to compute equality on $\mathbb{N}$, as in @ex:eqvt-nat-codes.
