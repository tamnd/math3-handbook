---
title: Notes
---

## History

The axioms of a ring came late, long after the examples. Kleiner traces the two roots of ring theory [@kleiner1998]. The commutative root is the arithmetic of algebraic integers, such as $\mathbb{Z}[i]$, in the work of Gauss, Kummer and Dedekind, together with the polynomial rings of algebraic geometry. Dedekind introduced ideals in 1871 to restore unique factorization in rings of algebraic integers. The noncommutative root is the study of hypercomplex numbers, such as the quaternions and the matrices.

Hamilton found the quaternions in 1843, after years of failed attempts to multiply triples, and he published them in a series of papers from 1844 on [@hamilton1844]. They were the first number system in which the product is not commutative. @exr:rng-hamilton follows his rules and shows why triples fail.

Wedderburn proved in 1905 that a finite division ring is commutative [@wedderburn1905]. His first proof had a gap that later writers noticed, and several other proofs followed. Witt's proof of 1931 fills one page [@witt1931]. It uses only the class equation and the cyclotomic polynomials, and @exr:rng-wedderburn follows it.

Emmy Noether's paper of 1921 on ideals in rings [@noether1921] made the abstract ring and its ideals the center of the subject. She replaced the computations with algebraic integers and polynomials by conditions on chains of ideals, which Chapter 11 studies. The word "ring" comes from the word *Zahlring* of Hilbert, for a ring of algebraic integers.

## Where it goes

Chapter 2 builds the quotient ring $R/I$ of a ring by an ideal and proves the isomorphism theorems, so that every ideal becomes a kernel. It also defines prime and maximal ideals, and it uses @thm:rng-field-ideals to show that $R/M$ is a field for a maximal ideal $M$. Chapter 3 studies the rings without zero divisors and their fields of fractions. Chapters 4 to 6 study factorization in rings such as $\mathbb{Z}[i]$ and $F[x]$. Chapter 7 proves the Chinese remainder theorem for ideals, which explains the isomorphism $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$ and the idempotents of $\mathbb{Z}/n$. Chapters 8 to 10 replace the vector spaces of A1 and A2 by modules over a ring.

## Other books

[@dummitfoote2004, Chapter 7] covers the same ground: rings, examples such as the quaternions and the group rings, ring homomorphisms, ideals and quotient rings. It allows rings without $1$ and adds the identity as an extra condition when it needs it.
