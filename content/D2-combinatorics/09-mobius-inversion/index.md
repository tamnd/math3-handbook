---
title: Posets, incidence algebras and Möbius inversion
---

The set partitions of $\{1, 2, 3, 4\}$ form a poset, with one partition below another when each of its blocks lies inside a block of the other. @fig:mob-opening draws its Hasse diagram, and puts a number on each partition. The number at the bottom is 1, and each other number is minus the sum of the numbers below it. The number at the top is $-6 = -3!$.

::: figure fig:mob-opening {fig=d2-mob-opening width=1.0}
The 15 set partitions of $\{1, 2, 3, 4\}$, ordered by refinement, with the partition into singletons at the bottom. The coloured disc under each partition $\sigma$ holds the value $\mu(\hat{0}, \sigma)$, and each disc colour stands for one value. Each value is minus the sum of the values below it. The value at the top is $-6$.
:::

These numbers are the values of the Möbius function of the poset. Every finite poset has one, and it turns sums over the elements below a point into the values at the point, and back. Inclusion-exclusion of D1 is the case of the subsets of a set. The inversion of the divisor sums of number theory is the case of the divisors of a number, with the classical Möbius function $\mu(n)$. The binomial inversion of Chapter 1 is a third case.

The chapter builds the frame for all of these. A function of two variables on the intervals of a poset is an upper triangular matrix, and the convolution of two such functions is the product of the matrices. The zeta function is the matrix of ones, and the Möbius function is its inverse. Then we compute the Möbius functions of four lattices: the subsets, the divisors, the subspaces of $\mathbb{F}_p^n$ and the set partitions. The last one counts the connected graphs again, and gives the exponential formula of Chapter 8 from a different side. P. Hall's theorem writes $\mu$ as an alternating count of chains. The chapter ends with the necklaces that are not periodic, the Lyndon words and the irreducible polynomials over $\mathbb{F}_p$, which all have the same count.

## Goals

After this chapter you can:

- work with chains, antichains, intervals, ranks and products of posets, and with the four lattices of the chapter;
- compute in the incidence algebra of a poset, and count elements and chains of an interval with the powers of $\zeta$;
- compute a Möbius function by its recursion, by the product theorem and by Hall's theorem;
- invert a sum over the elements below or above a point, and get inclusion-exclusion and the inversion of divisor sums as cases;
- compute the Möbius functions of the subspace lattice and the partition lattice by counting maps, and count the connected graphs with them;
- count the Lyndon words, the primitive necklaces and the irreducible polynomials over $\mathbb{F}_p$.

## Prerequisites

From F1 you need [[partial-order|partial orders]], [[hasse-diagram|Hasse diagrams]] and [[least-upper-bound|least upper bounds]] (Chapter 6), and [[euler-phi|Euler's function]]. From D1 you need [[inclusion-exclusion]] (Chapter 5), the [[partition|set partitions]] and the [[stirling-first-kind|Stirling numbers of the first kind]] (Chapter 8). From A1 you need [[subspace|subspaces]], [[basis|bases]] and [[linear-map|linear maps]]. From this book you need the Gaussian binomials and the [[q-binomial-theorem|q-binomial theorem]] of Chapter 4, the necklaces of Chapter 7 and the connected graphs of Chapter 8.
