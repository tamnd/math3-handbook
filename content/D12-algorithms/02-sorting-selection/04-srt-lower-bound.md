---
title: Lower bounds for comparison sorts
---

Merge sort and heapsort make $O(n \log n)$ comparisons in the worst case, and quicksort makes $O(n \log n)$ in expectation. D1 proved that no comparison sort does better in the worst case. This section proves that none does better on average either, and it proves a sharper bound for the simpler task of merging.

## The worst case, recalled

Run a comparison sort on $n$ distinct keys. The first comparison is fixed by the algorithm, and each later comparison depends on the answers so far. So the algorithm is a [[decision-tree|decision tree]] (@def:asy-decision-tree): each inner node asks "$a_i \le a_j$?", and each leaf gives the order of the output. The number of comparisons on an input is the depth of the leaf that the input reaches.

Two orders of the keys reach different leaves. Indeed, the algorithm makes the same moves on two inputs that reach the same leaf, so it rearranges them in the same way, and the same rearrangement cannot sort two different orders. So the tree has at least $n!$ leaves that inputs reach. A binary tree of height $h$ has at most $2^h$ leaves, and this gives @thm:comparison-lower-bound: some input needs at least $\lceil \log_2 n! \rceil$ comparisons. By @prop:amz-log-factorial, $\log_2 n! = n \log_2 n - n \log_2 e + O(\log n)$, where $\log_2 e \approx 1.443$.

## The average case

The mean number of comparisons over the $n!$ orders is the mean depth of the $n!$ leaves that they reach. A tree with few leaves can have one deep leaf and many shallow ones, but a tree with many leaves cannot keep them all shallow.

::: theorem thm:srt-average-lower-bound (Average-case lower bound for sorting)
Let $T$ be a binary tree with $N \ge 1$ leaves, and let $D(T)$ be the sum of the depths of its leaves. Then $D(T) \ge N \log_2 N$. So every comparison sort makes, on a uniformly random order of $n$ distinct keys, at least $\log_2 n!$ comparisons on average.
:::

::: proof
We prove $D(T) \ge N \log_2 N$ by strong induction on the number of nodes. A tree with one node has $N = 1$ and $D(T) = 0 = 1 \cdot \log_2 1$. Otherwise the root has one or two subtrees. If it has one subtree $T_1$, then $T_1$ has the same $N$ leaves, each one level higher, so $D(T) = D(T_1) + N \ge N \log_2 N$. If it has two subtrees with $N_1$ and $N_2$ leaves, where $N_1 + N_2 = N$, then each leaf is one level deeper in $T$ than in its subtree, so
$$
D(T) = D(T_1) + D(T_2) + N \ge N_1 \log_2 N_1 + N_2 \log_2 N_2 + N .
$$
The function $f(x) = x \log_2 x$ is convex on $x > 0$, since $f''(x) = 1/(x \ln 2) > 0$. So $f(N_1) + f(N_2) \ge 2 f(N/2) = N \log_2 N - N$, and $D(T) \ge N \log_2 N$.

For the second statement, delete from the decision tree each leaf that no input reaches, and then each inner node that has no leaf below it. The depths of the other leaves do not change. The new tree has exactly $N = n!$ leaves, one for each order of the keys. The mean number of comparisons is $D(T)/N \ge \log_2 N = \log_2 n!$.
:::

::: lean thm:srt-average-lower-bound
:::

@fig:srt-decision-average shows the tree of insertion sort on three keys. Its six leaves have the mean depth $16/6 \approx 2.67$, and $\log_2 6 \approx 2.58$. The bound $N \log_2 N$ is reached only when $N$ is a power of 2 and all leaves have the same depth.

::: figure fig:srt-decision-average {fig=d12-srt-decision-average width=0.85}
The decision tree of insertion sort on three keys $a, b, c$, with the depth of each leaf under it. Two orders need 2 comparisons and four orders need 3. The mean over the six orders is $16/6$, above the bound $\log_2 6$ of @thm:srt-average-lower-bound.
:::

So merge sort, heapsort and quicksort are all within a constant factor of the best on average, and merge sort is close to the best constant. In @fig:srt-opening it makes about $n \log_2 n - 1.26 n$ comparisons at $n = 2000$, while $\log_2 2000! \approx n \log_2 n - 1.44 n$. Quicksort makes about $1.39$ times the optimum for large $n$, as the previous section showed. The lower bound holds for each method that decides by comparisons, so no clever program escapes it. But a method that uses the keys as numbers is not a decision tree of comparisons, and @sec:srt-linear sorts faster in that way. D1 warned of this in @pit:asy-lower-bound-model.

## Exact numbers of comparisons

For small $n$ the worst-case bound $\lceil \log_2 n! \rceil$ can be compared with the best method. Its values for $n = 1, \dots, 12$ are
$$
0, 1, 3, 5, 7, 10, 13, 16, 19, 22, 26, 29 .
$$
Binary insertion, which finds the place of each new key by binary search (@alg:binary-search), makes $\sum_{k=2}^{n} \lceil \log_2 k \rceil$ comparisons in the worst case, which is 8 for $n = 5$. The [merge insertion]{.idx} of Ford and Johnson [@ford1959] does better. It sorts five keys with 7 comparisons, and it reaches $\lceil \log_2 n! \rceil$ for each $n \le 11$. For $n = 12$ the bound is 29, but every method needs 30 comparisons in the worst case [@knuth1998, Section 5.3.1]. So the counting bound is not always exact.

## Merging

Merging two sorted lists of $n$ keys each is easier than sorting. The merge of D1 (@lem:asy-merge) makes at most $2n - 1$ comparisons, since each comparison outputs one key and the last key needs none. The counting argument gives a weaker lower bound here. The output is fixed by the set of positions that the first list takes in it, so there are $\binom{2n}{n}$ possible outputs. Since $\binom{2n}{n} \le 4^n$, the decision tree only needs height $\log_2 \binom{2n}{n} \le 2n$. The bound $\log_2 \binom{2n}{n}$ is $2n - O(\log n)$, a little less than $2n - 1$. An adversary argument closes the gap. The algorithm asks its questions, and an adversary answers them as the worst input would, without fixing the input in advance.

::: proposition prop:srt-merge-lower-bound (Merging needs 2n − 1 comparisons) {lean="none: the proof is an adversary argument on the comparisons of a merging algorithm, and this library has no model of such algorithms yet"}
Every comparison method that merges two sorted lists $a_1 < \dots < a_n$ and $b_1 < \dots < b_n$ of distinct keys makes at least $2n - 1$ comparisons on some input.
:::

::: proof
The adversary answers each question as for the input in which the merged order is
$$
a_1 < b_1 < a_2 < b_2 < \dots < a_n < b_n .
$$
We show that the method must ask about each of the $2n - 1$ neighbouring pairs of this order: $(a_k, b_k)$ for $1 \le k \le n$ and $(b_k, a_{k+1})$ for $1 \le k < n$. Suppose that it never compares some neighbouring pair $u, v$. One of them is in the first list and the other in the second. Exchange the values of $u$ and $v$. No other key lies between them, so both lists stay sorted. Each comparison of $u$ or $v$ with a third key $w$ has the same answer as before, because $w$ is smaller than both or larger than both. So the method asks the same questions on the new input, gets the same answers, and gives the same output. But the correct outputs of the two inputs differ in the order of $u$ and $v$. So the method is wrong on one of them. Hence it compares all $2n - 1$ pairs.
:::

So the merge of D1 is optimal for lists of equal length. For lists of unequal lengths, such as one key and $n$ keys, binary search with $\lceil \log_2 (n + 1) \rceil$ comparisons is far better than a merge. The best methods for lists of $m$ and $n$ keys are between these two cases [@knuth1998, Section 5.3.2].

::: check chk:srt-lower-bound
1. Compute $\lceil \log_2 6! \rceil$ and $\lceil \log_2 7! \rceil$.
2. A binary tree has 5 leaves. What is the least possible sum of their depths? Compare it with $5 \log_2 5$.
3. Write down the three neighbouring pairs that the adversary forces when $n = 2$.
:::
