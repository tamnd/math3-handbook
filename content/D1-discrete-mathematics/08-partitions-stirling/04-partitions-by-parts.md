---
title: Integer partitions by the number of parts
---

Chapter 7 defined the partitions of an integer $n$, the lists $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_\ell \ge 1$ with the sum $n$ (@def:integer-partition), and counted them all by Euler's product. A set partition of $[n]$ forgets the order of its blocks. An integer partition forgets more: it keeps only the sizes of the blocks. The partition $13|24$ of $[4]$ has the block sizes $2 + 2$, and so do $12|34$ and $14|23$. This section counts the partitions of $n$ by their number of parts, as the Stirling numbers count set partitions by their number of blocks.

## Partitions into $k$ parts

As in Chapter 2, $p_k(n)$ is the number of partitions of $n$ into exactly $k$ parts. So $p_0(0) = 1$, $p_0(n) = 0$ for $n \ge 1$, $p_k(n) = 0$ for $k > n$, and $p(n) = \sum_k p_k(n)$. We also put $p_k(n) = 0$ for $n < 0$.

::: proposition prop:ptn-parts-recurrence (The recurrence for $p_k(n)$)
For all integers $n, k \ge 1$,
$$ p_k(n) = p_{k-1}(n - 1) + p_k(n - k) . $$ {#eq:ptn-parts-rule}
:::

::: proof
Sort the partitions of $n$ into $k$ parts by their smallest part $\lambda_k$.

If $\lambda_k = 1$, remove this part. The result is a partition of $n - 1$ into $k - 1$ parts. Adding a part 1 undoes this, so there are $p_{k-1}(n - 1)$ partitions of this kind.

If $\lambda_k \ge 2$, subtract 1 from each of the $k$ parts. The parts stay positive and in order, so the result is a partition of $n - k$ into $k$ parts. Adding 1 to each part undoes this, so there are $p_k(n - k)$ partitions of this kind. If $n < k$, there are none, which agrees with $p_k(n - k) = 0$.
:::

::: lean prop:ptn-parts-recurrence
:::

The recurrence has the same shape as those for $S(n, k)$ and $c(n, k)$, with a jump of $k$ in the second term. The rows $n \le 10$ are:

| $n$ | $p_1$ | $p_2$ | $p_3$ | $p_4$ | $p_5$ | $p_6$ | $p_7$ | $p_8$ | $p_9$ | $p_{10}$ | $p(n)$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | | | | | | | | | | 1 |
| 2 | 1 | 1 | | | | | | | | | 2 |
| 3 | 1 | 1 | 1 | | | | | | | | 3 |
| 4 | 1 | 2 | 1 | 1 | | | | | | | 5 |
| 5 | 1 | 2 | 2 | 1 | 1 | | | | | | 7 |
| 6 | 1 | 3 | 3 | 2 | 1 | 1 | | | | | 11 |
| 7 | 1 | 3 | 4 | 3 | 2 | 1 | 1 | | | | 15 |
| 8 | 1 | 4 | 5 | 5 | 3 | 2 | 1 | 1 | | | 22 |
| 9 | 1 | 4 | 7 | 6 | 5 | 3 | 2 | 1 | 1 | | 30 |
| 10 | 1 | 5 | 8 | 9 | 7 | 5 | 3 | 2 | 1 | 1 | 42 |

The last column repeats the numbers $p(n)$ of Chapter 7. The column $p_2$ is $\lfloor n/2 \rfloor$: a partition $a + b$ of $n$ with $a \ge b \ge 1$ is fixed by $b$, and $1 \le b \le n/2$. Near the end of each row the entries are $1, 1, 2, 3, 5, 7, \dots$ read backwards, the numbers $p(m)$ themselves (@exr:ptn-parts-small).

## The conjugate partition

Chapter 7 drew a partition as a Ferrers diagram: a row of $\lambda_i$ cells for each part, flush left, the longest row on top (@fig:gf-ferrers). Read the same diagram by columns instead of rows, as in @fig:ptn-conjugate. The columns also get shorter from left to right, so their lengths form a partition of the same number.

::: definition def:conjugate-partition (Conjugate partition)
Let $\lambda = (\lambda_1, \dots, \lambda_\ell)$ be a partition of $n$. Its **conjugate partition** $\lambda'$ has the parts
$$ \lambda'_j = \text{the number of } i \text{ with } \lambda_i \ge j , \qquad j = 1, 2, \dots, \lambda_1 . $$
Its Ferrers diagram is the diagram of $\lambda$ reflected in the diagonal from the top left corner, so that rows become columns.
:::

::: lean def:conjugate-partition
:::

::: figure fig:ptn-conjugate {fig=d1-conjugate-partition width=0.75}
The partition $5 + 3 + 3 + 1$ and its conjugate $4 + 3 + 3 + 1 + 1$. The first column of the left diagram, shaded, has 4 cells and becomes the first row of the right diagram. Each diagram has 12 cells.
:::

For $\lambda = 5 + 3 + 3 + 1$, four parts are at least 1, three are at least 2 and at least 3, and one is at least 4 and at least 5. So $\lambda' = 4 + 3 + 3 + 1 + 1$, as in @fig:ptn-conjugate.

::: theorem thm:conjugate-partition (Conjugation)
Let $\lambda$ be a partition of $n$ with $\ell$ parts and largest part $\lambda_1$.

1. $\lambda'$ is a partition of $n$ with $\lambda_1$ parts and largest part $\ell$.
2. $(\lambda')' = \lambda$, so conjugation is a bijection from the partitions of $n$ to themselves.
3. Let $n, k \ge 0$. The partitions of $n$ into exactly $k$ parts are as many as the partitions of $n$ with largest part exactly $k$. The partitions of $n$ into at most $k$ parts are as many as those with all parts at most $k$.
:::

::: proof
1. Each $\lambda'_j$ with $j \le \lambda_1$ is at least 1, since $\lambda_1 \ge j$. If $\lambda_i \ge j + 1$ then $\lambda_i \ge j$, so $\lambda'_j \ge \lambda'_{j+1}$. The sum $\sum_j \lambda'_j$ counts the pairs $(i, j)$ with $1 \le j \le \lambda_i$, the cells of the diagram, so it is $n$. The parts of $\lambda'$ are $\lambda'_1, \dots, \lambda'_{\lambda_1}$, and the largest is $\lambda'_1 = \ell$.

2. The parts are in decreasing order, so the $i$ with $\lambda_i \ge j$ are exactly $1, \dots, \lambda'_j$. Hence $\lambda_i \ge j$ holds exactly when $\lambda'_j \ge i$. The cell $(i, j)$ lies in the diagram of $\lambda$ exactly when the cell $(j, i)$ lies in the diagram of $\lambda'$, and the diagram of $(\lambda')'$ is the diagram of $\lambda$. A map that is its own inverse is a bijection.

3. By parts 1 and 2, conjugation is a bijection from the partitions with $k$ parts onto those with largest part $k$. Add over the numbers of parts from 0 to $k$ for the second claim.
:::

::: lean thm:conjugate-partition
:::

The theorem gives the generating functions for the partitions by their number of parts. By Chapter 7 (@eq:gf-partitions-at-most), the partitions with parts at most $k$ have the series $\prod_{j=1}^{k} \frac{1}{1 - x^j}$, and by part 3 so do the partitions into at most $k$ parts. A partition with largest part exactly $k$ is a part $k$ together with a partition of $n - k$ into parts at most $k$. So
$$ \sum_{n \ge 0} p_k(n) \, x^n = \frac{x^k}{(1 - x) (1 - x^2) \cdots (1 - x^k)} . $$ {#eq:ptn-parts-series}
For $k = 2$ this is $x^2 / ((1 - x)(1 - x^2))$, and partial fractions give $\lfloor n/2 \rfloor$ again.

::: example ex:ptn-self-conjugate (Self-conjugate partitions)
A partition is self-conjugate when $\lambda' = \lambda$, so that its diagram is symmetric in the diagonal. Among the partitions of 8 these are $4 + 2 + 1 + 1$ and $3 + 3 + 2$. Peel the diagram of $4 + 2 + 1 + 1$ into hooks, each made of the first row and the first column that remain: the hooks have $7$ and $1$ cells. For $3 + 3 + 2$ the hooks have $5$ and $3$ cells. A symmetric hook has an odd number of cells, and the hooks get smaller. @exr:ptn-self-conjugate turns this into a bijection with the partitions into distinct odd parts.
:::

::: check chk:ptn-parts
1. Find the conjugate of $4 + 2 + 1$.
2. Use @eq:ptn-parts-rule and the table to compute $p_3(11)$.
3. How many partitions of 6 have largest part 2? List them.
:::
