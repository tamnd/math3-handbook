---
title: Notes
---

## History

Computation modulo a polynomial is older than the concept of a ring. Cauchy described the complex numbers in 1847 as real polynomials computed modulo $x^2 + 1$, which is @ex:rquo-complex. Kronecker made the method general in 1887 [@kronecker1887]. He replaced the algebraic numbers by classes of polynomials modulo systems of moduli, such as a prime together with a polynomial. In this way he could compute with the roots of a polynomial without first proving that a field of roots exists. @thm:rquo-adjoin-root is his construction in modern words, and @exr:rquo-kronecker follows his setting.

Steinitz built the abstract theory of fields in 1910 [@steinitz1910]. He used the adjunction of a root to make every field part of a field in which each polynomial splits. Emmy Noether gave the theory of ideals and the isomorphism theorems their general form in the 1920s, and her paper of 1927 [@noether1927] states them for modules. Prime and maximal ideals come from the ideal theory of rings of algebraic integers, which Dedekind began.

Krull proved in 1929 that every proper ideal of a commutative ring with one lies in a maximal ideal [@krull1929]. He used the well ordering theorem. Zorn's lemma of 1935 [@zorn1935] gave the short proof of @prop:rquo-maximal-exists, and that proof is now the standard one.

## Where it goes

Chapter 3 studies domains and builds the field of fractions of a domain. Chapter 4 asks when every ideal is principal, as in $\mathbb{Z}$ and $F[x]$, and it uses maximal ideals to factor into primes. Chapter 6 gives tests for irreducible polynomials, so that $F[x]/(f)$ is a field. Chapter 7 splits a quotient $R/(IJ)$ into a product when $I$ and $J$ are coprime. Chapter 11 studies the rings in which every chain of ideals stops, and it returns to the link between points and maximal ideals.

A5 starts from @thm:rquo-adjoin-root. It adjoins roots one at a time to build the splitting field of a polynomial, and it builds a finite field with $p^n$ elements for each prime power. Commutative algebra treats the set of prime ideals of a ring as a space, and @fig:rquo-spec-z is a first picture of it.

## Other books

[@dummitfoote2004, Chapter 7] defines quotient rings, proves the isomorphism theorems for rings, and studies prime and maximal ideals with many examples. Its Chapter 13 builds $F[x]/(f)$ as a field with a root of $f$. [@dummitfoote2004, Chapter 9] studies polynomial rings and gives the prime ideals of $\mathbb{Z}[x]$.
