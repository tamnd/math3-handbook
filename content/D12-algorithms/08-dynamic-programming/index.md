---
title: Dynamic programming
---

The Fibonacci numbers satisfy $F_n = F_{n-1} + F_{n-2}$. A program that computes $F_6$ by this rule, with a call for each term, makes 25 calls. @fig:dyp-opening shows them as a tree. Only seven different questions occur in the tree, $F_0, \dots, F_6$, and the program answers $F_2$ five times and $F_1$ eight times. For $F_{50}$ it makes more than $4 \cdot 10^{10}$ calls, but there are only 51 questions. A table of the 51 answers, filled from $F_0$ up, needs 49 additions.

::: figure fig:dyp-opening {fig=d12-dyp-opening width=0.95}
Left: the 25 calls of the recursion for $F_6$, each labelled by its argument. The five calls for $F_2$ are in the accent colour. Right: the seven subproblems $F_0, \dots, F_6$, with an arc from $F_k$ to the two subproblems $F_{k-1}$ and $F_{k-2}$ that it uses.
:::

This is the idea of dynamic programming. Write the answer to a problem in terms of answers to smaller problems of the same kind. If the smaller problems overlap, solve each one once and store its answer in a table. The work is to find the right subproblems: few enough to fit in a table, and rich enough that each answer follows from a few earlier ones. Once the recurrence is right, the algorithm is a loop over the table, and its proof is an induction over the same order.

The chapter begins with the method and its cost. Then it solves a series of problems, each with a new kind of subproblem. These are the prefixes of a list of intervals, pairs of prefixes of two words, and prefixes of a list of items with a capacity. Then come intervals of a sequence, subtrees of a tree and subsets of a set of cities. It ends with the shortest paths of Chapter 6 read as dynamic programs, with a problem where the method fails, and with Fibonacci numbers, binomial coefficients and subsequences in Lean.

The Go package `examples/D12/dynprog` holds all algorithms of the chapter, with tests against brute force on small inputs.

## Goals

After this chapter you can:

- find the subproblems of a problem, write the recurrence, and fill the table top down with memoization or bottom up in an order of the subproblem graph;
- bound the cost of a dynamic program by the sum over the subproblems of the work for each, and recover a solution from the table;
- solve weighted interval scheduling, the longest increasing and longest common subsequences, the edit distance and the alignment of two words;
- solve the 0-1 knapsack and subset sum in pseudo-polynomial time, and explain why this is not polynomial time;
- find the best order of a chain of matrix products and an optimal binary search tree, a largest independent set of a tree, and a shortest tour of $n$ cities in $O(2^n n^2)$ steps;
- read the algorithms of Bellman-Ford and Floyd-Warshall as dynamic programs, and state the principle of optimality and a problem where it fails.

## Prerequisites

From D1 you need recurrences, the [[catalan-number|Catalan numbers]] (@def:catalan-number, @thm:catalan-formula), patience sorting for the [[longest-increasing-subsequence|longest increasing subsequence]] (@alg:patience-sorting, @prop:patience-sorting), [[independent-set|independent sets]] (@def:col-clique-independent) and [[hamiltonian-cycle|Hamiltonian cycles]] (@def:hamiltonian-cycle). From F1 you need the [[fibonacci-number|Fibonacci numbers]] (@def:fibonacci) and the binomial coefficients (@def:binomial-coefficient). From this volume you need the word RAM (@def:amz-word-ram), binary search trees (@def:dst-bst), topological order (@def:gra-topological, @alg:gra-dag-paths) and the algorithms of Bellman-Ford and Floyd-Warshall (@alg:gra-bellman-ford, @alg:gra-floyd-warshall).
