---
title: "Chebyshev's bounds and Bertrand's postulate"
---

There are 168 primes below 1000, and 9592 below 100000. Euclid proved that the primes never end, but his proof gives no idea how many there are up to a given bound. @fig:cheb-opening plots the count $\pi(x)$ up to 1000. It grows a little more slowly than $x$, and it stays between $x/\log x$ and $1.26\, x/\log x$.

::: figure fig:cheb-opening {fig=t1-cheb-opening width=0.85}
The number $\pi(x)$ of primes up to $x$, for $x \leq 1000$. From $x = 17$ on, the staircase lies between $x/\log x$ (lower curve) and $1.26\, x/\log x$ (upper curve).
:::

This chapter proves that $\pi(x)$ is of the size $x/\log x$, up to constant factors. The tools are elementary: the exponent of a prime in $n!$, and the central binomial coefficient $\binom{2n}{n}$, which is close to $4^n$ and is built from primes up to $2n$. The same tools prove Bertrand's postulate, that there is always a prime between $n$ and $2n$. The chapter then shows that the sum of $1/p$ over the primes is not bounded, and finds infinitely many primes $\equiv 1 \pmod n$. It ends with the theorems of Dirichlet and of Hadamard and de la Vallée Poussin, whose proofs come in T3.

## Goals

After this chapter you can:

- compute $\pi(x)$, $\theta(x)$ and $\psi(x)$ for small $x$, and explain the guess $x/\log x$ of Gauss and Legendre;
- compute the exponent of a prime in $n!$ by Legendre's formula, and in a binomial coefficient by Kummer's theorem;
- bound $\binom{2n}{n}$ and the product of the primes up to $n$, and derive Chebyshev's bounds for $\pi(x)$;
- prove Bertrand's postulate by Erdős's method;
- prove that $\sum 1/p$ diverges, and that there are infinitely many primes $\equiv 1 \pmod n$;
- state Dirichlet's theorem and the prime number theorem.

## Prerequisites

From F1 you need Euclid's theorem on the primes (@thm:infinitely-many-primes), the [[binomial-coefficient|binomial coefficients]] and the binomial theorem (@thm:binomial-theorem), and the [[sieve-of-eratosthenes|sieve of Eratosthenes]]. From this volume you need the order of a unit (@def:ord-order, @prop:ord-divides), the primes $\equiv 1 \pmod 4$ of @prop:qres-primes-4k1, and from Chapter 5 the von Mangoldt function $\Lambda$, Möbius inversion and the harmonic sum (@lem:arf-harmonic). The logarithm is the natural logarithm throughout.
