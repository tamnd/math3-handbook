---
title: "Permutation statistics: inversions, descents and the Eulerian numbers"
---

@fig:pst-opening sorts the 24 permutations of $[4]$ by their number of inversions, the pairs of entries in the wrong order. The rows have the sizes $1, 3, 5, 6, 5, 3, 1$, the coefficients of $(1 + q)(1 + q + q^2)(1 + q + q^2 + q^3)$. Why does a product appear? And why does the sum of the places of the descents give the same rows? This chapter answers both questions, first with polynomials and then with bijections.

::: figure fig:pst-opening {fig=d2-pst-opening width=1.0}
The 24 permutations of $[4]$ in rows by their number of inversions, from 0 at the top to 6 at the bottom. A line joins two permutations when an exchange of two neighbours in increasing order turns one into the other. The colour and the dash of the line give the place of the exchange, and each exchange adds one inversion.
:::

A permutation statistic is a number attached to each permutation, such as the number of cycles, of inversions or of descents. Its distribution is a row of counts, and its generating polynomial holds the row. The chapter proves that the inversions and the major index have the same polynomial, and that the descents and the excedances have the same polynomial, the Eulerian polynomial. The Eulerian numbers lead to Worpitzky's identity and to Euler's series of the powers. The last section turns to patterns: the permutations that avoid a pattern of length 3 are counted by the Catalan numbers, and the avoiders of $231$ are the permutations that one stack can sort.

## Goals

After this chapter you can:

- compute the inversions, descents, major index, excedances and records of a permutation, and their generating polynomials on $S_n$;
- pass between a permutation and its Lehmer code, and prove the product formula for the inversion polynomial;
- prove MacMahon's theorem by insertion, and run Foata's bijection and its inverse;
- compute the Eulerian numbers by their recurrence, and prove Worpitzky's identity and Euler's series;
- run the fundamental bijection, and use it to show that cycles and records, and excedances and descents, are equidistributed;
- count the avoiders of the patterns of length 3, and decide by a stack or by the pattern $231$ whether a permutation is stack-sortable.

## Prerequisites

From D1 you need [[permutation|permutations]] (Chapter 2), the [[catalan-number|Catalan numbers]] (Chapter 7), and the [[cycle-decomposition|cycles]] of a permutation with the [[stirling-first-kind|Stirling numbers of the first kind]] (Chapter 8). From A1 you need the [[permutation-sign|sign of a permutation]] (Chapter 7). From Chapter 1 you need [[dyck-path|Dyck paths]].
