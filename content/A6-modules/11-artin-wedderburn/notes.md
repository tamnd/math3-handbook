---
title: Notes
---

## History

Molien studied in 1893 the hypercomplex number systems of finite dimension over $\mathbb{C}$ [@molien1893]. He showed that a simple system, one with no proper homomorphic image, is a full matrix algebra. Cartan reached the same results in 1898 by other methods, and he treated the real case as well [@cartan1898]. Over $\mathbb{C}$ this is @cor:artw-closed.

Wedderburn proved in 1908 that an algebra of finite dimension over any field has a largest nilpotent ideal, as in @exr:artw-wedderburn1908. The quotient is a product of simple algebras, and each simple algebra is a matrix algebra over a division algebra [@wedderburn1908]. Artin replaced the finite dimension in 1927 by both chain conditions on left ideals [@artin1927]. That step gave @thm:artw-wedderburn and @thm:artw-artin-wedderburn for rings. Hopkins showed in 1939 that the descending chain condition implies the ascending one [@hopkins1939], so the minimum condition is enough. The proof by idempotents in @lem:artw-brauer follows Brauer. Rieffel gave the short proof of @prop:artw-rieffel in 1965 [@rieffel1965].

## Where it goes

Chapter 12 introduces the Jacobson radical $J(R)$. For a left Artinian ring it is the largest nilpotent ideal, and $R/J(R)$ is semisimple, which extends @exr:artw-wedderburn1908. A8 proves Maschke's theorem for each finite group and studies the factors $M_{n_i}(\mathbb{C})$ of $\mathbb{C}[G]$ with characters. There @thm:artw-sum-of-squares becomes $|G| = \sum \chi_i(1)^2$.

In Mathlib [@mathlib2026], `IsSimpleRing` is @def:artw-simple-ring, and the instance `IsSimpleRing.matrix` with `DivisionRing.isSimpleRing` gives the first part of @thm:artw-matrix-simple. `TwoSidedIdeal.orderIsoMatrix` is @prop:artw-matrix-ideals. `IsSimpleRing.tfae` and `IsSimpleRing.isSemisimpleRing_iff_isArtinianRing` show that a simple ring is semisimple exactly when it is Artinian. `IsSimpleRing.exists_ringEquiv_matrix_divisionRing` and `IsSimpleRing.exists_ringEquiv_matrix_end_mulOpposite` are @thm:artw-wedderburn. `IsSemisimpleRing.exists_ringEquiv_pi_matrix_divisionRing`, `IsSemisimpleRing.exists_algEquiv_pi_matrix_divisionRing` and `isSemisimpleRing_iff_pi_matrix_divisionRing` are @thm:artw-artin-wedderburn, and `IsSemisimpleRing.exists_algEquiv_pi_matrix_of_isAlgClosed` is @cor:artw-closed. `IsArtinianRing.isSemisimpleRing_of_isReduced` gives part 2 of @thm:artw-commutative, and `IsArtinianRing.equivPi` writes a reduced commutative Artinian ring as the product of its residue fields $R/\mathfrak{m}$. `IsArtinianRing.isSemisimpleRing_iff_jacobson` is a form of @thm:artw-no-nilpotent with the radical. Rieffel's theorem, Brauer's lemma, the Weyl algebra, @thm:artw-sum-of-squares and @thm:artw-no-nilpotent in the form of nilpotent left ideals are not in Mathlib.

## Other books

[@lam2001] proves the Wedderburn and Artin-Wedderburn theorems in Section 3, with Brauer's lemma and many examples. [@andersonfuller1992] treats the theorem by the methods of modules, with the socle and the endomorphism rings of semisimple modules.
