---
title: The Erdős-Szekeres theorem
---

Take the sequence $4, 7, 2, 9, 5, 1, 8, 3, 10, 6$. It has the increasing subsequence $4, 7, 9, 10$ of length 4: the terms keep their order in the sequence, but we may skip terms. It also has the decreasing subsequence $7, 5, 3$ of length 3. The theorem of this section says that every sequence of distinct numbers of length 10 has an increasing subsequence of length 4 or a decreasing one of length 4. In general, order forces itself on long sequences.

A sequence $a_1, \dots, a_N$ is *increasing* if $a_1 < a_2 < \dots < a_N$ and *decreasing* if $a_1 > a_2 > \dots > a_N$. A subsequence is $a_{i_1}, a_{i_2}, \dots, a_{i_k}$ with $i_1 < i_2 < \dots < i_k$; its length is $k$.

::: theorem thm:erdos-szekeres (Erdős-Szekeres theorem)
Let $r, s \ge 1$ be integers. Every sequence of $rs + 1$ distinct real numbers has an increasing subsequence of length $r + 1$ or a decreasing subsequence of length $s + 1$.
:::

::: lean thm:erdos-szekeres
:::

This is the **Erdős-Szekeres theorem**. The short proof below is due to Seidenberg [@seidenberg1959]. It gives each term a label, and the labels are the pigeons.

::: proof
Let $a_1, \dots, a_N$ be the sequence, with $N = rs + 1$. For each place $i$ let $u_i$ be the length of a longest increasing subsequence that ends at $a_i$, and $d_i$ the length of a longest decreasing subsequence that ends at $a_i$. Give the place $i$ the label $(u_i, d_i)$.

No two places have the same label. Take places $i < j$. If $a_i < a_j$, put $a_j$ after a longest increasing subsequence that ends at $a_i$; this gives an increasing subsequence of length $u_i + 1$ that ends at $a_j$, so $u_j > u_i$. If $a_i > a_j$, the same argument with a decreasing subsequence gives $d_j > d_i$. Since the numbers are distinct, one of the two cases holds, and the labels differ.

Now suppose that no increasing subsequence has length $r + 1$ and no decreasing subsequence has length $s + 1$. Then $1 \le u_i \le r$ and $1 \le d_i \le s$ for all $i$, so the labels lie in a set of $rs$ pairs. There are $rs + 1$ places with distinct labels, which contradicts @thm:pigeonhole.
:::

@fig:erdos-szekeres-labels shows the labels for the sequence above, with $r = s = 3$. The proof gives more than the theorem: the label $(u_i, d_i)$ of each place can be computed from the labels to its left, so the proof is also an algorithm that finds the subsequence.

::: figure fig:erdos-szekeres-labels {fig=d1-erdos-szekeres-labels width=0.85}
The sequence $4, 7, 2, 9, 5, 1, 8, 3, 10, 6$ as points $(i, a_i)$, each with its label $(u_i, d_i)$. The ten labels are different. Nine of them lie in $\{1, 2, 3\}^2$, so the tenth, $(4, 1)$ at the term 10, must lie outside. The marked increasing subsequence $4, 7, 9, 10$ has length $u = 4$.
:::

The bound $rs + 1$ is sharp. Write $rs$ numbers in $r$ blocks of $s$ numbers each, let each block decrease, and let each block lie above the block before it. For $r = 3$ and $s = 2$ this gives
$$ 2, 1, \ 4, 3, \ 6, 5 . $$
An increasing subsequence takes at most one term from each block, so its length is at most $r$. A decreasing subsequence stays in one block, so its length is at most $s$. The function `Extremal` in `examples/D1/lis` builds this sequence, and the test checks it for all $r, s \le 3$.

::: corollary cor:pig-monotone-sqrt (Monotone subsequences of length about the square root)
Every sequence of $N$ distinct real numbers has a monotone subsequence of length at least $\lceil \sqrt{N} \rceil$.
:::

::: proof
Let $r = \lceil \sqrt{N} \rceil - 1$. Then $r < \sqrt{N}$, so $r^2 + 1 \le N$. Apply @thm:erdos-szekeres with $s = r$ to the first $r^2 + 1$ terms: there is a monotone subsequence of length $r + 1 = \lceil \sqrt{N} \rceil$.
:::

::: lean cor:pig-monotone-sqrt
:::

## Patience sorting

The **longest increasing subsequence** of a sequence is an increasing subsequence of the largest possible length. There can be several, but they all have the same length. Seidenberg's labels find one in time $O(N^2)$: each $u_i$ needs a look at all places to its left. A card game does better.

Deal the terms from left to right onto piles in a row. Each term goes on the leftmost pile whose top is at least as large as the term. If there is no such pile, the term starts a new pile on the right. When the term $x$ goes on pile $j > 0$, it also records the current top of pile $j - 1$ as its *back link*.

::: algorithm alg:patience-sorting (Patience sorting)
Input: a sequence $a_1, \dots, a_N$ of numbers.

1. start with no piles
2. for $i$ from 1 to $N$:
3. $\quad$ find the leftmost pile $j$ whose top is at least $a_i$, by binary search on the tops
4. $\quad$ if there is none, start a new pile $j$ on the right
5. $\quad$ put $a_i$ on pile $j$; if $j > 0$, link $a_i$ back to the top of pile $j - 1$
6. from the top of the last pile, follow the back links, and output the terms in reverse order
:::

::: lean alg:patience-sorting
:::

For $3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8, 9, 7$ the game ends with six piles, with the tops $1, 2, 3, 5, 7, 9$ from left to right, and the back links give $1, 2, 3, 5, 8, 9$.

::: proposition prop:patience-sorting (Patience sorting is correct)
@alg:patience-sorting outputs an increasing subsequence, and its length, the number of piles, is the length of the longest increasing subsequence. It takes time $O(N \log N)$.
:::

::: proof
First, the tops increase from left to right at each step, so binary search is allowed. This holds at the start. If $a_i$ goes on pile $j$, the top of pile $j - 1$ is smaller than $a_i$ and the old top of pile $j$ is at least $a_i$, so the order stays. A new pile on the right gets a term larger than all tops.

Let $L$ be the number of piles at the end. Each pile, read from the bottom up, is a subsequence that does not increase, since each new term on a pile is at most the old top. So an increasing subsequence has at most one term in each pile, and its length is at most $L$.

When $a_i$ goes on pile $j > 0$, its back link points to an earlier term on pile $j - 1$ that is smaller than $a_i$. Start at the top of the last pile and follow the links. They visit piles $L - 1, L - 2, \dots, 0$, and each step goes to an earlier and smaller term. So the terms, read in reverse, form an increasing subsequence of length $L$.

Each of the $N$ steps is a binary search among at most $N$ tops, which takes time $O(\log N)$.
:::

::: lean prop:patience-sorting
:::

The program deals the piles in the same way. The slice `tops` holds the places of the tops, and `sort.Search` is the binary search.

```go file=examples/D1/lis/lis.go region=patience
tops := []int{}             // tops[j] is the index of the top entry of pile j
back := make([]int, len(a)) // back[i] is the top of the pile to the left when a[i] was placed
for i, x := range a {
    j := sort.Search(len(tops), func(j int) bool { return a[tops[j]] >= x })
    if j == len(tops) {
        tops = append(tops, i) // x is larger than every top: a new pile
    } else {
        tops[j] = i // x goes on pile j
    }
    back[i] = -1
    if j > 0 {
        back[i] = tops[j-1]
    }
}
out := make([]int, len(tops))
if len(tops) == 0 {
    return out
}
i := tops[len(tops)-1] // the top of the last pile ends a longest subsequence
for k := len(tops) - 1; k >= 0; k-- {
    out[k] = a[i]
    i = back[i]
}
return out
```

The piles give a second proof of @thm:erdos-szekeres. Take $rs + 1$ distinct numbers and deal them. If there are at least $r + 1$ piles, there is an increasing subsequence of length $r + 1$. Otherwise $rs + 1$ terms lie in at most $r$ piles, and by @thm:pigeonhole-general some pile holds at least $\lceil (rs + 1)/r \rceil = s + 1$ terms. Read from the bottom up, that pile is a decreasing subsequence of length $s + 1$, since the terms are distinct.

## Random permutations

@cor:pig-monotone-sqrt guarantees a monotone subsequence of length $\sqrt{N}$, and the example of blocks shows that no better bound holds for all sequences. What does a typical sequence do? Ulam asked this in 1961 for a random permutation of $1, \dots, N$, with all $N!$ orders equally likely. Let $L_N$ be the length of its longest increasing subsequence.

@fig:monotone-subsequence shows one random permutation of 60 numbers. Its longest increasing subsequence has length 15, almost twice the 8 that the theorem guarantees. This is typical. In 1977 Logan and Shepp [@logan1977] and Vershik and Kerov [@vershik1977] proved that the mean of $L_N$ is about $2\sqrt{N}$: the ratio of the mean to $\sqrt{N}$ tends to 2 as $N$ grows. The function `MeanLongest` in `examples/D1/lis` deals random permutations into piles; its test finds a ratio between 1.5 and 2 for $N = 100$, $1000$ and $10\,000$, because the ratio approaches 2 from below and slowly. @exr:pig-random-lis proves the easy half of this, a bound of the form $c\sqrt{N}$ from each side.

::: figure fig:monotone-subsequence {fig=d1-monotone-subsequence width=0.75}
A random permutation of $1, \dots, 60$, drawn as the points $(i, \pi(i))$. A longest increasing subsequence, of length 15, is joined by a solid line, and a longest decreasing one, of length 13, by a dashed line. @cor:pig-monotone-sqrt guarantees only 8, while $2\sqrt{60} \approx 15.5$.
:::

::: check chk:pig-monotone
1. Compute the labels $(u_i, d_i)$ of the sequence $3, 1, 4, 5, 9, 2, 6$, and find a longest increasing subsequence from them.
2. Deal the same sequence into piles. What are the piles at the end?
3. Write a sequence of 9 distinct numbers with no monotone subsequence of length 4.
:::
