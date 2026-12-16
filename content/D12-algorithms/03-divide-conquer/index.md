---
title: Divide and conquer
---

Multiply two numbers of $n$ digits by splitting each into two halves. The school method needs four products of halves, and Karatsuba's method needs only three. @fig:dac-opening shows what the saving of one product does over many levels of calls. Each call on $n$ digits makes three calls on $n/2$ digits and does about $n$ further steps. The work of a level is $\frac32$ times the work of the level above, so the last level dominates. It has $3^k$ calls for $n = 2^k$, and $3^k = n^{\log_2 3} \approx n^{1.585}$.

::: figure fig:dac-opening {fig=d12-dac-opening width=0.9}
The recursion tree of $T(n) = 3T(n/2) + n$ with $T(1) = 1$. Each box holds the size of a call, and the column at the right gives the work of each level. The work grows by the factor $\frac32$ from each level to the next, and the $3^k = n^{\log_2 3}$ leaves dominate the sum $T(2^k) = 3^{k+1} - 2^{k+1}$.
:::

D1 met divide and conquer with merge sort and solved the recurrence $T(n) = aT(n/b) + cn^d$ by the master theorem. This chapter goes further in two directions. First it solves recurrences whose parts have different sizes, such as $T(n) = T(n/5) + T(7n/10) + n$ for the median of medians of Chapter 2. The Akra-Bazzi theorem gives the order of growth of all such recurrences with one integral. Then it multiplies fast. Karatsuba's method multiplies integers with $\Theta(n^{\log_2 3})$ digit products. The fast Fourier transform evaluates a polynomial at the $n$-th roots of unity in $O(n \log n)$ operations, and so it multiplies polynomials and integers in $O(n \log n)$ operations.

## Goals

After this chapter you can:

- draw the recursion tree of a recurrence, read its cost from the sums of its levels, and count inversions with merge sort;
- find the closest pair of $n$ points in the plane in $O(n \log n)$ steps, and prove the bound of seven points in the strip;
- solve recurrences with parts of different sizes by the Akra-Bazzi theorem, and prove it when the divisions are exact;
- multiply integers with Karatsuba's method, and count its digit products;
- multiply polynomials by their values, compute the fast Fourier transform and its inverse, and multiply exactly modulo the prime 998244353.

## Prerequisites

From D1, Chapter 16, you need [[running-time|running time]], [[big-theta-notation|the $\Theta$ notation]], merge sort (@alg:merge-sort) and the master theorem (@thm:master-theorem). From F1, Chapter 7, you need [[strong-induction|strong induction]]. From N1 you need the [[riemann-integral|Riemann integral]] and [[geometric-series|geometric series]]. From school you need complex numbers, the roots of unity and the primitive roots of unity of S23, Chapter 10, and polynomials. From Chapter 1 you need the word RAM (@def:amz-word-ram), and from Chapter 2 the inversions of a sequence (@def:srt-inversion) and the median of medians (@alg:srt-select).
