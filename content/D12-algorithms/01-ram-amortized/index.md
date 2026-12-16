---
title: The RAM model, invariants and amortized analysis
---

A program keeps a list of numbers in a block of memory. When the block is full and a new number arrives, the program asks for a block twice as large and copies every number into it. @fig:amz-opening shows the cost of 64 appends to such a list. Most appends cost one step, but the appends 2, 3, 5, 9, 17 and 33 copy the whole list, and the last of them costs 33 steps. Even so, the mean cost of the first $i$ appends never reaches 3.

::: figure fig:amz-opening {fig=d12-amz-opening width=0.95}
The cost of each of 64 appends to an array that doubles its block when it is full (above), and the mean cost of the first $i$ appends (below). An append that finds the block full copies all the items. The mean stays under the dashed line at 3.
:::

A bound for one append is useless here: in the worst case an append copies the whole list. A bound for a sequence of appends is what the program needs, and that bound is a constant for each append. This chapter makes such statements exact. It fixes the model of computation, the word RAM, in which a step has a definite meaning. It proves algorithms correct with invariants and proves that they stop with variants. Then it measures costs in four ways: in the worst case, on average over random inputs, in expectation over random choices, and amortized over a sequence of operations.

The four kinds of cost are the tools of the whole book. The amortized bounds of this chapter return for heaps and hash tables in Chapter 4 and for union-find in Chapter 5, and the expected costs return for quicksort in Chapter 2. The Go package `amortized` contains the algorithms of the chapter, and each of them counts its steps.

## Goals

After this chapter you can:

- state the word RAM and count the steps of an algorithm in it;
- prove a loop correct with an invariant, and prove that it stops with a variant;
- give the worst-case and the average-case cost of an algorithm, and bound sums by integrals;
- prove amortized bounds by aggregate analysis, by the accounting method and by the potential method;
- analyse a dynamic array that grows and shrinks, a binary counter and a queue made of two stacks;
- compute expected costs with indicator variables, as for the records of a random permutation.

## Prerequisites

From Chapter 16 of D1 you need the [[running-time|running time]], [[loop-invariant|loop invariants]] and binary search (@alg:binary-search), [[big-o-notation|big O]], [[big-omega-notation|big Omega]] and [[big-theta-notation|big Theta]], and the harmonic numbers (@prop:harmonic-log). @sec:amz-expected uses [[indicator-variable|indicator variables]] and [[expectation-finite|expectation]] from Chapter 15 of D1, as in Chapters 4 and 5 of P1. @sec:amz-invariants uses [[strong-induction|strong induction]] and the [[euclidean-algorithm|Euclidean algorithm]] from Chapters 7 and 8 of F1.
