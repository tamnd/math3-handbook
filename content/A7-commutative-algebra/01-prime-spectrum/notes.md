---
title: Notes
---

## History

Noether's paper of 1921 on ideal theory in rings made the ideals of a commutative ring, and their chain condition, the main objects of study [@noether1921]. Krull took the prime ideals as the basic notion. In 1928 he studied chains of prime ideals and proved the principal ideal theorem, the start of the theory of dimension [@krull1928b]. In 1929 he proved by a well-ordering of the ring that every proper ideal lies in a maximal ideal [@krull1929]. The proof of @thm:prsp-nilradical uses the same idea in the form of Zorn's lemma. The set of all primes as a space came later, from algebraic geometry. Mumford's Red Book drew $\operatorname{Spec}\mathbb{Z}[x]$ as a plane over the line $\operatorname{Spec}\mathbb{Z}$, the picture of @fig:prsp-opening [@mumford1999]. In 1969 Hochster found which topological spaces are spectra of rings [@hochster1969].

## Where it goes

Chapter 2 attaches a local ring to each point of the spectrum and finds the primes of a ring of fractions. Chapter 6 proves the Nullstellensatz, which identifies the closed points of $\operatorname{Spec} k[x_1, \dots, x_n]$ for algebraically closed $k$, and computes $\dim k[x_1, \dots, x_n] = n$. Chapter 7 proves the principal ideal theorem and shows that the primes of a Noetherian ring have finite height.

In Mathlib [@mathlib2026], the spectrum is `PrimeSpectrum`, with the topology `PrimeSpectrum.zariskiTopology`. The sets $V(I)$ and $D(f)$ are `PrimeSpectrum.zeroLocus` and `PrimeSpectrum.basicOpen`. The map of @prop:prsp-functorial is `PrimeSpectrum.comap`, and @thm:prsp-nilradical is `nilradical_eq_sInf`. @thm:prsp-correspondence is `PrimeSpectrum.vanishingIdeal_zeroLocus_eq_radical` with `PrimeSpectrum.zeroLocus_vanishingIdeal_eq_closure`. @thm:prsp-irreducible is `PrimeSpectrum.isIrreducible_iff_vanishingIdeal_isPrime`. The minimal primes are `Ideal.minimalPrimes`, the Krull dimension is `ringKrullDim`, and the height is `Ideal.height`, and for a prime `p : PrimeSpectrum R` it is `Order.height p` by `PrimeSpectrum.height_eq_orderHeight`. @prop:prsp-dim-zx is not yet in Mathlib in this form.

## Other books

[@atiyahmacdonald1969, Chapter 1] proves the facts on the nilradical and the radical, and the exercises of its Chapter 1 develop the Zariski topology. [@eisenbud1995, Chapter 1] traces the subject to number theory and geometry, and links ideals with varieties. [@matsumura1986, Chapter 2] treats the spectrum and takes the first steps in the theory of dimension.
