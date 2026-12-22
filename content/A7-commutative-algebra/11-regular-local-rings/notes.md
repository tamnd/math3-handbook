---
title: Notes
---

## History

Krull's paper of 1938 developed the dimension theory of local rings, and it singled out the local rings whose maximal ideal has as few generators as the dimension allows [@krull1938]. Zariski's paper of 1947 studied the simple points of an algebraic variety over an arbitrary field [@zariski1947]. It compared the regularity of the local ring with the criterion by derivatives. In 1959 Auslander and Buchsbaum proved that every regular local ring is a unique factorization domain [@auslanderbuchsbaum1959]. Nagata's book of 1962 gave the theory of Noetherian local rings in a systematic form [@nagata1962]. Can a variety with singular points be replaced by a regular one that agrees with it outside those points? Hironaka proved in 1964 that it can, over every field of characteristic $0$ [@hironaka1964].

## Where it goes

Chapter 12 compares the dimension of a ring with the dimensions of the fibres of a flat map. A16 proves the two theorems that @sec:rlr-regular-rings states. There a Noetherian local ring is regular exactly when every finitely generated module has a finite free resolution. G7 defines the tangent space of a variety as the dual of $\mathfrak{m}/\mathfrak{m}^2$, and calls a point smooth when the matrix of @thm:rlr-jacobian has rank $n - d$ there. It uses @thm:rlr-domain to show that a smooth point lies on one component. The regular local rings of dimension $1$ are the local rings of smooth curves and of rings of integers.

In Mathlib [@mathlib2026] the cotangent space is `IsLocalRing.CotangentSpace`, a case of `Ideal.Cotangent`. Part 1 of @prop:rlr-dim-edim is `IsLocalRing.spanFinrank_maximalIdeal_eq_finrank_cotangentSpace`, and part 2 is `ringKrullDim_le_spanFinrank_maximalIdeal`. A regular local ring is `IsRegularLocalRing`. The library compares the dimension with the least number of generators of $\mathfrak{m}$, as in `isRegularLocalRing_iff`, and `IsRegularLocalRing.iff_finrank_cotangentSpace` gives our definition. The test after @def:rlr-regular-local is `IsRegularLocalRing.of_spanFinrank_maximalIdeal_le`. Embedding dimension $0$ and at most $1$ are `IsLocalRing.finrank_cotangentSpace_eq_zero_iff` and `IsLocalRing.finrank_cotangentSpace_le_one_iff`. A regular ring is `IsRegularRing`, defined by all prime ideals as here. A local ring that is regular as a ring is a regular local ring by `IsRegularLocalRing.of_isRegularRing_of_isLocalRing`. The converse is Serre's theorem. @prop:rlr-polynomial is `Polynomial.isRegularRing_of_isRegularRing`, and `MvPolynomial.isRegularRing_of_isRegularRing` for finitely many variables. The library also has an instance that makes every Dedekind domain a regular ring. Its `Ideal.subset_union_prime` allows two ideals of the family not to be prime, so @lem:rlr-avoid follows from it directly. The version that we checked has regular local rings in two files, with the definitions and polynomial rings. @thm:rlr-domain, @thm:rlr-graded, @prop:rlr-quotient and @thm:rlr-jacobian are not among their statements.

## Other books

[@atiyahmacdonald1969, Chapter 11] treats regular local rings at the end of its dimension theory, through the graded ring. [@matsumura1986] proves Serre's theorem and the theorem of Auslander and Buchsbaum with homological methods. [@eisenbud1995] discusses the Jacobian criterion over general fields and has many examples from geometry.
