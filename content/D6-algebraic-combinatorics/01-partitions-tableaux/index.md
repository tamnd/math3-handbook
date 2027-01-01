---
title: Partitions, tableaux and the hook length formula
---

A tableau is a small table of numbers with an order in its rows and in its columns. Tableaux count orders of votes, paths, characters and, in the later chapters, products of polynomials. This chapter studies them by counting only. It ends in a new proof of the hook length formula: a bijection takes apart a table along paths, and the lengths of the paths are the hook lengths.

::: figure fig:ptab-ballots {fig=d6-ptab-ballots width=0.8}
The votes A, B, A, C, A, B are counted one by one. The three lines show how many votes A, B and C have after each step. The line of A never falls below the line of B, and the line of B never falls below the line of C.
:::

## Goals

After this chapter you can:

- change between ballot sequences, paths in Young's lattice and standard tableaux, and give the lengths of all saturated chains;
- work with skew tableaux and their weights, and prove with the involution of Bender and Knuth that the count for a weight does not depend on its order;
- derive $\sum (f^\lambda)^2 = n!$ and the number of involutions in $S_n$ from the relation $DU - UD = 1$;
- carry out the bijection of Hillman and Grassl in both directions, and prove the hook length formula with it;
- say why skew shapes have no product formula, and use Naruse's formula in its place.

## Prerequisites

You need [[integer-partition|integer partitions]] and their conjugates from D1 (@def:integer-partition, @def:conjugate-partition). From D2 you need [[lattice-order|lattices]] (@def:mob-lattice), [[involution|involutions]] and [[ordinary-generating-function|generating functions]]. From A8 you need [[young-diagram|Young diagrams]] and [[standard-young-tableau|standard Young tableaux]] (@def:symr-young-diagram, @def:ytab-standard). The hook length formula has a proof in A8 by a random walk (@thm:ytab-hook-length). You do not need that proof, and no character of a group occurs in the proofs of this chapter.
