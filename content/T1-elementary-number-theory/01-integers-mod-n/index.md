---
title: "The ring $\\mathbb{Z}/n\\mathbb{Z}$ and its group of units"
---

Write the products of the numbers $0, 1, \dots, 11$ modulo 12 in a table, as in @fig:zn-opening. Four rows, those of 1, 5, 7 and 11, hold every residue once, so each of these numbers has an inverse modulo 12. The other rows repeat values and reach 0 at places other than the first column: $3 \cdot 4 = 12 \equiv 0$, although neither factor is 0. So the residues modulo 12 split into two kinds. Some can be cancelled from both sides of a congruence and some cannot.

::: figure fig:zn-opening {fig=t1-zn-opening width=0.85}
The products modulo 12. The cell in the row $a$ and the column $b$ holds $ab \bmod 12$. The rows of the units 1, 5, 7 and 11 (blue) hold each residue once. In the other nonzero rows, an orange cell holds a product 0 of two nonzero factors.
:::

F1 met congruences, inverses modulo $n$, the theorems of Fermat and Euler, and the Chinese remainder theorem. This chapter puts these facts together into one object, the set $\mathbb{Z}/n\mathbb{Z}$ of the residue classes with their sum and product, and asks the next questions. Which linear congruences can we solve, and how many solutions do they have? How many roots can a polynomial have modulo $n$? How do the roots modulo a prime $p$ give the roots modulo $p^2$, $p^3$ and so on? And how fast can a computer do all this, when $n$ has hundreds of digits?

The answers are the tools of the whole book. The Chinese remainder theorem, read as a map, splits each question modulo $n$ into questions modulo prime powers. Lagrange's theorem bounds the number of roots modulo a prime, and it gives Wilson's theorem. Hensel lifting climbs from a prime to its powers. The Go package of the chapter, `modarith`, does the computations, and Chapters 2, 3, 4, 11 and 12 import it.

## Goals

After this chapter you can:

- compute in $\mathbb{Z}/n\mathbb{Z}$, and tell the units from the zero divisors by a greatest common divisor;
- decide whether a linear congruence $ax \equiv b \pmod{n}$ has solutions, and find all of them;
- solve a system of congruences, also when the moduli are not coprime;
- use the Chinese remainder theorem to count the solutions of a congruence modulo $n$ from the counts modulo prime powers;
- bound the number of roots of a polynomial modulo a prime, and prove Wilson's theorem and its converse;
- lift a root modulo $p$ to a root modulo $p^k$;
- compute powers, inverses and solutions of systems with few operations, and count the operations.

## Prerequisites

From Chapter 8 of F1 you need [[divides|divisibility]] and the [[remainder]], the [[greatest-common-divisor|greatest common divisor]], [[bezout-identity|Bézout's identity]] and the [[extended-euclidean-algorithm|extended Euclidean algorithm]]. From Chapter 9 you need the [[prime|primes]] and [[euclid-lemma|Euclid's lemma]], [[congruence|congruences]] and [[residue-class|residue classes]], and [[modular-inverse|inverses modulo n]]. You also need [[fermat-little-theorem|Fermat's little theorem]], [[euler-phi|Euler's phi function]], [[euler-theorem|Euler's theorem]] and the [[chinese-remainder-theorem|Chinese remainder theorem]] from that chapter. @sec:zn-residues uses [[quotient-set|quotient sets]] (F1, Chapter 6). @sec:zn-lagrange and @sec:zn-hensel use polynomials with integer coefficients and their long division by $x - a$, as taught in school.
