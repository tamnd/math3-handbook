---
title: Primes and congruences
---

Write the numbers from 1 to 100 in ten rows. Circle 2, and cross out every second number after it: 4, 6, 8, and so on. The next number that is not crossed out is 3. Circle it, and cross out every third number after it. Go on in this way with 5 and with 7. The numbers that are left are the primes up to 100, and @fig:sieve-100 shows them. There are 25 of them, and they do not follow a simple pattern: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, and so on.

::: figure fig:sieve-100 {fig=f1-sieve-100 width=0.62}
The sieve of Eratosthenes on 1 to 100. The 25 primes are in colour. Each other number from 4 on has a stroke that shows its least prime factor. There is a rising stroke for 2, a falling stroke for 3, a flat stroke for 5 and an upright stroke for 7. No number up to 100 needs a larger factor, since $11 \cdot 11 = 121$.
:::

The primes are the atoms of multiplication. Each natural number from 2 on is a product of primes, and in only one way. This chapter proves that fact, the fundamental theorem of arithmetic, from the tools of Chapter 8. Then it turns to arithmetic with remainders. On a clock, 9 hours after 7 o'clock it is 4 o'clock, and arithmetic of this kind has its own rules, which go back to Fermat and Euler. The chapter ends with RSA, a method of secret writing that rests on these rules and that protects messages on the internet each day.

## Goals

After this chapter you can:

- decide whether a number is prime, and find the primes up to $n$ with the sieve of Eratosthenes;
- prove Euclid's lemma and Euclid's theorem that there are infinitely many primes;
- prove that the factorization into primes exists and is unique, and use it to find divisors, gcds and lcms;
- compute with congruences, find inverses modulo $n$, and know when they exist;
- prove Fermat's little theorem and Euler's theorem, and compute large powers modulo $n$;
- solve two congruences with coprime moduli by the Chinese remainder theorem;
- explain why RSA works, with small numbers.

## Prerequisites

This chapter builds on Chapter 8: divisibility (@def:divides), the division algorithm (@thm:division-algorithm), the gcd and Bézout's identity (@thm:bezout), and the lemma that a coprime factor can be cancelled (@lem:div-coprime-divides). From Chapter 7 you need strong induction (@thm:strong-induction) and the fact that each $n \geq 2$ is a product of primes (@prop:ind-prime-product). From Chapter 6 you need congruence modulo $n$ (@ex:rel-congruence) and the classes $\mathbb{Z}_n$ (@ex:rel-integers-mod-n).
