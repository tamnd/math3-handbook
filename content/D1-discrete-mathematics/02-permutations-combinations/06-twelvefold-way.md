---
title: The twelvefold way
---

Most counts of this chapter put $k$ balls into $n$ boxes. A word of length $k$ over $n$ letters puts ball $i$ into box $w_i$. A $k$-subset of $[n]$ puts $k$ identical balls into $n$ boxes, at most one ball in each box. A donut box puts 6 identical balls (the donuts) into 4 boxes (the kinds). This section collects these counts into one table, known as the twelvefold way after G.-C. Rota [@stanley2012, Section 1.9].

## Three questions

Let $K$ be a set of $k$ balls and $N$ a set of $n$ boxes. A placement is a function $f \colon K \to N$, which puts ball $x$ into box $f(x)$. Three questions fix the problem.

1. Are the balls different, or identical?
2. Are the boxes different, or identical?
3. Is any placement allowed, or at most one ball per box (an injective $f$), or at least one ball per box (a surjective $f$)?

Identical balls mean that two placements are the same when one comes from the other by a permutation of the balls. Then only the number of balls in each box matters. Identical boxes mean that two placements are the same when one comes from the other by a permutation of the boxes. Then only the way the balls are grouped matters. The questions give $2 \cdot 2 \cdot 3 = 12$ problems.

## The table

@fig:twelvefold-way gives the twelve counts. In it, $S(k, j)$ is the number of ways to split a set of $k$ elements into $j$ nonempty blocks, a Stirling number of the second kind. The number $p_j(k)$ counts the ways to write $k$ as a sum of exactly $j$ positive integers with order ignored, the partitions of $k$ into $j$ parts. The bracket $[k \le n]$ is 1 when $k \le n$ and 0 otherwise.

::: figure fig:twelvefold-way {fig=d1-twelvefold-way width=1.0}
The twelvefold way: the number of ways to put $k$ balls into $n$ boxes. The rows say whether the balls and the boxes are different (D) or identical (I). The columns say whether any placement is allowed, at most one ball per box, or at least one ball per box. Shaded cells are proved in Chapters 1 and 2; each other cell names the chapter that proves it.
:::

Seven cells come from this chapter and Chapter 1. For the first two rows, all cells except the surjections of the first row are proved:

- different balls, different boxes, any placement: the functions from $K$ to $N$, $n^k$ by @thm:count-functions;
- different balls, different boxes, at most one per box: the injections, $n^{\underline{k}}$ by @thm:count-injections;
- identical balls, different boxes, any placement: $k$-multisets on $N$, by @thm:stars-and-bars;
- identical balls, different boxes, at most one per box: $k$-subsets of $N$, by @thm:count-combinations;
- identical balls, different boxes, at least one per box: positive solutions of $x_1 + \cdots + x_n = k$, by @cor:sel-positive.

The two cells $[k \le n]$ are the other two of the seven. If the boxes are identical and each holds at most one ball, all placements look the same: $k$ boxes with one ball each and the rest empty. So there is one placement if $k \le n$ and none otherwise.

The other cells need tools from later chapters. A surjection from $K$ to $N$ splits $K$ into the $n$ nonempty blocks $f^{-1}(y)$, one for each box $y$. Forgetting the names of the boxes gives a partition of $K$ into $n$ blocks, and each such partition comes from $n!$ surjections, one for each way to name the blocks. By the division rule, the surjections number $n! \, S(k, n)$. Chapter 5 counts the surjections by inclusion and exclusion and so finds a formula for $S(k, n)$. Chapter 8 studies $S(k, n)$ and $p_n(k)$, and Chapter 7 finds $p_n(k)$ with generating functions. The cells in the "any" column of the last two rows add up the cells for $1, 2, \dots, n$ nonempty boxes, by the sum rule.

::: example ex:sel-small-table (Three balls, two boxes)
Take $k = 3$ and $n = 2$. Different balls into different boxes: $2^3 = 8$ placements, of which $8 - 2 = 6$ leave no box empty. Identical balls: $\binom{4}{3} = 4$ placements (3 and 0, 2 and 1, 1 and 2, 0 and 3), of which $\binom{2}{1} = 2$ are onto. Different balls into identical boxes, at least one each: one box holds one ball and the other two, so $S(3, 2) = 3$, and indeed $2! \cdot 3 = 6$. Identical balls and boxes, at least one each: only $3 = 2 + 1$, so $p_2(3) = 1$.
:::

::: pitfall pit:sel-which-cell (Find the cell first)
A problem in words rarely says "balls" and "boxes". Decide what plays each role, then answer the three questions, and only then compute. "Give 5 identical sweets to 3 children" has identical balls and different boxes. "Split 6 people into 2 teams with no names" has different balls and identical boxes, at least one per box.
:::

::: check chk:sel-twelvefold
1. Which cell counts the ways to put 4 different letters into 3 different mailboxes, with no mailbox empty?
2. Which cell counts the ways to share 8 identical coins among 3 people? Compute it.
3. Use the table to count the ways to put 4 identical balls into 4 identical boxes, at most one per box.
:::
