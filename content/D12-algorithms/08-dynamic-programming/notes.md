---
title: Notes
---

## History

R. Bellman developed dynamic programming at the RAND Corporation in the early 1950s. His survey of 1954 sets out the theory of multistage decision processes and their functional equations [@bellman1954], and his book of 1957 states the principle of optimality [@bellman1957]. In 1958 he applied the same functional equation to the shortest routes in a network [@bellman1958]. In 1962 he and, independently, M. Held and R. M. Karp gave the table over subsets for the travelling salesman problem [@bellman1962; @held1962].

V. I. Levenshtein defined the distance of insertions, deletions and reversals of symbols in 1965, for codes that correct such errors [@levenshtein1966]. S. B. Needleman and C. D. Wunsch aligned the amino acid sequences of two proteins by a table over their prefixes in 1970 [@needleman1970]. R. A. Wagner and M. J. Fischer gave the edit distance table and its proof by traces in 1974 [@wagner1974], and D. S. Hirschberg reduced the space for the longest common subsequence to linear in 1975 [@hirschberg1975]. D. E. Knuth found the table for optimal binary search trees and the monotone roots that cut it to $O(n^2)$ steps in 1971 [@knuth1971].

## Where it goes

Chapter 9 finds maximum flows, where the augmenting paths come from a search and not from a table. Chapter 10 matches strings, and its automata are tables over prefixes, as in @sec:dyp-sequences. Chapter 12 proves that subset sum, the knapsack problem and the travelling salesman problem are NP-complete or NP-hard, so that the pseudo-polynomial and exponential tables of this chapter are the expected form. Chapter 6 treats shortest paths in more depth, and D15 Randomized Algorithms, C7 Combinatorial Optimization and D25 treat approximate solutions of the knapsack problem and the travelling salesman problem. N3 studies the edit distance as one example of a metric.

## Other books

J. Kleinberg and É. Tardos [@kleinberg2006, Chapter 6] build dynamic programming from weighted interval scheduling, and treat segmented least squares, knapsack, sequence alignment with Hirschberg's method, and Bellman-Ford. T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein [@cormen2022, Chapter 14] treat rod cutting, matrix chains, the longest common subsequence and optimal binary search trees, with a general discussion of optimal substructure.
