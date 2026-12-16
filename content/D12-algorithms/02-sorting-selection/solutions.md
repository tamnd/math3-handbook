---
title: Solutions
---

## Check yourself

::: answer chk:srt-problem
1. There are 8 inversions: $(3, 1)$ twice, $(3, 2)$, $(4, 1)$, $(4, 2)$, $(5, 2)$, $(9, 2)$ and $(9, 6)$. The two keys 1 form no inversion, since they are equal.
2. A stable sort gives $(1, b), (1, d), (2, a), (2, c)$. An unstable sort may also put $(1, d)$ before $(1, b)$ or $(2, c)$ before $(2, a)$, so all four orders with the keys $1, 1, 2, 2$ are possible.
3. Exactly $\binom{n}{2} = n(n-1)/2$. Each pair of positions is in the wrong order in exactly one of the two sequences.
:::

::: answer chk:srt-heapsort
1. Yes. The parents are positions 0 to 3, and $9 \ge 7, 8$, $7 \ge 3, 7$, $8 \ge 8, 1$ and $3 \ge 2$. Equal keys do not break the rule.
2. The sift-down at position 2 swaps 4 and 8, with 1 comparison. The sift-down at position 1 makes 2 comparisons and no swap. The sift-down at the root swaps 2 with 9 and then with 7, with 4 comparisons. The heap is $9, 7, 8, 2, 5, 4$, after 7 comparisons.
3. Only at a leaf, that is, at a position $i \ge \lfloor n/2 \rfloor$. A key with a child is larger than that child.
:::

::: answer chk:srt-quicksort
1. The keys at most 5 are moved to the front in their order: $4, 1, 3, 2, 5, 7, 6, 8$, with $q = 4$.
2. For $n = 2$: $2 \cdot 3 \cdot \frac32 - 8 = 1$, and one comparison is always made. For $n = 3$: $2 \cdot 4 \cdot \frac{11}{6} - 12 = \frac83$. The first partition makes 2 comparisons. With probability $\frac23$ the pivot is the smallest or the largest key, and one more comparison follows. So the mean is $2 + \frac23 = \frac83$.
3. $2/n$, by the formula $2/(j - i + 1)$ with $i = 1$ and $j = n$. They are compared only if one of them is the first pivot among all $n$ keys.
:::

::: answer chk:srt-lower-bound
1. $6! = 720$ and $2^9 = 512 < 720 \le 1024 = 2^{10}$, so the answer is 10. $7! = 5040$ and $2^{12} = 4096 < 5040 \le 8192$, so the answer is 13.
2. The depths $2, 2, 2, 3, 3$ give 12, and no tree with 5 leaves does better. This is more than $5 \log_2 5 \approx 11.61$, since 5 is not a power of 2.
3. The adversary answers as if $a_1 < b_1 < a_2 < b_2$. So the method must compare $a_1$ with $b_1$, $b_1$ with $a_2$, and $a_2$ with $b_2$, which makes $2n - 1 = 3$ comparisons.
:::

::: answer chk:srt-linear
1. The counts of the keys 0, 1, 2 and 3 are 2, 1, 3 and 1. After line 3, $c_0, \dots, c_4 = 0, 2, 3, 6, 7$. The output is $0, 0, 1, 2, 2, 2, 3$.
2. After the pass on the last digit: $40, 12, 42, 47, 17$. After the pass on the first digit: $12, 17, 40, 42, 47$.
3. Take 12 and 11. The first pass gives $11, 12$. Both keys have the first digit 1, and an unstable second pass may return $12, 11$.
:::

::: answer chk:srt-selection
1. It compares $3 : 8$, then $1 : 9$, $1 : 3$ and $9 : 8$, then $4 : 7$, $4 : 1$ and $7 : 9$. The minimum is 1 and the maximum is 9, after $7 = \lceil 18/2 \rceil - 2$ comparisons.
2. With the pivot 3 the array becomes $1, 2, 3, 5, 4$ and $m = 3 > k$, so the search goes on with $1, 2$. With the pivot 2, $m = 2 = k$, and the answer is 2. It makes $4 + 1 = 5$ comparisons.
3. There are 5 groups, and 3 of them have a median at most $x$. Each of them has 3 keys at most $x$, so 9 keys, $x$ among them. The proof leaves out two groups to cover short groups, and gives only 3.
:::

## Exercises

::: solution exr:srt-heapsort-hand
The build gives $25, 14, 21, 7, 9, 18, 3, 6, 2$ with 14 comparisons. The removals give the heaps $21, 14, 18, 7, 9, 2, 3, 6$, then $18, 14, 6, 7, 9, 2, 3$, then $14, 9, 6, 7, 3, 2$, then $9, 7, 6, 2, 3$, then $7, 3, 6, 2$, then $6, 3, 2$, then $3, 2$ and $2$, with $4, 4, 4, 4, 3, 2, 1, 0$ comparisons. The total is 36.
:::

::: solution exr:srt-partition-hand
The partition around 10 gives $7, 4, 2, 9, 10, 13, 11, 15$ with $q = 4$ and 7 comparisons. The left part $7, 4, 2, 9$ needs 3, then 2 for $7, 4, 2$, then 1 for $4, 7$. The right part $13, 11, 15$ needs 2, then 1 for $13, 11$. The total is $7 + 3 + 2 + 1 + 2 + 1 = 16$.
:::

::: solution exr:srt-count-inversions
The inversions are $(4, 2)$, $(4, 1)$, $(7, 2)$, $(7, 1)$, $(7, 5)$, $(2, 1)$, $(9, 1)$ and $(9, 5)$, so 8. Insertion sort shifts 2 past 4 and 7, then 1 past four keys, then 5 past 7 and 9, so $2 + 4 + 2 = 8$ shifts. For a permutation $\pi$, the pair $(i, j)$ with $i < j$ and $\pi(i) > \pi(j)$ is an inversion if and only if $(\pi(j), \pi(i))$ is an inversion of $\pi^{-1}$. This is a bijection.
:::

::: solution exr:srt-stability
Insertion sort is stable, since it shifts a record only past larger keys. Merge sort is stable when it takes the record of the left list on a tie. Counting sort is stable by @sec:srt-linear. Heapsort is not: on $1_a, 1_b$ the heap stays, and the first exchange gives $1_b, 1_a$. Quicksort with the last pivot is not: on $2_a, 2_b, 1$ it returns $1, 2_b, 2_a$.
:::

::: solution exr:srt-inversions-repeated
For $i < j$, the event $a_i > a_j$ has probability $\frac12 (1 - \frac1k)$, since $a_i = a_j$ has probability $\frac1k$ and the other two events have the same probability. Linearity over the $\binom n2$ pairs gives $\binom n2 \cdot \frac{k-1}{2k} = \frac{n(n-1)(k-1)}{4k}$.
:::

::: solution exr:srt-heap-size
The levels $0, \dots, h - 1$ are full, with $2^h - 1$ keys, and level $h$ has from 1 to $2^h$ keys. So $2^h \le n \le 2^{h+1} - 1$, that is $h \le \log_2 n < h + 1$.
:::

::: solution exr:srt-sorted-input
1. The pivot is the largest key, so the parts have $n - 1$ and 0 keys, and the count is $(n-1) + (n-2) + \dots + 1$.
2. Every key passes the test $a_j \le x$, so $q = hi$ and the same split happens at each level. A three-way partition, as in @alg:amz-dutch-flag, puts all keys equal to the pivot in the middle and ends after one pass.
3. The proof of @thm:srt-quicksort-expected uses only the ranks of the pivots, and these are uniform whatever the input is.
:::

::: solution exr:srt-min-max
For even $n$: 1 comparison for the first pair and 3 for each of the other $(n - 2)/2$ pairs, so $3n/2 - 2$. For odd $n$: the first key starts both, and 3 comparisons for each of the $(n-1)/2$ pairs, so $(3n - 3)/2 = \lceil 3n/2 \rceil - 2$.
:::

::: solution exr:srt-groups
With groups of three, at least $2(\lceil m/2 \rceil - 2) \ge n/3 - 4$ keys are on each side of $x$, so each part has at most $2n/3 + 4$ keys. Then $c(n/3 + 1) + c(2n/3 + 4) + an = cn + 5c + an > cn$, and the induction fails, since $\frac13 + \frac23 = 1$. With groups of seven, at least $4(\lceil m/2 \rceil - 2) \ge 2n/7 - 8$ keys are on each side, so each part has at most $5n/7 + 8$ keys. Then $c(n/7 + 1) + c(5n/7 + 8) + an = cn - (c(n/7 - 9) - an)$, and $n/7 - 9 \ge n/14$ for $n \ge 126$. So $c \ge 14a$ works.
:::

::: solution exr:srt-quicksort-recurrence
The pivot has rank $q$ with probability $1/n$, and the parts have $q - 1$ and $n - q$ keys. So $C(n) = n - 1 + \frac1n \sum_{q=1}^n (C(q-1) + C(n-q))$, and each $C(k)$ appears twice. Then $nC(n) - (n-1)C(n-1) = 2(n-1) + 2C(n-1)$, so
$$
\frac{C(n)}{n+1} = \frac{C(n-1)}{n} + \frac{4}{n+1} - \frac2n .
$$
With $C(1) = 0$, summing gives $\frac{C(n)}{n+1} = 4(H_{n+1} - \frac32) - 2(H_n - 1) = 2H_n + \frac{4}{n+1} - 4$, and so $C(n) = 2(n+1)H_n - 4n$.
:::

::: solution exr:srt-randomized-lower
Fix the random bits $\rho$. Then the method is a decision tree $T_\rho$, and by @thm:srt-average-lower-bound its mean over a uniform random input is at least $\log_2 n!$. Average over $\rho$ too and change the order of the two means. The mean over the inputs of the expected cost is at least $\log_2 n!$, so some input has an expected cost at least $\log_2 n!$.
:::

::: solution exr:srt-merge-unequal
The output is fixed by the set of the $m$ positions of the first list among the $m + n$ positions, and each of the $\binom{m+n}{m}$ sets can occur. So the decision tree has that many leaves, and its height is at least the logarithm. For $m = 1$, binary search finds the place among $n + 1$ gaps with $\lceil \log_2 (n+1) \rceil$ comparisons. For $m = n$, $\binom{2n}{n} \le 4^n$, so the bound is at most $2n$, and in fact $2n - O(\log n)$. The adversary bound $2n - 1$ is better.
:::

::: solution exr:srt-quickselect-4n
Let $T(n)$ be the largest mean over at most $n$ keys. If the pivot has rank $r$, the search goes on in a part with at most $\max(r - 1, n - r)$ keys. Each $k \ge \lfloor n/2 \rfloor$ is such a maximum for at most two ranks, which gives the inequality. If $T(k) \le 4k$ for $k < n$, then
$$
T(n) \le n - 1 + \frac8n \sum_{k = \lfloor n/2 \rfloor}^{n-1} k \le n - 1 + \frac8n \cdot \frac{3n^2}{8} < 4n ,
$$
since the sum is $\frac{3n^2}{8} - \frac n4$ for even $n$ and $\frac{3(n^2 - 1)}{8}$ for odd $n$.
:::

::: solution exr:srt-k-way-merge
Put the first key of each list into a heap, with the index of its list. Remove the minimum, write it out, and insert the next key of its list. Each key is inserted and removed once, at a cost of $O(\log k)$ each, so the total is $O(n \log k)$. Merge sort with $k$ parts has $\lceil \log_k n \rceil$ levels of cost $O(n \log k)$, so $O(n \log k \cdot \log n / \log k) = O(n \log n)$.
:::

::: solution exr:srt-find
Let $r$ be the pivot. One index $i$ moves right past keys less than $r$, and one index $j$ moves left past keys greater than $r$. Then the two keys are exchanged. The invariant is that keys left of $i$ are at most $r$ and keys right of $j$ are at least $r$, until $i > j$. The outer loop keeps the invariant that the wanted position lies in the current range. If the pivot is chosen at random, the proof of @thm:srt-randomized-select applies, so the mean is $O(n)$. The two-index partition makes fewer exchanges than @alg:srt-partition, and both make about $n$ comparisons per pass.
:::

::: solution exr:srt-group-size
Put $T(n) = Cn$: then $C = C\alpha + C\beta + a$. With $g = 2r + 1$, insertion sort makes at most $g(g-1)/2$ comparisons per group and the split makes one per key, so $a = r + 1$. Half of the groups have $r + 1$ keys at most $x$, so $\alpha = 1/g$ and $\beta = 1 - (r+1)/(2g)$, and $1 - \alpha - \beta = (r - 1)/(2g)$. The constant is $2(r+1)(2r+1)/(r-1)$: 30 for $g = 5$, 28 for $g = 7$, 30 for $g = 9$, and it grows after that. So $g = 7$ is best here. The paper reaches $5.4305n$ with a more careful method.
:::

::: solution exr:srt-floyd-heights
In the proof of @prop:srt-build-heap, exactly $\lfloor n/2^h \rfloor$ nodes have height at least $h$. So the heights add up to $\sum_{h \ge 1} \lfloor n/2^h \rfloor$. Write $n = \sum_t b_t 2^t$ in binary. Then $\lfloor n/2^h \rfloor = \sum_{t \ge h} b_t 2^{t-h}$, and the sum over $h \ge 1$ is $\sum_t b_t (2^t - 1) = n - \nu(n)$. A sift-down from a node of height $h$ makes at most $2h$ comparisons.
:::

::: solution exr:srt-quicksort-exact
The fractions agree with the formula for each $n \le 20$. For example $C(10) = 30791/1260 \approx 24.437$ and $C(20) = 26274175/369512 \approx 71.105$. The Go test `TestQuicksortExactSmall` checks all inputs for $n \le 8$, and 1000 runs of `Quicksort` with $n = 20$ and seed 1 gave the mean 70.987.
:::
