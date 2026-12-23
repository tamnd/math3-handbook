---
title: Notes
---

## History

Dedekind introduced the different for number fields in 1882. He called it the *Grundideal*, and he showed that its norm is the discriminant [@dedekind1882]. For a tame prime he found the exponent $e - 1$. The wild primes resisted. Hensel looked for the exact power of a prime in a discriminant, and this question was one of the reasons for his expansions in powers of $p$ [@hensel1897]. The upper bound in @thm:ldif-exponent goes back to him.

Hilbert's report of 1897 has the formula with the orders of the ramification groups [@hilbert1897]. It is older than the general theory of complete fields. Hilbert worked with ideals of number fields, and therefore his proof has to treat all primes over $p$ together.

Ore found in 1926 which exponents occur [@ore1926]. Let $K$ be a finite extension of $\mathbb{Q}_p$. We write the exponent of a totally ramified extension of degree $n$ as $d = n - 1 + j$, and divide with remainder: $j = an + b$ with $0 \leq b < n$. Then $j$ occurs if and only if
$$ \min(v_L(b), v_L(n)) \leq j \leq v_L(n) , $$
where $v_L(b) = n\,v_K(b)$, and $v_L(0) = \infty$. For $K = \mathbb{Q}_2$ and $n = 4$ this excludes $j = 2$ and $j = 4$, so $d = 5$ and $d = 7$, as in @ex:ldif-exponents. One direction is easy to read off from @eq:ldif-eisenstein: the term with $i$ is $n - 1 + j$ exactly if $n\,v_K(ia_i) + i = n + j$.

## Where it goes

Chapter 10 returns to local fields of characteristic $p$, where the exponent of the different has no bound. In T6 each homomorphism $\chi$ of an abelian Galois group has a conductor, with the exponent $c(\chi)$ of @exr:ldif-conductors. The discriminant is the product of the conductors, for local fields and for number fields. In T20 the question of @sec:ldif-finite becomes a question of counting: how many fields of degree $n$ have $\lvert d_E \rvert \leq X$?

Mathlib defines the different for an extension of Dedekind domains (`differentIdeal`). It has the formula for towers (`differentIdeal_eq_differentIdeal_mul_differentIdeal`), both parts of @prop:ldif-derivative (`aeval_derivative_mem_differentIdeal`, `conductor_mul_differentIdeal`), and the theorem that exactly the ramified primes divide the different (`dvd_differentIdeal_iff`) [@mathlib2026]. Hilbert's formula is an open task for the Lean text of this handbook.

## Other books

[@serre1979, Chapters III and IV] has the different for Dedekind domains, and Hilbert's formula with the ramification groups. [@neukirch1999, Chapter III, Section 2] treats the different together with the differentials, and gives the discriminant a geometric meaning. [@cohen1993, Chapter 6] has algorithms for tables of cubic fields.
