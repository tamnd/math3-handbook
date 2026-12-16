---
title: Sums of two squares in T1
---

## Sums of two squares in T1 {#sec:ufd-t1-link link=T1}

This section links the chapter to the number theory volume, and the rest of the book does not depend on it. T1, Chapter 6 proves the two-square theorem twice. Its first proof (@thm:sqs-two-squares-prime) uses Thue's lemma and the box principle, and it never leaves $\mathbb{Z}$. Its second proof works with the [[gaussian-integer|Gaussian integers]] as numbers: it divides with remainder, runs the Euclidean algorithm, and proves Euclid's lemma for [[gaussian-prime|Gaussian primes]] by hand. Then it lists the Gaussian primes (@thm:sqs-gaussian-primes).

In T1 a Gaussian prime is a nonzero nonunit whose only divisors are units and associates, so it is an irreducible element in the language of @def:ufd-irreducible. T1 must prove Euclid's lemma for these numbers before it can factor uniquely. Here the same step is a general theorem: in a PID every irreducible element is prime (@prop:ufd-pid-irreducible-maximal), and the Euclidean algorithm is needed only to show that $\mathbb{Z}[i]$ is a PID.

The two proofs of the list of Gaussian primes differ at one point. T1 shows that a prime $q \equiv 3 \pmod 4$ stays prime because $q$ is not a sum of two squares. This chapter shows it with ideals: $\mathbb{Z}[i]/(q) \cong \mathbb{F}_q[x]/(x^2 + 1)$ is a field, since $x^2 + 1$ has no root modulo $q$ (@prop:ufd-gaussian-mod-p). The quotient has $q^2$ elements, the field $\mathbb{F}_{q^2}$. For a prime $p \equiv 1 \pmod 4$ the quotient is $\mathbb{F}_p \times \mathbb{F}_p$, by the Chinese remainder theorem of Chapter 7, and for $p = 2$ it has a nilpotent element, as in @ex:rquo-f2-not-field. These three kinds of quotient are the three kinds of prime in @fig:ufd-split-inert. The same pattern holds in every ring of algebraic integers, and T2 develops it.
