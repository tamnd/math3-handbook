---
title: Set partitions, integer partitions and Stirling numbers
---

Four friends, 1, 2, 3 and 4, go to a restaurant and sit at tables. Only who sits with whom matters, not which table, and each table in use has at least one of them. In how many ways can they sit? All four can share one table, or they can sit in two groups, as 13 and 24, or as 1 and 234. The figure lists all 15 ways, sorted by the number of groups: 1, 7, 6 and 1 of them.

::: figure fig:ptn-set-partitions {fig=d1-set-partitions width=0.95}
The 15 partitions of $\{1, 2, 3, 4\}$. In each square the points are 1 (top left), 2 (top right), 3 (bottom right) and 4 (bottom left). Points in one block are joined, and a block of three or four points is shaded. Row $k$ holds the partitions into $k$ blocks: there are 1, 7, 6 and 1 of them.
:::

Each way to sit is a partition of the set $\{1, 2, 3, 4\}$ into blocks, as in F1 Chapter 6. The number of partitions of an $n$-set into $k$ blocks is the Stirling number $S(n, k)$, which Chapter 5 found by inclusion and exclusion and Chapter 7 by a series. This chapter counts these partitions directly. A recurrence gives a table of the numbers with additions only, and the row sums are the Bell numbers. A permutation splits a set into cycles, and the count of permutations by their number of cycles gives the Stirling numbers of the first kind. The chapter then counts the partitions of an integer by the number of parts, and it turns a Ferrers diagram on its side. The last section fills the four cells of the twelvefold way of Chapter 2 that were still open.

## Goals

After this chapter you can:

- compute the Stirling numbers $S(n, k)$ of the second kind by their recurrence, and write a power $x^n$ as a sum of falling factorials;
- compute the Bell numbers by the Bell triangle and by a recurrence, and prove both rules;
- write a permutation as a product of cycles, prove that this form is unique, and count permutations by their number of cycles with the Stirling numbers of the first kind;
- count the partitions of an integer into $k$ parts by a recurrence, and use the conjugate of a partition to show that two counts are equal;
- solve each of the twelve problems of the twelvefold way;
- compute the Stirling and Bell numbers with big integers in Go.

## Prerequisites

You need the [[partition|partitions]] of a set and the [[equivalence-relation|equivalence relations]] of F1 Chapter 6 (@def:partition, @thm:equivalence-partition), and proofs by induction. From Chapter 2 you need the [[permutation|permutations]] in one-line notation (@def:permutation), the [[falling-factorial|falling factorials]] and the twelvefold way (@fig:twelvefold-way). Chapter 5 found a formula for $S(n, k)$ (@prop:ie-stirling-formula), and Chapter 7 defined the [[integer-partition|integer partitions]] with their Ferrers diagrams (@def:integer-partition). Two exercises use exponential generating functions or the series of $e$ from N1; you can skip them.
