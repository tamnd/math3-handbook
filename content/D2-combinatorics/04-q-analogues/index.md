---
title: q-analogues and the Gaussian binomial coefficients
---

There are six words of two zeros and two ones. @fig:qan-opening draws each word as a path of steps up and to the right, and colours the cells of the square above the path. The areas are $0, 1, 2, 2, 3, 4$. Put them into one polynomial, and you get $1 + q + 2q^2 + q^3 + q^4$. At $q = 1$ this is $6 = \binom{4}{2}$. The polynomial is a finer count than the number: it remembers the area of each path.

::: figure fig:qan-opening {fig=d2-qan-opening width=1.0}
The six lattice paths from the lower left to the upper right corner of a $2 \times 2$ square, sorted by the number of cells above them, which are coloured. Under each path is its word, with a step to the right for a 1 and a step up for a 0. The areas are $0, 1, 2, 2, 3, 4$.
:::

The same polynomial counts two more things. At $q = 2$ it gives $1 + 2 + 8 + 8 + 16 = 35$, and $35$ is the number of planes through the origin in the space of vectors of length 4 with entries 0 and 1, added modulo 2. At $q = 3$ it gives $130$, the number of such planes over the integers modulo 3. This chapter explains why one polynomial counts paths by area and subspaces of a space over a finite field.

The polynomials are the Gaussian binomial coefficients. Each is a $q$-analogue of a binomial coefficient: a polynomial in $q$ that becomes the binomial coefficient at $q = 1$. We build them from the $q$-integers $1 + q + \dots + q^{n-1}$ and the $q$-factorials, which Chapter 3 met as the polynomial of the inversions of permutations. They satisfy two rules of Pascal type, count partitions in a box, and expand a product in Cauchy's $q$-binomial theorem. Over the field $\mathbb{F}_p$ they count subspaces, and the $q$-factorial counts chains of subspaces. The last section collects these facts into a dictionary that turns statements about sets into statements about vector spaces.

## Goals

After this chapter you can:

- compute $q$-integers, $q$-factorials and Gaussian binomial coefficients, by their quotient and by the $q$-Pascal rules;
- count the inversions of words of zeros and ones, the partitions in a box and the lattice paths by area, with Gaussian binomial coefficients;
- prove the $q$-Vandermonde identity by cutting a path;
- count the ordered bases, the invertible matrices and the subspaces of each dimension of $\mathbb{F}_p^n$, and match the subspaces with partitions by the reduced echelon form;
- prove the $q$-binomial theorem in two ways, and derive Euler's two infinite products;
- count maximal chains of subspaces, and pass between statements about sets and about subspaces.

## Prerequisites

From F1 you need [[binomial-coefficient|binomial coefficients]] and [[pascal-triangle|Pascal's triangle]] (Chapter 7) and the [[hasse-diagram|Hasse diagram]] of a partial order (Chapter 6). From D1 you need [[lattice-path|lattice paths]] and [[vandermonde-identity|Vandermonde's identity]] (Chapter 3), [[integer-partition|integer partitions]] and [[formal-power-series|formal power series]] (Chapter 7), and [[conjugate-partition|conjugate partitions]] (Chapter 8). From A1 you need the [[reduced-echelon-form|reduced echelon form]] (Chapter 2), [[field|fields]] (Chapter 4) and [[basis|bases]] and [[dimension]] (Chapter 5). From Chapter 3 you need the [[inversion-of-permutation|inversions]] of a permutation and their generating polynomial.
