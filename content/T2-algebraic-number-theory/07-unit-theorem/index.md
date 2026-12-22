---
title: Dirichlet's unit theorem
---

How many invertible elements does a ring of integers have? In $\mathbb{Z}[\sqrt{-5}]$ there are two, $1$ and $-1$. In $\mathbb{Z}[\sqrt2]$ there are infinitely many. The upper part of @fig:unth-opening shows some of them, and no simple pattern of distances is visible. But the logarithms of their absolute values, in the lower part, are evenly spaced points on a line. So one unit, $1 + \sqrt2$, gives all of them.

::: figure fig:unth-opening {fig=t2-unth-opening width=0.85}
Above, the positive units $u = (1 + \sqrt2)^k$ of $\mathbb{Z}[\sqrt2]$ for $-3 \leq k \leq 3$ as the points $(u, u')$ of the plane, where $u'$ is the conjugate of $u$. They lie on the hyperbolas $xy = 1$ and $xy = -1$. Below, the numbers $\log\lvert u\rvert$. They are the multiples of $\log(1 + \sqrt2) = 0.881\ldots$.
:::

This chapter proves that the picture is the same in every number field. The logarithms of the absolute values at the embeddings of $K$ turn the units into a lattice. The line of the figure becomes a space of dimension $r = r_1 + r_2 - 1$, so $r$ units together with the roots of unity give all units. The proof is an application of Minkowski's theorem to long and thin boxes. Then we learn to find such units and to prove that a found unit is not a power of a smaller one. The volume of a cell of the lattice, up to a constant factor, is the regulator. At the end we allow denominators from a finite set of primes, and we solve equations: $x + y = 1$ in such numbers, and $\operatorname{N}(\alpha) = m$ in a ring of integers.

## Goals

After this chapter you can:

- find the unit rank of a number field from its signature;
- explain why the logarithms of the units form a lattice, and where Minkowski's theorem enters;
- compute a regulator, and use it to compare two systems of units;
- find a unit from two generators of one ideal, and prove that it is fundamental in a cubic field with one real embedding;
- compare the units of a CM field with the units of its real subfield;
- describe the $S$-units, and find all solutions of $x + y = 1$ for a small set $S$;
- write the solutions of a norm equation as finitely many classes.

## Prerequisites

From this volume you need the [[signature-number-field|signature]] (Chapter 1) and the theorem of Kronecker on [[algebraic-integer|algebraic integers]] whose conjugates lie in the unit disc (Chapter 1). You also need the discriminant of a power basis (Chapter 2), the [[norm-of-ideal|norm of an ideal]] (Chapter 3), and [[euclidean-lattice|lattices]] with the box of given bounds (Chapter 5). The part on $S$-units uses that the class group is finite (Chapter 6). From A3 you need [[free-abelian-group|free abelian groups]] and their rank (Chapter 8). From T1 you need Pell's equation (Chapter 8), which is the first case of the theory.

In this chapter $K$ is a number field of degree $n$ and signature $(r_1, r_2)$, and $r = r_1 + r_2 - 1$. A *unit of $K$* means a unit of $\mathcal{O}_K$.
