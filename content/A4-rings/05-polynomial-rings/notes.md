---
title: Notes
---

## History

Polynomials with integer coefficients and their congruences fill Section 2 of the *Disquisitiones Arithmeticae* of Gauss [@gauss1801]. In article 42 he proves that if two monic polynomials with rational coefficients are not both integral, then their product is not integral. This is the form of Gauss's lemma in @exr:pring-gauss-art42. In article 43 he proves that a congruence of degree $m$ modulo a prime has at most $m$ roots, and he credits this theorem to Lagrange. The proof is the one of @thm:pring-roots, written with congruences.

The modern form of the lemma, with the content over an arbitrary UFD, came with the abstract rings of the twentieth century. The theorem that $R[x]$ is a UFD when $R$ is one, and so the unique factorization in $\mathbb{Z}[x_1, \dots, x_n]$ and $F[x_1, \dots, x_n]$, is now standard in the textbooks [@dummitfoote2004, Section 9.3].

## Where it goes

Chapter 6 uses Gauss's lemma to test polynomials over $\mathbb{Z}$ for irreducibility: by reduction modulo a prime, and by Eisenstein's criterion, whose proof is the reduction of @sec:pring-gauss-lemma. Chapter 11 proves Hilbert's basis theorem: every ideal of $F[x_1, \dots, x_n]$ is finitely generated, although it need not be principal. A5 Galois Theory adjoins the roots of irreducible polynomials over $\mathbb{Q}$, and Gauss's lemma lets it work with integer coefficients and reduce them modulo primes.

The ring $F[x_1, \dots, x_n]$ is the start of algebraic geometry. Its prime ideals, such as $(x^2 + y^2 - 1)$ in @ex:pring-circle, describe curves and surfaces, and its maximal ideals $(x - a, y - b)$ describe points.

## Other books

[@dummitfoote2004, Chapter 9] covers the same ground. Section 9.1 treats polynomial rings and Section 9.2 rings over a field. Section 9.3 proves Gauss's lemma and the UFD theorem, and Section 9.4 gives irreducibility tests. It proves the lemma in the same way, by reduction modulo a prime.
