---
title: Asymptotics and algorithms
---

On the server where we tested the programs of this chapter, merge sort put a list of a million random numbers in order in less than half a second. Insertion sort needed almost seven minutes for the same list. The machine is the same, and both programs are short. The difference is in how the number of steps grows with the length of the list: like $n \log_2 n$ for merge sort and like $n^2$ for insertion sort. This chapter measures such growth. @fig:growth-curves shows the functions that occur most often.

::: figure fig:growth-curves {fig=d1-growth-curves width=1.0}
The functions $\log_2 n$, $n$, $n \log_2 n$, $n^2$ and $2^n$. (a) Linear scales, for $n$ up to 8; $2^n$ is still smaller than $n^2$ at $n = 3$. (b) A logarithmic vertical scale, for $n$ up to 40: each step of the scale multiplies by 1000. There $2^n$ is a straight line and leaves all the others behind.
:::

The first section fixes what a step of an algorithm is, and defines the running time as the largest number of steps on inputs of a given size. Binary search is the first example, with a loop invariant that proves it correct. Sections 2 and 3 give the language of growth. The notation $O$, $\Omega$ and $\Theta$ keeps the growth of a function and ignores constant factors, and a short list of rules does most of the work. Then we compare logarithms, powers, exponentials and factorials, and we bound the harmonic numbers of Chapter 15.

The last four sections apply this language to algorithms. Section 4 proves that insertion sort and merge sort are correct and counts their comparisons. Section 5 solves the recurrences of divide and conquer, as Chapter 6 announced, with the master theorem in a simple form. Section 6 finds shortest paths in a graph with weights by Dijkstra's algorithm. Section 7 proves that no sorting method that only compares elements can beat merge sort by more than a constant factor, and names the classes P and NP.

## Goals

After this chapter you can:

- count the steps of a simple algorithm in the worst case, and prove the algorithm correct with a loop invariant;
- prove statements with $O$, $\Omega$ and $\Theta$ from the definitions, with explicit constants, and with the rules for sums and products;
- order the usual functions by their growth, and bound the harmonic numbers by logarithms;
- prove insertion sort and merge sort correct and find their numbers of comparisons;
- solve divide and conquer recurrences with the master theorem;
- run Dijkstra's algorithm and prove it correct;
- prove the lower bound $\log_2 n!$ for sorting by comparisons, and say what P and NP are.

## Prerequisites

From F1 you need [[function|functions]], [[sequence|sequences]], [[proof-by-induction|induction]] and [[strong-induction|strong induction]] (@thm:strong-induction). From the earlier chapters you need [[permutation|permutations]] (Chapter 2), the binomial theorem (@prop:bin-expansion), the recurrence of merge sort from Chapter 6 (@ex:rec-merge). You also need [[graph-path|paths]] and [[graph-distance|distances]] in graphs and breadth-first search (@def:graph-distance, @alg:bfs), [[rooted-tree|rooted trees]] and binary trees (@prop:tree-binary-height), and [[indicator-variable|indicator variables]] with the linearity of expectation (@thm:linearity-expectation-finite). Section 3 uses the natural logarithm and one fact about limits from calculus; the text marks these places.
