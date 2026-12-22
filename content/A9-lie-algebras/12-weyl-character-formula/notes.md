---
title: Notes
---

## History

Hermann Weyl proved the character formula in his papers of 1925 and 1926 on the representations of the semisimple groups [@weyl1925]. His proof used analysis on compact groups: the integration formula of @sec:wchf-link-a8 and the orthogonality of characters. Harish-Chandra determined the center of the enveloping algebra in 1951 [@harishchandra1951]. Freudenthal published his formula for the multiplicities in 1954 [@freudenthal1954]. The proof in this book is the trace computation of @sec:wchf-freudenthal. Kostant expressed the multiplicities by the partition function in 1959 [@kostant1959].

The algebraic proof of @sec:wchf-character-formula needs only the Casimir element. A proof with the same steps, which builds the modules in another way, is in [@etingof2022, Section 26.4].

## Where it goes

This chapter closes the volume. The path went from matrices closed under the bracket to root systems, then to the list of the simple algebras. It ended with their modules of finite dimension and the characters of these modules.

The character formula is also true for the Kac-Moody algebras, in a suitable form and for a suitable class of highest weight modules [@kac1990]. There the denominator identity becomes an identity between an infinite product and an infinite sum. For the simplest infinite case it is Jacobi's triple product identity. The volume A20 treats these algebras. The volume G12 treats compact Lie groups, where Weyl's formula began.

In Mathlib [@mathlib2026] the instance `LieModule.Weight.instFinite` says that a Noetherian module without torsion has finitely many weights. The name `LieCharacter` means a homomorphism from a Lie algebra to its ring of scalars. This is a different notion from a formal character. In the version that this handbook checks, we found no formal character, no Weyl vector, and none of the formulas of Freudenthal, Weyl and Harish-Chandra.

## Other books

Humphreys [@humphreys1972] proves the formulas of Freudenthal, Weyl and Kostant. Carter [@carter2005] treats the character formula for the simple algebras and later for the affine ones. Kac [@kac1990] treats the general case from the start.
