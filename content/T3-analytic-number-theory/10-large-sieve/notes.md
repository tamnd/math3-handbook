---
title: Notes
---

## History

Yu. V. Linnik published the large sieve in 1941 in a note of three pages [@linnik1941]. A. Rényi used it in 1948 to show that every even number is the sum of a prime and a number with a bounded number of prime factors [@renyi1948]. E. Bombieri proved a strong form for characters in 1965, and from it the theorem of Chapter 11 [@bombieri1965]. H. Davenport and H. Halberstam stated the inequality for arbitrary points with a given least distance [@davenporthalberstam1966b]. P. X. Gallagher found the short proof of Section 10.2 [@gallagher1967]. H. L. Montgomery and R. C. Vaughan proved the sharp forms [@montgomeryvaughan1973; @montgomeryvaughan1974].

V. Brun used the sieve of Eratosthenes for twin primes in 1915 [@brun1915]. E. C. Titchmarsh used Brun's method for the primes in a progression in 1930 [@titchmarsh1930].

## Where it goes

Chapter 11 uses @thm:anls-bilinear and @thm:anls-brun-titchmarsh for the theorem of Bombieri and Vinogradov. Chapter 12 uses mean values for the zeros of $\zeta(s)$. T9 begins with the sieves of Section 10.10.

## Other books

[@montgomery1978] is a survey of the inequality, its proofs and its constants. [@davenport2000, Chapter 27] is short and close to Sections 10.2 to 10.5. [@iwanieckowalski2004, Chapter 7] has the general principle and many other families in place of the characters.

Mathlib [@mathlib2026] has the adjoint of a linear map, `ContinuousLinearMap.adjoint`, with the same norm. This is @lem:anls-duality in general. It also has the main definitions of Selberg's sieve, for example `SelbergSieve`. We did not find the large sieve inequality there. A Lean module for this chapter would be `Math3/T3/Ch10LargeSieve.lean`. New in it would be @thm:anls-additive and @thm:anls-brun-titchmarsh.
