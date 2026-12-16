---
title: The twelvefold way completed
---

Chapter 2 sorted the ways to put $k$ balls into $n$ boxes by three questions (@fig:twelvefold-way). Are the balls different? Are the boxes different? May a box hold any number of balls, at most one, or at least one? It proved eight of the twelve counts. Chapter 5 found the surjections, and four cells waited for this chapter: the cells with identical boxes, in the columns "any" and "at least one". @fig:ptn-counting-table gives the complete table.

::: figure fig:ptn-counting-table {fig=d1-counting-table width=1.0}
The twelvefold way, complete: the number of ways to put $k$ balls into $n$ boxes. D means different and I means identical, first for the balls and then for the boxes. Each cell names the chapter that proves it, and the four cells of this chapter are shaded. Here $p_{\le n}(k)$ is the number of partitions of $k$ into parts at most $n$, which is also the number of partitions of $k$ into at most $n$ parts.
:::

## The four new cells

As in Chapter 2, a placement is a function $f$ from the set $K$ of balls to the set $N$ of boxes. Identical boxes mean that two placements are the same when a permutation of the boxes turns one into the other. Then only the set of nonempty fibres $f^{-1}(y)$ matters, which is a partition of $K$.

::: proposition prop:ptn-identical-boxes (Identical boxes)
Let $k, n \ge 0$. Put $k$ balls into $n$ identical boxes.

1. With different balls and no empty box, there are $S(k, n)$ placements.
2. With different balls and any placement, there are $\sum_{j=0}^{n} S(k, j)$ placements.
3. With identical balls and no empty box, there are $p_n(k)$ placements.
4. With identical balls and any placement, there are $\sum_{j=0}^{n} p_j(k)$ placements, and this is $p_{\le n}(k)$, the number of partitions of $k$ into parts at most $n$.
:::

::: proof
1. The nonempty fibres of a placement form a partition of $K$ into $n$ blocks. Each partition of $K$ into $n$ blocks comes from a placement, and two placements with the same blocks differ only by the names of the boxes. So the placements are the partitions of $K$ into $n$ blocks, $S(k, n)$ of them.

2. If $j$ boxes are in use, the nonempty fibres form a partition of $K$ into $j$ blocks, and the empty boxes all look the same. So the placements with $j$ boxes in use are $S(k, j)$ in number, for $0 \le j \le n$, and the sum rule adds them.

3. With identical balls only the number of balls in each box matters. With identical boxes only the list of these numbers matters, not which box holds which. Sorted in decreasing order, the numbers of balls form a partition of $k$ into $n$ parts, and each such partition is one placement.

4. As in part 2, add part 3 over the number $j \le n$ of boxes in use. The result counts the partitions of $k$ into at most $n$ parts. By @thm:conjugate-partition, these are as many as the partitions of $k$ into parts at most $n$.
:::

::: lean prop:ptn-identical-boxes
:::

If $n \ge k$, the bound on the number of blocks or parts is no condition. Then the second cell is the Bell number $B_k$ and the fourth cell is $p(k)$.

::: example ex:ptn-books (Books in boxes)
Six different books go into three identical boxes. If a box may stay empty, there are $S(6, 1) + S(6, 2) + S(6, 3) = 1 + 31 + 90 = 122$ ways. If no box may stay empty, there are $S(6, 3) = 90$. With six copies of one book instead, there are $p_1(6) + p_2(6) + p_3(6) = 1 + 3 + 3 = 7$ ways, and $p_3(6) = 3$ ways with no empty box: $4 + 1 + 1$, $3 + 2 + 1$ and $2 + 2 + 2$.
:::

## How the rows are related

Each row of the table forgets more than the row above it. A placement of different balls into different boxes is a function. Forget the names of the boxes, and several functions become one placement. In the column "at least one" each placement comes from exactly $n!$ functions, so the counts differ by the factor $n!$: $\operatorname{Sur}(k, n) = n! \, S(k, n)$. In the other columns no such factor exists.

::: pitfall pit:ptn-divide (Do not divide by $n!$ in general)
In the column "any", a placement into identical boxes does not come from exactly $n!$ functions. Two empty boxes can trade places, and the function does not change. For $k = 4$ balls and $n = 3$ boxes, $3^4 / 3! = 13.5$ is not even an integer; the right count is $S(4, 1) + S(4, 2) + S(4, 3) = 1 + 7 + 6 = 14$. Divide by $n!$ only when each placement comes from $n!$ different functions, as when the balls are different and no box is empty.
:::

In the same way, forgetting the names of the balls turns a function into the list of numbers of balls in the boxes. Then the factor depends on how many balls each box holds, and the counts in the rows with identical balls have formulas of a different kind, binomial coefficients and partition numbers.

For $k = 4$ and $n = 3$ the twelve counts are as follows. Different balls and boxes: $3^4 = 81$, $3^{\underline{4}} = 0$ and $3! \, S(4, 3) = 36$. Identical balls and different boxes: $\binom{6}{4} = 15$, $\binom{3}{4} = 0$ and $\binom{3}{2} = 3$. Different balls and identical boxes: 14, 0 and $S(4, 3) = 6$. Identical balls and boxes: $p_{\le 3}(4) = 4$, 0 and $p_3(4) = 1$.

::: check chk:ptn-table
1. In how many ways can 5 different books go into 2 identical boxes, if a box may stay empty? Compare the result with $2^5 / 2$.
2. In how many ways can 7 identical sweets go into 3 identical bags, with no bag empty? List them.
3. In how many ways can 4 identical balls go into 4 identical boxes, with any placement allowed?
:::
