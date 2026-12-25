---
title: The dominance order
---

Which constituents can $\xi^\lambda$ have? The answer uses a partial order on partitions. A partition is large in this order when its diagram has long top rows.

::: definition def:symr-dominance (Dominance order)
Let $\lambda$ and $\mu$ be partitions of $n$. Then $\mu$ dominates $\lambda$, written $\mu \trianglerighteq \lambda$, if
$$ \mu_1 + \dots + \mu_i \ge \lambda_1 + \dots + \lambda_i \qquad \text{for all } i \ge 1 . $$
This relation is the **dominance order**. We write $\mu \triangleright \lambda$ when $\mu \trianglerighteq \lambda$ and $\mu \ne \lambda$.
:::

::: lean def:symr-dominance
:::

The relation is reflexive and transitive. It is antisymmetric, since the partial sums determine the parts. So it is a partial order. The partition $(n)$ dominates all the others, and all the others dominate $(1^n)$. For $n \le 5$ any two partitions are comparable, but for $n = 6$ the partial sums of $(4, 1, 1)$ are $4, 5, 6$ and those of $(3, 3)$ are $3, 6, 6$. Neither dominates the other. The same holds for $(4, 1^{n - 4})$ and $(3, 3, 1^{n - 6})$, so the order is not total for $n \ge 6$. @fig:symr-dominance shows the order on the $11$ partitions of $6$.

::: figure fig:symr-dominance {fig=a8-symr-dominance width=0.95}
The Hasse diagram of the dominance order on the partitions of $6$, with $(6)$ on the left and $(1^6)$ on the right. An edge joins $\mu$ on the left to $\lambda$ on the right when $\mu \triangleright \lambda$ with nothing between them. The pairs $(4, 1, 1)$, $(3, 3)$ and $(3, 1^3)$, $(2^3)$ sit one above the other, since they are not comparable. Conjugation reverses the picture from left to right.
:::

The lexicographic order extends the dominance order. Indeed, let $\mu \triangleright \lambda$, and let $i$ be the first index with $\mu_i \ne \lambda_i$. The partial sums agree before $i$, and $\mu_1 + \dots + \mu_i \ge \lambda_1 + \dots + \lambda_i$, so $\mu_i > \lambda_i$. The symmetry of @fig:symr-dominance is the next result.

::: proposition prop:symr-dominance-transpose (Dominance and conjugation) {lean="none: the statement is a combinatorial fact about partitions and fillings, whose proof is long and left to a later pass"}
Let $\lambda$ and $\mu$ be partitions of $n$. Then $\mu \trianglerighteq \lambda$ exactly when $\lambda' \trianglerighteq \mu'$.
:::

::: proof
Count the boxes of the diagram of $\lambda$ in the first $j$ columns row by row. This gives $\lambda'_1 + \dots + \lambda'_j = \sum_i \min(\lambda_i, j)$. Since $\min(a, j) = a - \max(a - j, 0)$ and the $\lambda_i$ add up to $n$,
$$ \lambda'_1 + \dots + \lambda'_j = n - \sum_i \max(\lambda_i - j, 0) . $$
The numbers $\lambda_i - j$ decrease in $i$, so the sum of their positive parts is the largest of the partial sums $\sum_{i \le r}(\lambda_i - j)$ over $r \ge 0$. Write $\Lambda_r$ and $M_r$ for the sums of the first $r$ parts of $\lambda$ and of $\mu$. Then
$$ \sum_i \max(\lambda_i - j, 0) = \max_{r \ge 0}(\Lambda_r - rj) , $$
and the same holds for $\mu$. If $\mu \trianglerighteq \lambda$, then $\Lambda_r \le M_r$ for all $r$, so the maximum for $\lambda$ is at most the maximum for $\mu$. Hence $\lambda'_1 + \dots + \lambda'_j \ge \mu'_1 + \dots + \mu'_j$ for all $j$, that is, $\lambda' \trianglerighteq \mu'$. For the converse, apply this to $\lambda'$ and $\mu'$, and use $\lambda'' = \lambda$ and $\mu'' = \mu$.
:::

The lemma that drives the whole chapter compares two fillings. @fig:symr-row-column shows the case where it applies.

::: lemma lem:symr-row-column (Rows against columns) {lean="none: the statement is a combinatorial fact about partitions and fillings, whose proof is long and left to a later pass"}
Let $t$ be a filling of $\lambda$ and $s$ a filling of $\mu$, both with the numbers $1, \dots, n$. Suppose that two numbers in the same row of $t$ never lie in the same column of $s$.

1. Then $\mu \trianglerighteq \lambda$.
2. If $\mu = \lambda$, then for each $i$, the numbers in row $i$ of $t$ lie exactly in the columns $1, \dots, \lambda_i$ of $s$, one number in each.
:::

::: figure fig:symr-row-column {fig=a8-symr-row-column width=0.95}
A filling $t$ of $(3, 2, 1)$ on the left and a filling $s$ of $(3, 2, 1)$ on the right, with the rows of $t$ in three colors. Each column of $s$ holds at most one number of each color. As part 2 of the lemma says, the numbers of row $i$ of $t$ lie in the first $\lambda_i$ columns of $s$, one in each.
:::

::: proof
Fix $i$. The first $i$ rows of $t$ hold $\lambda_1 + \dots + \lambda_i$ numbers. Column $c$ of $s$ holds at most one number from each row of $t$, so at most $i$ of these numbers. It also holds at most $\mu'_c$ numbers in all. Counting the boxes in the first $i$ rows of $\mu$ column by column gives $\sum_c \min(\mu'_c, i) = \mu_1 + \dots + \mu_i$. So
$$ \lambda_1 + \dots + \lambda_i \le \sum_c \min(\mu'_c, i) = \mu_1 + \dots + \mu_i . $$ {#eq:symr-row-column}
This proves part 1. Now let $\mu = \lambda$. Then both ends of @eq:symr-row-column are equal for each $i$. So for each $i$, column $c$ of $s$ holds exactly $\min(\lambda'_c, i)$ numbers from the first $i$ rows of $t$. Subtract the case $i - 1$: column $c$ holds a number from row $i$ of $t$ exactly when $\min(\lambda'_c, i) - \min(\lambda'_c, i - 1) = 1$, that is, when $i \le \lambda'_c$. This holds exactly when $c \le \lambda_i$.
:::

::: check chk:symr-dominance
1. Is $(3, 3) \trianglerighteq (4, 1, 1)'$? Compute $(4, 1, 1)'$ first.
2. Find a filling $s$ of $(2, 2)$ and a filling $t$ of $(3, 1)$ with no two numbers of a row of $t$ in a column of $s$, or show that there is none.
3. Show that $(n - 1, 1)$ dominates every partition of $n$ other than $(n)$.
:::
