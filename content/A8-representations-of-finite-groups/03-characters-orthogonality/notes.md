---
title: Notes
---

## History

Characters came from Dedekind's group determinant, the subject of his letters to Frobenius in 1896 [@hawkins1971] and of @exr:chor-group-determinant. In the same year Frobenius defined the characters of a finite group through the constants $a_{CDE}$ of the products of class sums, as in @prop:chor-class-sums, and he proved the orthogonality relations [@frobenius1896b]. Only later did he read the characters as traces of matrices. Molien had found in 1893 that a semisimple algebra over $\mathbb{C}$ is a product of matrix algebras [@molien1893]. Applied to $\mathbb{C}[G]$, this gives the count of @thm:chor-basis. Schur gave in 1905 the proof of @thm:chor-orthogonality by averaging and his lemma [@schur1905]. The second edition of Burnside's book of 1911 [@burnside1911] made characters a tool for finite groups.

## Where it goes

Chapter 4 builds the character tables of small groups from the results of this chapter, and completes the table of $A_5$ with @prop:chor-virtual-irreducible. Chapter 5 induces characters from subgroups and proves Frobenius reciprocity, with the inner product of @def:chor-inner-product. Chapter 7 shows that the values $\omega_\chi(z_C)$ of @def:chor-central-character are algebraic integers, and deduces that $\chi(1)$ divides $|G|$. Chapter 11 shows how much of the theory fails when the characteristic divides $|G|$.

In Mathlib [@mathlib2026], the character of a representation is `Representation.character`, and for the category of representations of finite dimension it is `FDRep.character`. @prop:chor-basic is `Representation.char_one`, `Representation.char_conj` and `Representation.char_mul_comm`. @prop:chor-constructions is `Representation.char_tensor`, `Representation.char_dual` and `Representation.char_linHom`. @thm:chor-orthogonality is `Representation.char_orthonormal` and `FDRep.char_orthonormal`. @prop:chor-hom-dim is `Representation.card_inv_mul_sum_char_mul_char_eq_finrank`, with `FDRep.finrank_hom_simple_simple` for the irreducible case, and the formula for $\dim V^G$ is `FDRep.average_char_eq_finrank_invariants`. @thm:chor-irreducibility is `FDRep.simple_iff_char_is_norm_one`. @thm:chor-basis, @thm:chor-central-idempotents and @thm:chor-fourier-inversion are not yet in Mathlib in this form.

## Other books

[@serre1977, Chapter 2] proves the orthogonality relations, the basis theorem and the decomposition of the regular representation in a short and clear way, and Section 2.7 has the projections onto the isotypic components. [@fultonharris1991, Lecture 2] develops characters with many examples, among them $S_4$ and the symmetric and exterior squares. [@jamesliebeck2001, Chapters 13 to 16] treats characters, inner products and the regular character slowly, with many worked computations. [@isaacs1976, Chapter 2] builds the theory over $\mathbb{C}$ from the group algebra, with the class sums and the central idempotents.
