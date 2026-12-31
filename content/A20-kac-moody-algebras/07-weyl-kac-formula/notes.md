---
title: Notes
---

## History

Weyl found his character formula in 1925, for the compact semisimple Lie groups, by integration over the group [@weyl1925]. Bernstein, Gelfand and Gelfand gave an algebraic proof with Verma modules in 1971 [@bernstein1971]. Our proof of @thm:wkch-character-formula takes the same route: the Casimir operator restricts the factors, and antisymmetry does the rest. In 1974 Kac stated the formula for the symmetrizable Kac-Moody algebras, and he saw that for the affine algebras the denominator identity gives the Macdonald identities [@kac1974]. In 1976 Garland and Lepowsky computed the homology of $\mathfrak{n}_-$ with coefficients in $L(\Lambda)$, and so gave a second proof [@garlandlepowsky1976]; @exr:wkch-garland-lepowsky outlines it. Gabber and Kac proved in 1981 that the Serre relations define $\mathfrak{g}(A)$ for symmetrizable $A$ [@gabberkac1981]. Kumar in 1987 and Mathieu in 1988 proved the formula for every generalized Cartan matrix, with the algebra $\mathfrak{g}^1$ and the modules $L^{\max}(\Lambda)$ [@kumar1987; @mathieu1988]. The two questions of @sec:wkch-next are still open [@marquis2019; @kharekrishnateja2022]. The preprint [@chensuyang2026] of December 2026 claims an answer to the second one, and it is not refereed yet.

## Where it goes

Chapter 8 reads the denominator identity of the affine algebras as the identities of Jacobi and Macdonald. It also divides principal specializations of level $3$ and finds the products of Rogers and Ramanujan. Chapter 10 writes the characters of the affine algebras with theta functions, and Chapter 11 builds $L(\Lambda_0)$ by vertex operators. Its last section states the principal construction of Lepowsky and Wilson, on a space of polynomials whose graded dimension is @eq:wkch-odd-parts.

In Mathlib [@mathlib2026], `CoxeterSystem.lengthParity` is the homomorphism from a Coxeter group to $\mathbb{Z}/2$ given by the parity of the length; it is the sign $\varepsilon$ of @lem:wkch-sign. `HahnSeries` gives formal sums with well ordered support, which is close to the ring $\mathcal{E}$. Mathlib has no Weyl character formula. @exr:wkch-lean-two-generators checks a truncated identity with `ring`.

## Other books

[@kac1990, Chapter 10] proves the character formula and the denominator identity, and it treats the specializations of the characters. [@kac1990, Chapter 9] proves the Gabber-Kac theorem. [@carter2005, Chapter 19] proves the formula for the symmetrizable algebras. For a simple Lie algebra the same proof is in A9 Chapter 12.

## Talk about it

1. Which step of the proof of @thm:wkch-character-formula fails for a matrix that is not symmetrizable, and which step still works?
2. The formula for the trivial module is an identity of formal sums. Why is it not enough to check it at finitely many points, as one can for a polynomial?
3. @prop:wkch-relations needs the character formula, although its statement says nothing about characters. Explain to a friend why.
4. The principal specialization of $L(\Lambda)$ is a product over the roots of $\mathfrak{g}(A^T)$, not of $\mathfrak{g}(A)$. Find a matrix $A$ for which the two root systems differ, and compare the two products up to $q^6$.
5. Small project: use the program `examples/A20/character` to compute the root multiplicities for $a_{12} = a_{21} = -5$ up to height $10$, and compare them with the dimensions of the free Lie algebra on two generators.
