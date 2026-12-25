---
title: Applications
---

Many questions about primes ask which primes divide the values of a polynomial. For quadratic polynomials, reciprocity answers them with a congruence.

## Prime divisors of quadratic polynomials

::: proposition prop:rcp-primes-n2-plus-1 (Prime divisors of n² + 1, n² − 2 and n² + n + 1) {lean="none: this library has only the part on n² + 1, not the other two parts"}
Let $p$ be an odd prime.

1. $p$ divides $n^2 + 1$ for some integer $n$ exactly when $p \equiv 1 \pmod 4$.
2. $p$ divides $n^2 - 2$ for some $n$ exactly when $p \equiv \pm 1 \pmod 8$.
3. $p$ divides $n^2 + n + 1$ for some $n$ exactly when $p = 3$ or $p \equiv 1 \pmod 3$.
:::

::: proof
Parts 1 and 2 restate @thm:qres-supplements: $p \mid n^2 - a$ for some $n$ exactly when $\left(\frac{a}{p}\right) \neq -1$. For part 3, $3 \mid 1^2 + 1 + 1$. For $p > 3$, $4(n^2 + n + 1) = (2n + 1)^2 + 3$, and $2n + 1$ runs through all classes modulo $p$ when $n$ does. So $p$ divides a value exactly when $\left(\frac{-3}{p}\right) = 1$. By the short form of the law, $\left(\frac{-3}{p}\right) = \left(\frac{p}{3}\right)$, which is 1 exactly when $p \equiv 1 \pmod 3$.
:::

So the numbers $n^2 + n + 1$, which are $3, 7, 13, 21, 31, 43, 57, 73, 91, \dots$, have only the prime factors 3 and the primes $\equiv 1 \pmod 3$: $21 = 3 \cdot 7$, $57 = 3 \cdot 19$, $91 = 7 \cdot 13$. Euclid's argument then gives infinitely many primes $\equiv 1 \pmod 3$: a prime factor of $(3P)^2 + 3P + 1$, with $P$ the product of known such primes, is a new one.

By @sec:rcp-statement, the same holds for every $x^2 - a$: whether $p \nmid 2a$ divides a value depends only on $p$ modulo $4|a|$. For a polynomial of degree 3 or more there is no such rule in general. For example, no congruence condition on $p$ decides whether $x^3 \equiv 2 \pmod p$ has three roots. Gauss found that for $p \equiv 1 \pmod 3$ this happens exactly when $p = a^2 + 27 b^2$. Questions of this kind lead to class field theory.

## Primes of the form x² + 3y²

Fermat claimed that the odd primes of the form $x^2 + y^2$ are those $\equiv 1 \pmod 4$, and Chapter 6 proves it. He made similar claims for $x^2 + 2y^2$ and $x^2 + 3y^2$. For the second, a prime $p$ is $x^2 + 3y^2$ exactly when $p = 3$ or $p \equiv 1 \pmod 3$. One half follows from the law.

Let $p = x^2 + 3y^2$ with $p \neq 3$. If $p \mid y$, then $p \mid x$, and $p^2$ divides $x^2 + 3y^2 = p$, which is false. So $y$ is a unit modulo $p$, and $(x y^{-1})^2 \equiv -3$. Hence $\left(\frac{-3}{p}\right) = 1$, and $p \equiv 1 \pmod 3$ by part 3 above. For the converse, a square root of $-3$ modulo $p$ and Thue's lemma give $x^2 + 3y^2 = p$ with the method of Chapter 6. For example, $7 = 2^2 + 3$, $13 = 1 + 3 \cdot 2^2$, $19 = 4^2 + 3$ and $31 = 2^2 + 3 \cdot 3^2$.

## Pépin's test

The Fermat numbers $F_m = 2^{2^m} + 1$ are $3, 5, 17, 257, 65537$ for $m = 0, \dots, 4$, all primes, and Fermat believed that all of them are prime. Euler found $F_5 = 641 \cdot 6700417$. Pépin gave a test with a single power in 1877 [@pepin1877].

Let $m \geq 1$ and suppose that $F = F_m$ is prime. Then $F \equiv 1 \pmod 4$, and $F \equiv 2 \pmod 3$, since $2^{2^m} = 4^{2^{m-1}} \equiv 1 \pmod 3$. By the law, $\left(\frac{3}{F}\right) = \left(\frac{F}{3}\right) = \left(\frac{2}{3}\right) = -1$, and Euler's criterion gives
$$
3^{(F-1)/2} \equiv -1 \pmod F.
$$
Chapter 11 proves the converse: if this congruence holds, then $F$ is prime. So one power, $2^m - 1$ squarings of 3 modulo $F$, decides whether $F_m$ is prime. Selfridge and Hurwitz used the test to show that $F_{14}$ is composite in the early 1960s, and a factor was found only in 2010. The test is still used for the Fermat numbers that have no known factor.

::: check chk:rcp-applications
1. Which odd primes below 40 divide some value of $n^2 + n + 1$?
2. Write 37 and 43 in the form $x^2 + 3y^2$.
3. Check Pépin's congruence for $F_1 = 5$ and $F_2 = 17$.
:::
