---
title: Exercises
---

::: exercise exr:srt-heapsort-hand {level=1}
Run heapsort (@alg:srt-heapsort) on $6, 14, 3, 25, 9, 18, 21, 7, 2$. Write the heap after the build and the array after each removal of the maximum, and count the comparisons.
:::

::: exercise exr:srt-partition-hand {level=1}
Partition $7, 15, 4, 11, 2, 13, 9, 10$ with @alg:srt-partition, and then finish quicksort with the last key as the pivot of each part. Count the comparisons.
:::

::: exercise exr:srt-count-inversions {level=1}
List the inversions of $4, 7, 2, 9, 1, 5$, and check that insertion sort makes this number of shifts. Then show that a permutation and its inverse have the same number of inversions.
:::

::: exercise exr:srt-stability {level=1}
Which of insertion sort, merge sort, heapsort, quicksort and counting sort are stable? For each unstable one, give an input with two equal keys whose order it changes.
:::

::: exercise exr:srt-inversions-repeated {level=2}
Let $a_1, \dots, a_n$ be independent and uniform on $\{1, \dots, k\}$. Show that $\mathbb{E}[\operatorname{inv}(a)] = n(n-1)(k-1)/(4k)$.
:::

::: exercise exr:srt-heap-size {level=2}
Show that a heap of height $h$ has between $2^h$ and $2^{h+1} - 1$ keys, so a heap of $n$ keys has height $\lfloor \log_2 n \rfloor$.
:::

::: exercise exr:srt-sorted-input {level=2}
1. Show that quicksort with the last key as the pivot makes $n(n-1)/2$ comparisons on a sorted input.
2. Show that randomized quicksort makes $n(n-1)/2$ comparisons when all keys are equal. How does a three-way partition repair this?
3. Show that on distinct keys, the mean of randomized quicksort does not depend on the input.
:::

::: exercise exr:srt-min-max {level=2}
Show that the pair method of @prop:srt-min-max makes exactly $\lceil 3n/2 \rceil - 2$ comparisons for each $n \ge 2$.
:::

::: exercise exr:srt-groups {level=2}
Redo the proof of @thm:srt-linear-select with groups of three and with groups of seven. Show that the induction fails for groups of three and works for groups of seven.
:::

::: exercise exr:srt-quicksort-recurrence {level=3}
Let $C(n)$ be the mean number of comparisons of randomized quicksort on $n$ distinct keys. Show that $C(n) = n - 1 + \frac2n \sum_{k=0}^{n-1} C(k)$. Solve the recurrence, and so prove @thm:srt-quicksort-expected again. (Subtract the equations for $n$ and $n - 1$, after a multiplication by $n$ and $n - 1$.)
:::

::: exercise exr:srt-randomized-lower {level=3}
A randomized comparison sort uses random bits to choose its comparisons. Show that for some input of $n$ distinct keys, its expected number of comparisons is at least $\log_2 n!$. (Fix the random bits and use @thm:srt-average-lower-bound.)
:::

::: exercise exr:srt-merge-unequal {level=3}
Show that each comparison method that merges sorted lists of lengths $m$ and $n$ makes at least $\lceil \log_2 \binom{m+n}{m} \rceil$ comparisons in the worst case. Show that binary search meets this bound for $m = 1$. Compare the bound with @prop:srt-merge-lower-bound for $m = n$.
:::

::: exercise exr:srt-quickselect-4n {level=3}
Let $T(n)$ be the largest mean number of comparisons of @alg:srt-randomized-select on $n$ keys, over all inputs and ranks. Show that $T(n) \le n - 1 + \frac2n \sum_{k = \lfloor n/2 \rfloor}^{n-1} T(k)$, and deduce $T(n) \le 4n$ by induction.
:::

::: exercise exr:srt-k-way-merge {level=3}
Give an algorithm that merges $k$ sorted lists with $n$ keys in total in $O(n \log k)$ steps, with a heap of $k$ keys. Use it to show that merge sort with $k$ parts in each step still makes $O(n \log n)$ comparisons.
:::

::: exercise exr:srt-find {level=4 source=hoare1961}
Hoare's Algorithm 65 Find [@hoare1961] partitions with two indices that move toward each other, and it keeps only the part that holds the wanted rank. Write it in Go, state the invariants of its loops, and compare its number of comparisons with @alg:srt-randomized-select on random inputs.
:::

::: exercise exr:srt-group-size {level=4 source=blum1973}
For $\alpha + \beta < 1$, show that $T(n) = an/(1 - \alpha - \beta)$ solves $T(n) = T(\alpha n) + T(\beta n) + an$. Use groups of size $g = 2r + 1$, sort them by insertion sort and ignore rounding. Find the constant of the linear bound for each $g$ and the best $g$. Then compare with the bound $5.4305n$ of [@blum1973].
:::

::: exercise exr:srt-floyd-heights {level=4 source=floyd1964}
Floyd's Treesort 3 [@floyd1964] builds a heap as in @prop:srt-build-heap. Show that the heights of the nodes of a heap of $n$ keys add up to $n - \nu(n)$, where $\nu(n)$ is the number of ones in the binary form of $n$. So the build makes at most $2(n - \nu(n))$ comparisons.
:::

::: exercise exr:srt-quicksort-exact {level=2 compute=true}
Compute the exact mean $C(n)$ for $n \le 20$ with the recurrence of @exr:srt-quicksort-recurrence and exact fractions, and compare it with $2(n+1)H_n - 4n$. Then measure the mean of `Quicksort` of examples/D12/sorting over 1000 runs for $n = 20$.
:::
