---
title: The order of partial sums
---

The picture of @fig:majz-opening becomes a definition. We use the notation $x^\downarrow$ and $S_k(x)$ of @eq:majz-partial-sum.

::: definition def:majz-majorization (Majorization) {lean="none: Mathlib has sorted lists, but no order of partial sums on real lists"}
Let $x, y \in \mathbb{R}^n$. We say that $x$ is **majorized** by $y$, and write $x \prec y$, when
$$ S_k(x) \le S_k(y) \quad (k = 1, \dots, n - 1) \qquad \text{and} \qquad S_n(x) = S_n(y) . $$ {#eq:majz-majorization}
This relation is **majorization**. We also say that $y$ majorizes $x$.
:::

For $n = 1$ the condition says $x_1 = y_1$. The sums of the smallest entries give the same order. Since $x^\uparrow_1 + \dots + x^\uparrow_{n - k} = S_n(x) - S_k(x)$, the relation $x \prec y$ holds if and only if $S_n(x) = S_n(y)$ and
$$ x^\uparrow_1 + \dots + x^\uparrow_m \ge y^\uparrow_1 + \dots + y^\uparrow_m \qquad (m = 1, \dots, n - 1) . $$ {#eq:majz-smallest}

Two signs look alike in this book. Between two lists, $x \prec y$ is majorization. Between two Hermitian matrices the book writes $A \preceq B$, the Loewner order of Chapter 2: $B - A$ is positive semidefinite. The sign $\prec$ never stands between two matrices, and in this chapter the letters $x$, $y$, $u$, $a$, $b$ always stand for lists.

The sum $S_k(x)$ is also a maximum. For each set $I \subseteq \{1, \dots, n\}$ with $k$ elements, the sum $\sum_{i \in I} x_i$ is at most $S_k(x)$, since its $k$ terms are entries of $x$ and the $k$ largest entries give the largest sum. The set of the places of $x^\downarrow_1, \dots, x^\downarrow_k$ reaches $S_k(x)$. So
$$ S_k(x) = \max \Big\{ \sum_{i \in I} x_i : I \subseteq \{1, \dots, n\}, \ |I| = k \Big\} . $$ {#eq:majz-max-form}

::: proposition prop:majz-order (First properties) {lean="none: Mathlib has no majorization"}
Let $x, y, z \in \mathbb{R}^n$.

1. $x \prec x$, and if $x \prec y$ and $y \prec z$, then $x \prec z$.
2. If $P$ is a permutation matrix, then $Px \prec x$ and $x \prec Px$.
3. If $x \prec y$, then $y^\downarrow_n \le x_i \le y^\downarrow_1$ for each $i$.
4. If $x \prec y$, then $cx + d\mathbf{1} \prec cy + d\mathbf{1}$ for all real $c$ and $d$, where $\mathbf{1} = (1, \dots, 1)$.
5. Let $m = S_n(x)/n$ be the mean of the entries. Then $m\mathbf{1} \prec x$.
:::

::: proof
Part 1 follows from the definition, since $\le$ and $=$ are reflexive and transitive. For part 2, the entries of $Px$ are those of $x$ in another order, so $(Px)^\downarrow = x^\downarrow$ and all partial sums agree. For part 3, $S_1(x) \le S_1(y)$ says $x^\downarrow_1 \le y^\downarrow_1$, and @eq:majz-smallest with $m = 1$ says $x^\uparrow_1 \ge y^\uparrow_1$. Each entry of $x$ lies between $x^\uparrow_1$ and $x^\downarrow_1$.

For part 4, adding $d\mathbf{1}$ adds $kd$ to $S_k$ of both lists. For $c \ge 0$ the order of the entries stays, so $S_k(cx) = cS_k(x)$. For $c < 0$ the order turns over, so $S_k(cx) = c\,(x^\uparrow_1 + \dots + x^\uparrow_k)$, and @eq:majz-smallest gives $S_k(cx) \le S_k(cy)$.

For part 5, put $a = x^\downarrow$. Since $a$ is decreasing, the mean of its first $k$ entries is at least the mean of all its entries. Indeed, each of $a_1, \dots, a_k$ is at least $a_k$, and each of $a_{k + 1}, \dots, a_n$ is at most $a_k$, so
$$ (n - k)(a_1 + \dots + a_k) \ge k(n - k)a_k \ge k(a_{k + 1} + \dots + a_n) . $$
Add $k(a_1 + \dots + a_k)$ to both sides and divide by $n$. This gives $S_k(x) \ge km = S_k(m\mathbf{1})$, and the totals are both $nm$.
:::

By part 2, $x \prec Px \prec x$ for each permutation matrix $P$, so the relation is not antisymmetric on $\mathbb{R}^n$. @exr:majz-antisymmetric shows that $x \prec y$ and $y \prec x$ hold together only when $y$ is $x$ in another order. So $\prec$ is a partial order on the decreasing lists.

## Probability vectors

A probability vector is a list $p$ with $p_i \ge 0$ and $p_1 + \dots + p_n = 1$. Part 5 of the proposition gives $(1/n, \dots, 1/n) \prec p$. At the other end, $p \prec (1, 0, \dots, 0)$, since $S_k(p) \le 1 = S_k(1, 0, \dots, 0)$ for each $k \ge 1$. So among the probability vectors the even list is the least element and the point mass is the greatest. The order is far from total. For $u = (6, 1, 1)$ and $v = (5, 3, 0)$ we have $S_1(u) = 6 > 5 = S_1(v)$ but $S_2(u) = 7 < 8 = S_2(v)$, so neither list majorizes the other.

::: check chk:majz-order
1. Decide whether $(3, 3, 0) \prec (4, 1, 1)$, whether $(4, 1, 1) \prec (3, 3, 0)$, or neither.
2. Find all $t$ with $(t, 2 - t) \prec (2, 0)$.
3. Show that $x \prec y$ implies $-x \prec -y$.
:::
