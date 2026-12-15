---
title: Orders and primitive roots
---

Compute the powers of 2 modulo 11: $1, 2, 4, 8, 5, 10, 9, 7, 3, 6$, and then $2^{10} \equiv 1$ starts the list again. Each of the ten units modulo 11 appears once. Draw the units on a clock and join each power to the next, as in @fig:ord-opening. The path visits every unit and closes. The powers of 3 behave differently: $1, 3, 9, 5, 4$, and then $3^5 \equiv 1$. They visit only half of the units.

::: figure fig:ord-opening {fig=t1-ord-opening width=0.45}
The powers of 2 modulo 11. An arrow goes from each power $2^k$ to $2^{k+1}$. The path $1, 2, 4, 8, 5, 10, 9, 7, 3, 6$ passes through all ten units and returns to 1, so every unit is a power of 2.
:::

Euler's theorem says that $a^{\varphi(n)} \equiv 1 \pmod n$ for each unit $a$. This chapter asks for the least exponent that gives 1, the order of $a$. A unit whose order is as large as possible, $\varphi(n)$, is a primitive root, and 2 is one modulo 11. Then every unit is a power of it, and the exponent works like a logarithm. Products of units become sums of exponents, and a congruence $x^k \equiv a$ becomes a linear congruence.

The main theorem says which moduli have a primitive root: 2, 4, the powers of odd primes and their doubles. The proof for a prime uses Lagrange's bound on roots from Chapter 1. The chapter then turns to uses. Indices solve power congruences, the baby-step giant-step method computes them fast, and the Diffie-Hellman key exchange rests on the belief that they cannot be computed fast for large primes. Carmichael's function gives the best exponent for moduli with no primitive root. The period of the decimal of $1/p$ is the order of 10 modulo $p$, which leads to Artin's conjecture, still open after a century.

## Goals

After this chapter you can:

- compute the order of a unit, and use the fact that it divides every exponent that gives 1;
- count the units of each order modulo a prime, and prove that every prime has a primitive root;
- test whether a number is a primitive root, and find the least one with a program;
- decide which moduli have a primitive root, and describe the units modulo $2^k$;
- use indices to solve congruences $x^k \equiv a$ and $a^x \equiv b$, and decide which units are $k$-th powers;
- compute a discrete logarithm with about $2\sqrt{p}$ multiplications, and explain the Diffie-Hellman key exchange;
- compute Carmichael's function and the period of the decimal of $1/n$.

## Prerequisites

From Chapter 1 you need [[unit-mod-n|units modulo n]], [[reduced-residue-system|reduced residue systems]], [[lagrange-root-bound|Lagrange's theorem on polynomial congruences]], the Chinese remainder theorem as a map (@thm:zn-crt-map), linear congruences (@thm:zn-linear-congruence) and [[modular-exponentiation|repeated squaring]]. From F1, Chapter 9, you need [[euler-phi|Euler's phi function]] and [[euler-theorem|Euler's theorem]]. You also need the [[least-common-multiple|least common multiple]] (F1, Chapter 8) and the binomial theorem.
