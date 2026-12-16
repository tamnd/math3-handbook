---
title: Notes
---

## History

Gauss proved in 1801 that $\Phi_p(x)$ is irreducible for every prime $p$, in Section VII of the Disquisitiones, where he studied the division of the circle into equal parts [@gauss1801]. His proof does not use a shift and Eisenstein's criterion, which came later. Gauss also wrote an eighth section on congruences modulo a prime for polynomials. There he counted the irreducible polynomials of each degree modulo $p$, with the formula of @thm:irrt-count. He did not publish this section, and it appeared only after his death.

Schönemann published the criterion of @sec:irrt-eisenstein in 1846, in a long study of congruences modulo powers of a prime [@schonemann1846]. His form is the one of @exr:irrt-schonemann. Eisenstein published the criterion in 1850 [@eisenstein1850]. He stated it also for the Gaussian integers, since he needed it for the division of the lemniscate. For many years the criterion carried only the name of Eisenstein. Cox tells the story of both proofs, and why each author needed the result [@cox2011].

The irreducibility of $\Phi_n$ for every $n$ was proved by Kronecker and Dedekind in the 1850s. A5 gives a proof that, like the proofs of this chapter, reduces modulo primes.

Factoring over finite fields became a practical method with Berlekamp in 1967 [@berlekamp1967], who needed it for codes that correct errors. Zassenhaus combined factoring modulo a prime with Hensel's lemma in 1969 [@zassenhaus1969]. This gave the first practical method to factor polynomials over $\mathbb{Z}$. Lenstra, Lenstra and Lovász found in 1982 a method based on lattices that factors in polynomial time.

## Where it goes

Chapter 7 proves the Chinese remainder theorem for rings, which is the step of Berlekamp's method that turns a factorization into a direct product. A5 Galois Theory builds the finite fields $\mathbb{F}_{p^n}$, and @prop:irrt-frobenius-product becomes the statement that $\mathbb{F}_{p^n}$ is the splitting field of $x^{p^n} - x$. A5 also proves that every $\Phi_n$ is irreducible over $\mathbb{Q}$, and it reads the factor degrees of @prop:irrt-mod-p-degrees as the cycle types of elements of a Galois group. The theorem of Chebotarev says how often each pattern occurs. The behaviour of $x^4 + 1$ then has a clear reason: its Galois group has no element of order 4.

Computer algebra systems factor polynomials with the methods of @sec:irrt-factoring. The lattice methods of 1982 and their later forms are part of the computation shelf.

## Other books

[@knuth1997, Section 4.6.2] gives the algorithms of @sec:irrt-factoring in detail, with Berlekamp's method, the distinct degree factorization and the factorization over $\mathbb{Z}$, together with their running times. [@lidl1997, Chapters 3 and 4] treats the irreducible polynomials over finite fields, their number and their factorization, with many tables. [@dummitfoote2004, Sections 9.4 and 14.3] proves the criteria of this chapter and counts the irreducible polynomials over $\mathbb{F}_p$ with the theory of finite fields.
