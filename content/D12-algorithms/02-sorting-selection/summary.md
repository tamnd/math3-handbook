---
title: Summary
---

- A sort is stable if equal keys keep their order, and in place if it needs only $O(1)$ extra words, or $O(\log n)$ for a stack (@def:srt-stable). Insertion sort makes $\operatorname{inv}(a)$ shifts, and a random permutation has $n(n-1)/4$ inversions on average (@prop:srt-insertion-inversions).
- A binary heap is an array in which each key is at least its children (@def:srt-heap). The bottom-up build makes at most $2(n - 1)$ comparisons (@prop:srt-build-heap), and heapsort runs in $O(n \log n)$ steps in place (@thm:srt-heapsort).
- Partition splits an array around a pivot (@lem:srt-partition). Randomized quicksort makes $2(n+1)H_n - 4n \le 2n \ln n$ comparisons on average for every input (@thm:srt-quicksort-expected), and $n(n-1)/2$ in the worst case.
- Each comparison sort makes at least $\log_2 n!$ comparisons on average (@thm:srt-average-lower-bound), and merging two lists of length $n$ needs $2n - 1$ (@prop:srt-merge-lower-bound).
- Counting sort and radix sort use the keys as indices and sort integers in linear time (@prop:srt-radix-correct). Bucket sort runs in linear expected time on uniform keys (@prop:srt-bucket-expected).
- The minimum and the maximum together need exactly $\lceil 3n/2 \rceil - 2$ comparisons (@prop:srt-min-max). Selection takes linear expected time with a random pivot (@thm:srt-randomized-select), and linear worst-case time with the median of medians (@thm:srt-linear-select).
