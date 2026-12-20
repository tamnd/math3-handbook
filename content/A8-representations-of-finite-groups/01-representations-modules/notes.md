---
title: Notes
---

## History

Representations started from a determinant. Dedekind took the matrix of the regular representation, with a variable $x_g$ for each element, and studied how its determinant factors. He told Frobenius about it in letters of 1896 [@hawkins1971]. Led by this determinant, Frobenius defined the characters of a finite group in the same year, from the constants of the products of its classes, and proved their orthogonality [@frobenius1896b]. A second paper of 1896 tied the characters to the factors of the determinant. Only in the next year did he describe the characters as the traces of matrix representations. Burnside's book of 1897 [@burnside1897] gave the theory of finite groups before characters. Its second edition of 1911 [@burnside1911] added representations and characters, and used them to prove results on the groups themselves. Schur rebuilt the theory in 1905 from his lemma [@schur1905], as in @exr:rgal-schur1905. Noether turned representations into modules over the group algebra in 1929 [@noether1929], which is @thm:rgal-modules.

## Where it goes

Chapter 2 proves Maschke's theorem: over $\mathbb{C}$, and over every field whose characteristic does not divide $|G|$, each subrepresentation has an invariant complement, so each representation is a sum of irreducible ones. The shear of @sec:rgal-small shows why the condition on the characteristic is needed. Chapter 3 turns the traces of @sec:rgal-opening into characters and proves that they decide equivalence over $\mathbb{C}$. Its first tool is the averaging of @exr:rgal-schur1905.

In Mathlib [@mathlib2026], a representation is `Representation k G V`, a monoid homomorphism `G →* (V →ₗ[k] V)`. The intertwining maps are `Representation.IntertwiningMap`. The dictionary of @thm:rgal-modules is `Representation.asModule` with `Representation.ofModule`, and irreducibility is `Representation.IsIrreducible`, with `Representation.irreducible_iff_isSimpleModule_asModule`. @thm:rgal-abelian-degree-one is `Representation.IsIrreducible.finrank_eq_one_of_isMulCommutative`. The permutation representation is `Representation.ofMulAction`, the dual is `Representation.dual`, the tensor product is `Representation.tprod`, and the invariants are `Representation.invariants`. For @thm:rgal-hom-invariants Mathlib has `Representation.linHom` and `Representation.invariantsEquivIntertwiningMap`. @prop:rgal-linear-abelianization is not yet in Mathlib in this form.

## Other books

[@serre1977, Chapter 1] covers representations, subrepresentations, irreducible representations and tensor products in a few pages, and Section 6.1 of the same book treats representations as modules. [@fultonharris1991, Lecture 1] starts with the same definitions and finds the representations of the abelian groups and of $S_3$, as in @sec:rgal-small. [@jamesliebeck2001, Chapters 3 to 9] goes slowly from group representations to $FG$-modules, group algebras, homomorphisms, Maschke's theorem and Schur's lemma, with many worked examples.
