---
title: Shifted hyperplanes
---

Move some hyperplanes of the braid arrangement to parallel positions, or add parallel copies. The new arrangement is in general no longer central, and its intersection poset is hard to see. The finite field method of @sec:har-finite-field still finds its characteristic polynomial, by a count of seatings at a round table. In this section $n \ge 1$, and $p$ is a prime.

::: definition def:har-shi (Shi and Catalan arrangements) {lean="none: Mathlib has `AffineSubspace` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
The **Shi arrangement** $\mathcal{S}_n$ in $\mathbb{Q}^n$ consists of the $n(n-1)$ hyperplanes $x_i - x_j = 0$ and $x_i - x_j = 1$ for $1 \le i < j \le n$. The **Catalan arrangement** $\mathcal{C}_n$ in $\mathbb{Q}^n$ consists of the $3 \binom{n}{2}$ hyperplanes $x_i - x_j = -1$, $x_i - x_j = 0$ and $x_i - x_j = 1$ for $1 \le i < j \le n$.
:::

The same equations define arrangements in $\mathbb{R}^n$. By @lem:har-minors, a matrix with rational entries has the same rank over $\mathbb{Q}$ and over $\mathbb{R}$. With @cor:consistency and @eq:har-whitney, the two arrangements have the same characteristic polynomial.

## The Shi arrangement

Put the $p$ elements $0, 1, \dots, p - 1$ of $\mathbb{F}_p$ as $p$ seats around a round table, in this order in the clockwise direction. The seat after $p - 1$ is $0$, so the seat after the seat $s$ is always $s + 1$ in $\mathbb{F}_p$. A point $x \in \mathbb{F}_p^n$ puts the person $i$ on the seat $x_i$, for $i = 1, \dots, n$.

::: theorem thm:har-shi (Shi arrangement) {lean="none: Mathlib has `ZMod` and `Finset.card` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
For each $n \ge 1$,
$$ \chi(\mathcal{S}_n, t) = t \, (t - n)^{n - 1} . $$ {#eq:har-shi}
:::

::: proof
Let $p > n$. Let $X$ be the set of the points of $\mathbb{F}_p^n$ on no hyperplane of the reduced arrangement. A point $x$ lies in $X$ exactly when two conditions hold. First, no two persons share a seat. Second, if $i < j$, then the person $i$ does not sit directly after the person $j$, since $x_i \neq x_j + 1$. So in each run of occupied seats without an empty seat between them, the persons increase in the clockwise direction.

Let $x \in X$ and $\alpha = x_1$. The seat $\alpha - 1$ is empty, since a person $j$ on it would have $j > 1$ and $x_1 = x_j + 1$. There are $p - n \ge 1$ empty seats. Call them $s_1 = \alpha - 1, s_2, \dots, s_{p - n}$ in the clockwise order from $s_1$. Let $B_k$ be the set of the persons on the seats after $s_k$ and before the next empty seat. Then $B_1, \dots, B_{p-n}$ are disjoint sets with the union $[n]$, some of them empty, and $1 \in B_1$.

Conversely, let $\alpha \in \mathbb{F}_p$, and let $B_1, \dots, B_{p-n}$ be disjoint sets with the union $[n]$ and $1 \in B_1$. Start at the seat $\alpha - 1$ and go clockwise. Leave a seat empty, seat the persons of $B_1$ in increasing order, leave a seat empty, seat $B_2$ in increasing order, and so on up to $B_{p-n}$. This uses $(p - n) + n = p$ seats, so it fills the table exactly once. Inside each run the persons increase, so the point is in $X$. The person $1$ is the least person of $B_1$, so $x_1 = \alpha$.

The two maps are inverse to each other. So $\lvert X \rvert$ is the number of pairs: $p$ choices of $\alpha$, and $p - n$ choices of a block for each of the persons $2, \dots, n$. This gives $\lvert X \rvert = p \, (p - n)^{n - 1}$. By @thm:har-finite-field, $\lvert X \rvert = \chi(\mathcal{S}_n, p)$ for all large primes $p$. Two polynomials that agree at infinitely many primes are equal.
:::

In @fig:har-seats the point is $x = (0, 4, 1)$, and the blocks are $B_1 = \{1, 3\}$, $B_2 = \emptyset$, $B_3 = \{2\}$ and $B_4 = \emptyset$. For $n = 2$ the formula gives $t (t - 2)$. This is right: $\mathcal{S}_2$ consists of the two parallel lines $x_1 - x_2 = 0$ and $x_1 - x_2 = 1$. For $n = 3$ the counts for $p = 5, 7, 11$ are $5 \cdot 2^2 = 20$, $7 \cdot 4^2 = 112$ and $11 \cdot 8^2 = 704$.

::: figure fig:har-seats {fig=d13-har-seats width=0.45}
A point of $X$ in the proof of @thm:har-shi, for $p = 7$, $n = 3$ and $\alpha = 0$. The seven seats $0, \dots, 6$ go around the table in the clockwise direction. The persons $1$ and $3$ sit on the seats $0$ and $1$, and the person $2$ on the seat $4$. The seats $6, 2, 3, 5$ are the empty seats $s_1, s_2, s_3, s_4$.
:::

At $t = -1$ the formula gives $(-1)^n \chi(\mathcal{S}_n, -1) = (n + 1)^{n - 1}$. By @thm:cayley-formula, this number also counts the trees with the vertex set $\{1, \dots, n + 1\}$. For $n = 3$ it is $16$, and @fig:har-shi shows $16$ pieces.

## The Catalan arrangement

::: proposition prop:har-catalan (Catalan arrangement) {lean="none: Mathlib has `ZMod` and `Finset.card` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
For each $n \ge 1$,
$$ \chi(\mathcal{C}_n, t) = t \, (t - n - 1)(t - n - 2) \cdots (t - 2n + 1) , $$ {#eq:har-catalan}
with $n - 1$ factors after the factor $t$.
:::

::: proof
Let $p > 2n$, and let $X$ be the set of the points of $\mathbb{F}_p^n$ on no hyperplane of the reduced arrangement. Then $x \in X$ exactly when no two persons share a seat and no two persons sit on two adjacent seats. Let $x \in X$. Go clockwise from the person $1$. The other persons come in some order $j_2, \dots, j_n$, and there is a gap of $g_k \ge 1$ empty seats after each of the $n$ persons. The gaps have the sum $p - n$.

Conversely, a seat $\alpha$ for the person $1$, an order of $2, \dots, n$ and gaps $g_1, \dots, g_n \ge 1$ with the sum $p - n$ give exactly one point of $X$. There are $p$ seats $\alpha$ and $(n - 1)!$ orders. Since $n \le p - n$, @cor:sel-positive gives $\binom{p - n - 1}{n - 1}$ choices of the gaps. So
$$ \lvert X \rvert = p \, (n - 1)! \binom{p - n - 1}{n - 1} = p \, (p - n - 1)(p - n - 2) \cdots (p - 2n + 1) . $$
As in the proof of @thm:har-shi, @thm:har-finite-field gives @eq:har-catalan.
:::

At $t = -1$, @eq:har-catalan gives $(-1)^n \chi(\mathcal{C}_n, -1) = (n + 2)(n + 3) \cdots (2n) = (2n)! / (n + 1)!$. By @thm:catalan-formula this is $n! \, C_n$, where $C_n$ is the Catalan number, and this explains the name. For $n = 3$ it is $30$.

::: figure fig:har-shi {fig=d13-har-shi width=0.95}
The arrangements $\mathcal{S}_3$ (left) and $\mathcal{C}_3$ (right), drawn in the plane $x_1 + x_2 + x_3 = 0$ of $\mathbb{R}^3$. The lines $x_i = x_j$ of the braid arrangement are drawn thick. The Shi lines cut the plane into $16$ pieces, and the Catalan lines into $30$ pieces.
:::

::: check chk:har-deformations

1. Find $\chi(\mathcal{C}_2, t)$ directly from the three lines of $\mathcal{C}_2$, and compare it with @eq:har-catalan.
2. Let $n \ge 2$ be a prime, and let $p = n$. Show that no point of $\mathbb{F}_p^n$ lies on no hyperplane of the reduced Shi arrangement, and compare with @eq:har-shi at $t = n$.
3. In @fig:har-seats, let the persons $2$ and $3$ change seats. Is the new point in $X$? If so, find its blocks.
:::
