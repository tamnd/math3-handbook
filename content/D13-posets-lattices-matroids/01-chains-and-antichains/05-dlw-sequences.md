---
title: Sequences and intervals
---

The theorem of Erdős and Szekeres in D1 is a statement about increasing and decreasing subsequences. Here it becomes a statement about chains and antichains of a poset of points in the plane, and @cor:dlw-chain-or-antichain proves it again. The same idea gives a fact about intervals of the line.

Let $a_1, a_2, \dots, a_n$ be a sequence of different real numbers. Its *point poset* has the elements $1, \dots, n$, and $i < j$ in it when $i < j$ as numbers and $a_i < a_j$. Think of the index $i$ as the point $(i, a_i)$ of the plane. Then $i < j$ in the poset when the point of $j$ lies to the right of the point of $i$ and above it. This relation is irreflexive and transitive, so it is a strict order.

Let $i < j$ as numbers. The two points are comparable when $a_i < a_j$, and incomparable when $a_i > a_j$, since the numbers are different. So a chain of the point poset is an increasing subsequence, and an antichain is a decreasing subsequence. The height is the number of terms of a longest increasing subsequence, and the width is the number of terms of a longest decreasing subsequence.

::: example ex:dlw-points (A sequence of nine numbers)
Take the sequence $5, 2, 8, 6, 3, 9, 1, 7, 4$. @fig:dlw-points shows it as points. A program lists all subsequences. The longest increasing subsequences have three terms, for example $2, 3, 4$ and $5, 6, 7$. The longest decreasing subsequence is $8, 6, 3, 1$, with four terms, and it is the only one. So $h = 3$ and $w = 4$, and $9 \le 3 \cdot 4$, as @cor:dlw-chain-or-antichain says.

The heights of the terms, in the order of the sequence, are $1, 1, 2, 2, 2, 3, 1, 3, 3$. So the three levels are the decreasing subsequences $5, 2, 1$ and $8, 6, 3$ and $9, 7, 4$. Dilworth's theorem gives a partition into four increasing subsequences, for example
$$ 5, 6, 7 \qquad 2, 8, 9 \qquad 3, 4 \qquad 1 . $$
The increasing subsequence $2, 3, 4$ and the decreasing subsequence $8, 6, 3, 1$ share the term $3$, and no other term, as @prop:dlw-easy says.
:::

::: figure fig:dlw-points {fig=d13-dlw-points width=0.7}
The sequence $5, 2, 8, 6, 3, 9, 1, 7, 4$ as the points $(i, a_i)$. The rising line joins the increasing subsequence $2, 3, 4$, a chain. The falling line joins the decreasing subsequence $8, 6, 3, 1$, an antichain. The two lines meet at the point of the term $3$.
:::

The theorem of D1 (@thm:erdos-szekeres) says: let $r, s \ge 1$; every sequence of $rs + 1$ different real numbers has an increasing subsequence of length $r + 1$ or a decreasing subsequence of length $s + 1$. There, the length of a subsequence counts its terms, not its steps.

*Second proof of @thm:erdos-szekeres.* The point poset of the sequence has $rs + 1$ elements. By @cor:dlw-chain-or-antichain, it has a chain with $r + 1$ elements or an antichain with $s + 1$ elements. These are an increasing subsequence with $r + 1$ terms or a decreasing one with $s + 1$ terms.

The sequence $3, 1, 4, 2$ has four terms, and its longest monotone subsequences have two terms each. So $rs + 1$ cannot become $rs$ for $r = s = 2$. In general, the $rs$ numbers
$$ (s - 1) r + 1, \dots, sr, \quad (s - 2) r + 1, \dots, (s - 1) r, \quad \dots, \quad 1, \dots, r $$
form $s$ increasing blocks of $r$ terms, each block below the one before. An increasing subsequence stays in one block, and a decreasing one takes at most one term from each block.

## Intervals of the line

A family of closed intervals $I_1, \dots, I_m$ of the real line gives a poset too. Write $I_k = [l_k, u_k]$ with $l_k \le u_k$. The intervals may repeat, so the elements are the indices $1, \dots, m$. Put $j < k$ when $u_j < l_k$, that is, when $I_j$ lies wholly to the left of $I_k$. This relation is irreflexive, since $u_j \ge l_j$. It is transitive, since $u_j < l_k \le u_k < l_q$ gives $u_j < l_q$.

::: proposition prop:dlw-intervals (Disjoint intervals or a common point) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Let $r, s \ge 1$ be integers. Among $rs + 1$ closed bounded intervals of the line, there are $r + 1$ pairwise disjoint intervals, or there are $s + 1$ intervals with a common point.
:::

::: proof
Use the poset of the intervals. Two closed intervals are disjoint exactly when one lies wholly to the left of the other. So a chain is a set of pairwise disjoint intervals, and an antichain is a set of pairwise intersecting intervals.

Pairwise intersecting intervals have a common point. Let $I_k$ for $k \in A$ intersect pairwise, with $A$ nonempty, and put $m = \max_{k \in A} l_k$. For $j, k \in A$, the intervals $I_j$ and $I_k$ meet, so $l_k \le u_j$. Take the maximum over $k$: then $m \le u_j$ for each $j \in A$. So $l_j \le m \le u_j$, and the point $m$ lies in each $I_j$.

The poset has $rs + 1$ elements, so @cor:dlw-chain-or-antichain gives a chain with $r + 1$ elements or an antichain with $s + 1$ elements. The chain is a set of $r + 1$ pairwise disjoint intervals. The antichain is a set of $s + 1$ intervals with a common point.
:::

The bound is sharp: take $r$ disjoint intervals and $s$ copies of each. Dilworth's theorem says more. If no $s + 1$ intervals have a common point, then the width is at most $s$, and the intervals split into at most $s$ families of pairwise disjoint intervals. By Mirsky's theorem, if no $r + 1$ intervals are pairwise disjoint, then $r$ points meet all the intervals. Here each level is a set of pairwise intersecting intervals with a common point.

::: check chk:dlw-sequences

1. Find the height and the width of the point poset of $4, 3, 2, 1, 8, 7, 6, 5$.
2. For the intervals $[0, 2]$, $[1, 3]$ and $[4, 5]$, which pairs are comparable in the poset of intervals, and in which order?
3. If the numbers $a_i$ may repeat, and $i < j$ in the poset when $i < j$ and $a_i \le a_j$, what are the chains and the antichains?
:::
