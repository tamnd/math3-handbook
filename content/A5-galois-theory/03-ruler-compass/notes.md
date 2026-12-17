---
title: Notes
---

## History

The three problems are Greek. Heath [@heath1921v1, Chapter VII] collects the ancient solutions, which all go beyond ruler and compass. Menaechmus doubled the cube with conic sections, and Archimedes trisected the angle with a marked ruler, the neusis of @fig:rcc-neusis. Dinostratus squared the circle with the quadratrix of Hippias, a curve traced by a moving line. The Greeks seem to have believed that ruler and compass could not do these things, but they had no means to prove it.

The proof came from algebra. Gauss [@gauss1801] showed in 1796, at the age of 18, that the regular 17-gon can be constructed. His last section of the Disquisitiones Arithmeticae solves $x^n - 1 = 0$ by a chain of equations of low degree, the periods of @exr:rcc-gauss. He stated the condition of @thm:rcc-polygon-necessary and claimed it was also necessary. Wantzel [@wantzel1837] gave the first proof in 1837. He showed that a constructible number satisfies an irreducible equation of degree a power of 2. From this he settled the cube, the angle and the polygons in a few pages.

The circle took longer, since its proof needs more than algebra. Lindemann [@lindemann1882] proved in 1882 that $\pi$ is transcendental, building on Hermite's proof for $e$. With that, $\sqrt\pi$ is not algebraic, and so not constructible.

## Where it goes

Chapter 6 proves the full criterion of @sec:rcc-converse: an algebraic number is constructible exactly when the splitting field of its minimal polynomial has degree a power of 2. The proof uses the fundamental theorem and the fact that a group of order $2^n$ has a chain of subgroups of index 2. Chapter 7 shows that the Galois group of $\mathbb{Q}(\zeta_n)$ has order $\varphi(n)$, which completes the theorem on polygons. Chapter 8 replaces square roots by roots of any order, to study solving by radicals, and Chapter 10 computes the Galois group of $x^4 - x - 1$.

The package `construct` returns in Chapter 7 for the polygons. Mathlib [@mathlib2026] has no notion of a constructible number. It has Euler's function as `Nat.totient` and the numbers $2^{2^n} + 1$ as `Nat.fermatNumber`. The triple angle formula is `Real.cos_three_mul`, and a cubic with no root is irreducible by `Polynomial.irreducible_of_degree_le_three_of_not_isRoot`. Transcendence is `Transcendental`.

## Other books

[@dummitfoote2004, Section 13.3] proves the impossibility of doubling the cube and trisecting the angle with the same degree count, and leaves the polygons to the chapter on cyclotomic fields.
