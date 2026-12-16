---
title: Rings, ideals and homomorphisms
---

Write down the multiplication table of the clock with twelve hours, $\mathbb{Z}/12$, as in @fig:rng-opening. Some rows hold a $1$: the numbers $1$, $5$, $7$ and $11$ have an inverse. Other rows hold a $0$ away from the first column: $3 \cdot 4 = 0$ and $2 \cdot 6 = 0$, although no factor is $0$. Every nonzero row is of one kind or the other, and none is of both. The integers have no such products, and the rationals have inverses for all nonzero numbers. The clock sits between them.

::: figure fig:rng-opening {fig=a4-rng-opening width=0.75}
The multiplication table of $\mathbb{Z}/12$. The headings of the units $1, 5, 7, 11$ have one shade and the headings of the zero divisors $2, 3, 4, 6, 8, 9, 10$ another. A cell that holds $0$ is dark, and a cell that holds $1$ is ringed. Each ringed cell is in the row of a unit, and each nonzero row without a ringed cell has a dark cell away from the column of $0$.
:::

A ring is a set with an addition and a multiplication that obey the usual rules of arithmetic, except perhaps $ab = ba$ and the existence of inverses. The integers, the integers modulo $n$, the polynomials, the square matrices and the real functions are all rings. A3 studied one operation at a time. This volume studies two operations that are tied by the distributive law, and the tie gives new phenomena: zero divisors, units, and the ideals, which play the part that normal subgroups play for groups.

The chapter states the axioms and collects the examples. It then studies the special elements of a ring, the subrings, the maps that keep both operations, and the ideals. It ends with a first use of ideals: a commutative ring is a field exactly when it has no ideals but the two obvious ones.

## Goals

After this chapter you can:

- test whether a set with two operations is a ring, and derive rules such as $0a = 0$ and $(-a)b = -(ab)$ from the axioms;
- compute in $\mathbb{Z}/n$, in matrix rings, in polynomial rings, in $\mathbb{Z}[i]$ and in the quaternions;
- find the units, the zero divisors, the nilpotent elements and the idempotent elements of a ring such as $\mathbb{Z}/n$;
- test whether a subset is a subring or an ideal, and whether a map is a ring homomorphism;
- find the kernel and the image of a ring homomorphism;
- find the ideals of $\mathbb{Z}$ and of $\mathbb{Z}/n$, and form the sum, the product and the intersection of two ideals;
- decide when a ring is a field from its ideals.

## Prerequisites

From the companion volume on proofs you need [[equivalence-relation|equivalence relations]] (Chapter 6), [[divides|divisibility]], the [[greatest-common-divisor|greatest common divisor]] and the [[extended-euclidean-algorithm|extended Euclidean algorithm]] (Chapter 8), and [[residue-class|residue classes]] and [[congruence|congruences]] (Chapter 9). From A1 you need the [[matrix-product|product of matrices]] (Chapter 3), [[field|fields]] (Chapter 4) and the [[determinant]] (Chapter 7). From A3 you need [[group|groups]] and [[abelian-group|abelian groups]] (Chapter 1), [[subgroup|subgroups]] (Chapter 2), [[group-homomorphism|homomorphisms]] and their [[group-kernel|kernels]] (Chapter 3), and the [[class-equation|class equation]] (Chapter 4) for one exercise.
