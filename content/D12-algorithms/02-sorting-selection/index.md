---
title: Sorting and selection
---

Sort a list of $n$ random numbers four times, with insertion sort, merge sort, heapsort and quicksort, and count the comparisons that each method makes. @fig:srt-opening shows the counts for $n$ up to 2000. Insertion sort makes about $n^2/4$ comparisons, so at $n = 2000$ it makes about a million. The other three methods stay close to the line $n \log_2 n$, which is about 22000 at $n = 2000$. Merge sort is the lowest of them. At $n = 2000$ quicksort makes about 28 percent more comparisons than merge sort, and heapsort makes almost twice as many.

::: figure fig:srt-opening {fig=d12-srt-opening width=0.85}
The mean number of comparisons of four sorting methods on 50 random lists of each length $n$, on logarithmic scales. Insertion sort follows $n^2/4$, a line of slope 2. Merge sort, heapsort and quicksort follow lines of slope 1 near $n \log_2 n$, which is drawn dashed.
:::

D1 proved that merge sort makes $O(n \log n)$ comparisons and that no method that only compares keys can make fewer in the worst case. This chapter continues from these two results. It proves that two more methods sort in $O(n \log n)$ steps. Heapsort needs no second array, and quicksort is fast on average and in practice. It proves that the lower bound holds on average too, and it shows how to beat it when the keys are small integers. The last section turns from sorting to selection: find the $k$-th smallest of $n$ keys, for example the median, without sorting them. A random pivot does it with $O(n)$ comparisons in expectation, and the median of medians does it with $O(n)$ comparisons in the worst case.

The chapter uses each kind of cost of Chapter 1. Heapsort and the median of medians are analysed in the worst case. Insertion sort and the decision trees are analysed on average over random inputs. Quicksort and quickselect are analysed in expectation over their own random choices.

## Goals

After this chapter you can:

- tell whether a sorting method is stable and whether it works in place, and count the inversions of a sequence;
- build a binary heap in an array in $O(n)$ steps, and sort with it in $O(n \log n)$ steps;
- partition an array around a pivot, prove quicksort correct, and compute its expected number of comparisons;
- prove that a comparison sort makes at least $\log_2 n!$ comparisons on average, and that merging two lists of $n$ keys needs $2n - 1$ comparisons;
- sort integers in linear time with counting sort and radix sort, and real numbers with bucket sort on average;
- find the minimum and the maximum together with $\lceil 3n/2 \rceil - 2$ comparisons, and the $k$-th smallest key in linear time, by random pivots or by the median of medians.

## Prerequisites

From D1, Chapter 16, you need [[running-time|running time]], [[big-o-notation|the O notation]], [[loop-invariant|loop invariants]], insertion sort and merge sort (@alg:insertion-sort, @alg:merge-sort), and the [[decision-tree|decision tree]] with the lower bound @thm:comparison-lower-bound. From D1, Chapter 15, you need [[indicator-variable|indicator variables]] and the linearity of expectation (@thm:linearity-expectation-finite). From D1, Chapter 11, you need [[rooted-tree|rooted trees]]. From Chapter 1 you need the word RAM (@def:amz-word-ram), worst-case and average-case cost (@def:amz-worst-case, @def:amz-average-case), and expected cost (@sec:amz-expected). The harmonic numbers $H_n = 1 + \frac12 + \dots + \frac1n$ and the bound $H_n = \ln n + O(1)$ (@prop:harmonic-log) appear in the analysis of quicksort.
