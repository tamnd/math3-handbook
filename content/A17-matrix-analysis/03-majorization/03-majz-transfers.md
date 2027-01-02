---
title: Transfers and doubly stochastic matrices
---

A transfer of @sec:majz-opening changes two entries and keeps their sum. In matrix form it is an average of the identity and an exchange.

::: definition def:majz-t-transform (T-transform) {lean="none: Mathlib has permutation matrices and convex combinations, but no name for this matrix"}
Let $1 \le j < k \le n$ and $0 \le t \le 1$, and let $P_{jk}$ be the permutation matrix that exchanges the entries $j$ and $k$ of a list. The matrix
$$ T = tI + (1 - t)P_{jk} $$
is a **T-transform**. It replaces the entries $y_j$ and $y_k$ of $y$ by $ty_j + (1 - t)y_k$ and $(1 - t)y_j + ty_k$, and it keeps the other entries.
:::

For $t = 1$ the T-transform is $I$, and for $t = 0$ it is the exchange $P_{jk}$. A square matrix is doubly stochastic when its entries are $\ge 0$ and each of its rows and each of its columns has the sum $1$. Each permutation matrix is doubly stochastic, and so is each T-transform. With $\mathbf{1} = (1, \dots, 1)$ the sums say $D\mathbf{1} = \mathbf{1}$ and $\mathbf{1}^{\mathsf T}D = \mathbf{1}^{\mathsf T}$. So a product $DE$ of doubly stochastic matrices is doubly stochastic.

## The lemma on transfers

::: lemma lem:majz-transfers (Transfers) {lean="none: Mathlib has no majorization"}
Let $x, y \in \mathbb{R}^n$ with $x \prec y$.

1. Let $x$ and $y$ be decreasing. Then there are T-transforms $T_1, \dots, T_r$ with $r \le n - 1$ and $x = T_r \cdots T_1 y$. Each list $y^{(m)} = T_m \cdots T_1 y$ is decreasing, and $x \prec y^{(m)} \prec y^{(m - 1)}$, where $y^{(0)} = y$. The step $T_m$ acts on two places $j < k$ where $y^{(m - 1)}$ differs from $x$, and after it at least one of these two places agrees with $x$ and no later step changes it.
2. In general, there are T-transforms $T_1, \dots, T_r$ with $r \le 2n - 2$ and $x = T_r \cdots T_1 y$. Here some $T_m$ can be exchanges, and each list $T_m \cdots T_1 y$ is majorized by $y$ and majorizes $x$.

If $x = y$, both forms hold with $r = 0$ and the empty product $I$. For $n = 1$ we have $x = y$ and $r = 0$.
:::

::: proof
Part 1. Let $x$ and $y$ be decreasing with $x \prec y$ and $x \ne y$. Let $j$ be the largest index with $y_j > x_j$. It exists: if $y_i \le x_i$ for all $i$, the equal totals force $y = x$. Let $k$ be the smallest index $k > j$ with $y_k < x_k$. To see that $k$ exists, note that $y_i \le x_i$ for $i > j$ and that the totals are equal, so
$$ \sum_{i > j} (x_i - y_i) = \sum_{i \le j} (y_i - x_i) = S_j(y) - S_j(x) \ge 0 . $$
If all terms on the left were $0$, then $S_j(y) = S_j(x)$ and $S_{j - 1}(y) = S_j(y) - y_j < S_j(x) - x_j = S_{j - 1}(x)$. This is false for $j = 1$, where both sides are $0$, and it is against $x \prec y$ for $j > 1$. So some $i > j$ has $y_i < x_i$, and $k$ exists.

For $j < i < k$ we have $y_i = x_i$, by the choice of $j$ and $k$. So
$$ y_j > x_j \ge x_k > y_k . $$
Put $\delta = \min(y_j - x_j, \; x_k - y_k) > 0$ and $t = 1 - \delta/(y_j - y_k)$. Then $0 \le t < 1$, and the T-transform $T_1 = tI + (1 - t)P_{jk}$ gives the list $y'$ with $y'_j = y_j - \delta$, $y'_k = y_k + \delta$ and $y'_i = y_i$ otherwise.

The list $y'$ is decreasing: $y'_j \le y_j \le y_{j - 1}$ and $y'_k \ge y_k \ge y_{k + 1}$, and $y'_j \ge x_j \ge x_k \ge y'_k$. If $j + 1 < k$, also $y'_j \ge x_j \ge x_{j + 1} = y_{j + 1}$ and $y_{k - 1} = x_{k - 1} \ge x_k \ge y'_k$.

We check $x \prec y' \prec y$. For $i < j$ and $i \ge k$ we have $S_i(y') = S_i(y)$, and for $j \le i < k$ we have $S_i(y') = S_i(y) - \delta$. For these $i$, the places $j + 1, \dots, i$ carry equal entries in $x$ and $y$, so
$$ S_i(y') - S_i(x) = S_{j - 1}(y) - S_{j - 1}(x) + (y_j - \delta - x_j) \ge 0 . $$
So $x \prec y'$, and $y' \prec y$ since its partial sums are at most those of $y$ with the same total.

By the choice of $\delta$, the place $j$ or the place $k$ now agrees with $x$, and the places that agreed before still agree. Repeat with $y'$ in place of $y$. Each later step acts at two places where the current list differs from $x$, so it never changes a place that agrees. The process stops when the list is $x$. Let $N_m$ be the number of places where $y^{(m)}$ differs from $x$. Then $N_0 \le n$ and $N_m \le N_{m - 1} - 1$. A list with the same total as $x$ that differs from $x$ differs in at least two places, so $N_{r - 1} \ge 2$. Hence $2 \le N_{r - 1} \le n - (r - 1)$, and $r \le n - 1$.

Part 2. Let $Q$ and $R$ be permutation matrices with $x = Qx^\downarrow$ and $y^\downarrow = Ry$. By part 1, $x^\downarrow = T_s \cdots T_1 y^\downarrow$ with $s \le n - 1$, so
$$ x = QT_s \cdots T_1 Ry = (QT_sQ^{-1}) \cdots (QT_1Q^{-1}) \, (QR) \, y . $$
If $Q$ sends the place $j$ to $\pi(j)$, then $QP_{jk}Q^{-1}$ is the exchange of the places $\pi(j)$ and $\pi(k)$, so each $QT_iQ^{-1}$ is a T-transform. The permutation matrix $QR$ is a product of at most $n - 1$ exchanges. Each exchange puts the right entry in one more place, and when $n - 1$ places are right, the last one is right too. So $r \le 2n - 2$. Each list on the way is a permutation of a list $y^{(m)}$ of part 1, or a permutation of $y$, so it lies between $x$ and $y$ by @prop:majz-order.
:::

The bound $n - 1$ is reached for $x = (1/n, \dots, 1/n)$ and $y = (1, 0, \dots, 0)$. A T-transform makes at most one more entry nonzero: it changes only two entries, and if both are zero they stay zero. The list $y$ has one nonzero entry and $x$ has $n$, so at least $n - 1$ steps are needed. We do not claim that $2n - 2$ in part 2 is the least number.

## Majorization and doubly stochastic matrices

::: theorem thm:majz-doubly-stochastic (Doubly stochastic matrices) {lean="none: Mathlib has doubly stochastic matrices, but no majorization"}
Let $x, y \in \mathbb{R}^n$. Then $x \prec y$ if and only if $x = Dy$ for some doubly stochastic $n \times n$ matrix $D$. If $x \prec y$, then $D$ can be taken as a product of at most $2n - 2$ T-transforms, and of at most $n - 1$ when $x$ and $y$ are decreasing.
:::

::: proof
If $x \prec y$, then @lem:majz-transfers gives $x = T_r \cdots T_1 y$, and the product of T-transforms is doubly stochastic.

Conversely, let $x = Dy$ with $D = (d_{ij})$ doubly stochastic. Let $R$ be a permutation matrix with $b = Ry$ decreasing. Then $x = (DR^{-1})b$, and $DR^{-1}$ is doubly stochastic, so we may assume that $y = b$ is decreasing. The total is $\mathbf{1}^{\mathsf T}x = \mathbf{1}^{\mathsf T}Db = \mathbf{1}^{\mathsf T}b$. Fix $1 \le k \le n - 1$ and a set $I$ with $k$ elements, and put $w_j = \sum_{i \in I} d_{ij}$. Then $0 \le w_j \le 1$, since the column $j$ has entries $\ge 0$ and the sum $1$, and $\sum_j w_j = k$, since each row has the sum $1$. Now
$$ \begin{aligned} \sum_{i \in I} x_i - \sum_{j \le k} b_j &= \sum_j w_jb_j - \sum_{j \le k} b_j \\ &= \sum_{j \le k} (b_j - b_k)(w_j - 1) + \sum_{j > k} (b_j - b_k)w_j + b_k \Big( \sum_j w_j - k \Big) . \end{aligned} $$ {#eq:majz-weights}
For $j \le k$ the factors $b_j - b_k \ge 0$ and $w_j - 1 \le 0$. For $j > k$ the factors $b_j - b_k \le 0$ and $w_j \ge 0$. The last term is $0$. So $\sum_{i \in I} x_i \le S_k(b) = S_k(y)$, and @eq:majz-max-form gives $S_k(x) \le S_k(y)$.
:::

::: example ex:majz-opening-steps (The opening example again)
For $y = (7, 3, 2, 0)$ and $x = (4, 4, 2, 2)$ the proof of part 1 first takes $j = 1$, the only place with $y_j > x_j$, and $k = 2$. Then $\delta = \min(3, 1) = 1$ and $t = 1 - 1/4 = 3/4$, and the new list is $(6, 4, 2, 0)$. Next $j = 1$ again, and $k = 4$, since the place 3 agrees. Then $\delta = \min(2, 2) = 2$ and $t = 1 - 2/6 = 2/3$. These are the two transfers of @sec:majz-opening, and $r = 2 \le 3$.
:::

::: check chk:majz-transfers
1. Write the T-transform with $j = 1$, $k = 3$ and $t = 1/2$ as a $3 \times 3$ matrix, and apply it to $(5, 3, 1)$.
2. Run the proof of part 1 for $x = (2, 2, 0)$ and $y = (4, 0, 0)$. How many steps does it take?
3. Show that a product of two T-transforms need not be a T-transform. Try the T-transforms with $t = 1/2$ on the places $(1, 2)$ and $(2, 3)$.
:::
