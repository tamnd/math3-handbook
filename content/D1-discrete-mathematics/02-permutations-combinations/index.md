---
title: Permutations and combinations
---

Eight runners start a race, and medals go to the first three. How many results can the podium show? The gold medal has 8 possible winners, then the silver has 7, then the bronze has 6, so there are $8 \cdot 7 \cdot 6 = 336$ podiums. Now ask a second question: how many sets of three runners can stand on the podium, if we forget who won which medal? Each set of three appears in $3 \cdot 2 \cdot 1 = 6$ podiums, one for each order of its three runners, so there are $336 / 6 = 56$ sets. The first count is an arrangement, where order matters; the second is a selection, where it does not.

::: figure fig:permutations-tree {fig=d1-permutations-tree width=0.85}
The tree of the arrangements of the three letters $a$, $b$, $c$. The first letter has 3 options, the second 2 and the third 1, so the tree has $3 \cdot 2 \cdot 1 = 6$ leaves. Read from top to bottom, the leaves are in lexicographic order.
:::

This chapter counts arrangements and selections, with and without repetition. The product rule of Chapter 1 counts the arrangements, as in @fig:permutations-tree. Division by the number of orders turns arrangements into selections. Two more ideas complete the basic counts: stars and bars for selections with repetition, and multinomial coefficients for words with repeated letters. The chapter then counts seatings at a round table, where two seatings that differ by a rotation are the same, and it ends with a table of twelve basic counts that orders the whole subject.

## Goals

After this chapter you can:

- count the arrangements of $k$ objects out of $n$ with the falling factorial, and the permutations of $n$ objects with $n!$;
- count the $k$-subsets of an $n$-set, and prove the formula from the product rule;
- count the selections with repetition by stars and bars, and the solutions of $x_1 + \dots + x_m = k$ in nonnegative integers;
- count the words with given numbers of each letter by multinomial coefficients;
- count arrangements up to rotation when no arrangement is fixed by a rotation, and see why the division fails otherwise;
- place a counting problem in the table of balls and boxes, and list permutations and subsets with a program.

## Prerequisites

You need Chapter 1: the [[sum-rule|sum rule]], the [[product-rule|product rule]], [[word|words]], [[bijective-proof|bijective proofs]] and [[double-counting|double counting]]. From F1 you need [[bijective]] and [[injective]] functions and the factorial $n!$ of F1 Chapter 7, with $0! = 1$. F1 Chapter 7 also defines the binomial coefficients by Pascal's rule; this chapter meets them again as counts, and Chapter 3 compares the two views.
