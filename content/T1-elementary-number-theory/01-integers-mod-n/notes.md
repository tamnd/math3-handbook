---
title: Notes
---

## History

Problems with remainders are old. The problem of Sunzi, from a Chinese manual of the third to fifth century, asks for a number with given remainders modulo 3, 5 and 7. The method of Garner in @sec:zn-computing solves it one modulus at a time. But for a long time each such problem was solved on its own, without a common language.

Gauss gave that language in his *Disquisitiones Arithmeticae* of 1801 [@gauss1801]. He introduced the word modulus and the sign $\equiv$ in its first two articles. Section 2 of the book treats congruences of the first degree and systems of them, with the results of @sec:zn-linear and @sec:zn-crt. In article 43 Gauss proved that a congruence of degree $m$ modulo a prime has at most $m$ roots, and he said that Lagrange had found this first. He noted that the theorem fails for composite moduli.

Wilson's theorem has a curious history, told by Weil [@weil1984]. Edward Waring stated it in his *Meditationes Algebraicae* of 1770 and gave the credit to his student John Wilson, but neither had a proof. Lagrange proved it in 1771 by comparing the coefficients of two polynomials, the idea of @exr:zn-wilson-history. In articles 76 to 78 Gauss told this story and proved the theorem by pairing inverses. In article 78 he stated the result of @exr:zn-gauss-product on the product of the units modulo any $n$.

Kurt Hensel introduced the $p$-adic numbers in 1897 [@hensel1897]. He wrote a number as a series $a_0 + a_1 p + a_2 p^2 + \dots$ in powers of a prime and found its digits one at a time, as in @fig:zn-hensel-tree. The lifting of @thm:zn-hensel is one step of that construction, and the result for $p$-adic numbers carries his name.

Harvey Garner proposed in 1959 to build computers that store an integer by its residues modulo several coprime moduli [@garner1959]. Sums and products are then computed modulo each modulus at once, with no carries between them, and @alg:zn-crt converts the residues back to ordinary digits. Modern programs use the same idea to multiply huge numbers. The search for the shortest way to compute $x^e$, the addition chains of @sec:zn-computing, is discussed at length by Knuth [@knuth1997, Section 4.6.3].

## Where it goes

The rest of the volume works inside $(\mathbb{Z}/n\mathbb{Z})^{\times}$. Chapter 2 studies the orders of units, proves with @thm:zn-lagrange that $(\mathbb{Z}/p\mathbb{Z})^{\times}$ has an element whose powers give every unit, and decides for which $n$ this holds. Chapters 3 and 4 ask which units are squares, and the count of roots of @prop:zn-root-count returns for $x^2 \equiv a$. Chapter 11 tests primes with repeated squaring and factors numbers, and Chapter 12 builds RSA from Euler's theorem, @alg:zn-power-mod and @alg:zn-crt. The package `modarith` is imported in all of them. Outside this volume, A3 treats $(\mathbb{Z}/n\mathbb{Z})^{\times}$ as a group, and T2 and T5 continue the $p$-adic numbers of Hensel.

## Other books

[@irelandrosen1990, Chapters 3 and 4] treats congruences, the Chinese remainder theorem as a statement about rings, and the structure of the units modulo $n$, at a faster pace and with more algebra. [@nivenzuckerman1991, Chapter 2] treats congruences, the Chinese remainder theorem, prime power moduli and fast computation, with many exercises, and goes on to primitive roots.
