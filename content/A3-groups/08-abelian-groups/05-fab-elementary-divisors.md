---
title: Elementary divisors
---

The invariant factors write a finite abelian group with as few cyclic factors as possible. There is a second normal form with as many factors as possible. It comes from the Chinese remainder theorem in the form of @thm:sdp-crt: $\mathbb{Z}/mn \cong \mathbb{Z}/m \times \mathbb{Z}/n$ when $\gcd(m, n) = 1$. The left panel of @fig:fab-crt-grid shows $\mathbb{Z}/12 \cong \mathbb{Z}/4 \times \mathbb{Z}/3$: the multiples $k(1, 1)$ visit every cell of the grid. In the right panel the same walk in $\mathbb{Z}/2 \times \mathbb{Z}/6$ returns to its start after 6 steps, since $\gcd(2, 6) = 2$, and this group is not cyclic.

::: figure fig:fab-crt-grid {fig=a3-fab-crt-grid width=0.85}
The multiples $k(1, 1)$ for $k = 0, 1, 2, \dots$, written in the cell $(k \bmod m, k \bmod n)$. (a) In $\mathbb{Z}/4 \times \mathbb{Z}/3$ they fill all 12 cells, so the group is cyclic. (b) In $\mathbb{Z}/2 \times \mathbb{Z}/6$ they fill only 6 cells.
:::

## Splitting by primes

Let $d = p_1^{a_1} \cdots p_k^{a_k}$ be the factorization of $d \geq 2$ into distinct primes (@thm:fundamental-theorem-arithmetic). The prime powers $p_i^{a_i}$ are pairwise coprime, so applying @thm:sdp-crt $k - 1$ times gives
$$ \mathbb{Z}/d \cong \mathbb{Z}/p_1^{a_1} \times \dots \times \mathbb{Z}/p_k^{a_k} . $$
For example, $\mathbb{Z}/360 \cong \mathbb{Z}/8 \times \mathbb{Z}/9 \times \mathbb{Z}/5$. If we split each invariant factor in this way, we get the following form.

::: corollary cor:fab-elementary (Prime power factors)
Every finite abelian group is isomorphic to a product of cyclic groups of prime power order,
$$ G \cong \mathbb{Z}/p_1^{a_1} \times \dots \times \mathbb{Z}/p_k^{a_k} , $$
where the primes $p_i$ need not be distinct. The list of the prime powers $p_i^{a_i}$ is determined by $G$, up to its order.
:::

::: proof
Split each factor $\mathbb{Z}/d_j$ of @thm:fab-structure as above. Uniqueness is @thm:fab-uniqueness below.
:::

::: lean cor:fab-elementary
:::

::: definition def:fab-elementary-divisors (Elementary divisors)
The prime powers $p_1^{a_1}, \dots, p_k^{a_k}$ of @cor:fab-elementary, listed with their repetitions, are the **elementary divisors** of $G$.
:::

For a prime $p$, the elements of $G$ whose order is a power of $p$ form the product of the factors $\mathbb{Z}/p_i^{a_i}$ with $p_i = p$. This subgroup has the largest power of $p$ that divides $|G|$ as its order, so it is the Sylow $p$-subgroup of $G$, and it is unique since $G$ is abelian. So a finite abelian group is the product of its Sylow subgroups, and it is enough to study abelian groups of prime power order.

## From one form to the other

From the invariant factors to the elementary divisors, factor each invariant factor into prime powers. The invariant factors $2, 6, 12$ give
$$ \mathbb{Z}/2 \times \mathbb{Z}/6 \times \mathbb{Z}/12 \cong \mathbb{Z}/2 \times (\mathbb{Z}/2 \times \mathbb{Z}/3) \times (\mathbb{Z}/4 \times \mathbb{Z}/3) , $$
with the elementary divisors $2, 2, 4, 3, 3$.

From the elementary divisors to the invariant factors, write the powers of each prime in a row, from the smallest to the largest, and push the rows to the right. The product of the last column is $d_t$, the product of the column before it is $d_{t-1}$, and so on. An empty place counts as $1$. For the elementary divisors $2, 2, 4, 3, 3$ we get

| prime | | | |
| --- | --- | --- | --- |
| 2 | 2 | 2 | 4 |
| 3 | | 3 | 3 |
| product | 2 | 6 | 12 |

and the invariant factors $2, 6, 12$ again. Each column divides the next, since each row grows to the right. @fig:fab-two-forms does this for the six abelian groups of order 72.

::: figure fig:fab-two-forms {fig=a3-fab-two-forms width=1.0}
The six abelian groups of order $72 = 2^3 \cdot 3^2$. In each table the top row holds the elementary divisors that are powers of 2, and the middle row those that are powers of 3. The bottom row holds the column products, which are the invariant factors $d_i$.
:::

## The elements killed by $p^j$

We now prove that the elementary divisors are determined by the group. The idea is to count elements. For an abelian group $G$ and an integer $m \geq 1$ put
$$ G[m] = \{ g \in G : mg = 0 \} . $$
It is a subgroup, and an isomorphism $G \to H$ maps $G[m]$ onto $H[m]$. So $|G[m]|$ depends only on the isomorphism class of $G$.

In $\mathbb{Z}/p^a$ an element $x$ satisfies $p^j x = 0$ exactly when $p^a$ divides $p^j x$. For $j \leq a$ this means that $p^{a - j}$ divides $x$, and there are $p^j$ such residues. For $j \geq a$ every $x$ qualifies. So
$$ |(\mathbb{Z}/p^a)[p^j]| = p^{\min(a, j)} . $$ {#eq:fab-killed}
In $\mathbb{Z}/q^b$ with a prime $q \neq p$, only $0$ is killed by $p^j$, since $p^j$ is a unit modulo $q^b$.

::: theorem thm:fab-uniqueness (Uniqueness of the elementary divisors)
Let $G$ be a finite abelian group with the elementary divisors $p^{a_1}, \dots, p^{a_k}$ for a prime $p$, together with elementary divisors that are powers of other primes. Then for every $j \geq 1$
$$ |G[p^j]| = p^{\min(a_1, j) + \dots + \min(a_k, j)} , $$
and the number of indices $i$ with $a_i \geq j$ is
$$ c_j = \log_p |G[p^j]| - \log_p |G[p^{j-1}]| . $$
So the exponents $a_1, \dots, a_k$ are determined by $G$, and so are the elementary divisors and the invariant factors.
:::

::: proof
In a product, $(g_1, \dots, g_l)$ is killed by $p^j$ exactly when each $g_i$ is. So $G[p^j]$ is the product of the subgroups $(\mathbb{Z}/q^b)[p^j]$ of the factors. By @eq:fab-killed and the remark after it, its order is $p^{\sum_i \min(a_i, j)}$. Now $\min(a_i, j) - \min(a_i, j - 1)$ is $1$ when $a_i \geq j$ and $0$ otherwise, which gives the formula for $c_j$. The numbers $c_1 \geq c_2 \geq \dots$ depend only on $G$. The exponent $j$ occurs among the $a_i$ exactly $c_j - c_{j+1}$ times. Doing this for each prime gives all the elementary divisors. The invariant factors of @thm:fab-structure split into these elementary divisors, and the rule of the previous subsection recovers them from the elementary divisors. So the invariant factors are determined as well.
:::

For example, the three abelian groups of order 8 are told apart by $|G[2]|$:

| $G$ | $\mathbb{Z}/8$ | $\mathbb{Z}/2 \times \mathbb{Z}/4$ | $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/2$ |
| --- | --- | --- | --- |
| $\lvert G[2] \rvert$ | 2 | 4 | 8 |
| $\lvert G[4] \rvert$ | 4 | 8 | 8 |

## Counting abelian groups

A *partition* of a positive integer $n$ is a way to write $n$ as a sum $a_1 + \dots + a_k$ of positive integers with $a_1 \geq a_2 \geq \dots \geq a_k$. Write $p(n)$ for the number of partitions of $n$. For example, $p(4) = 5$, from $4$, $3 + 1$, $2 + 2$, $2 + 1 + 1$ and $1 + 1 + 1 + 1$.

::: proposition prop:fab-count-p-power (Abelian groups of order $p^n$)
Let $p$ be a prime. The abelian groups of order $p^n$, up to isomorphism, correspond to the partitions of $n$: the partition $a_1 + \dots + a_k$ gives $\mathbb{Z}/p^{a_1} \times \dots \times \mathbb{Z}/p^{a_k}$. So there are $p(n)$ of them. If $n = p_1^{e_1} \cdots p_r^{e_r}$ with distinct primes $p_i$, then the number of abelian groups of order $n$ is $p(e_1) \cdots p(e_r)$.
:::

::: proof
By @cor:fab-elementary, an abelian group of order $p^n$ is a product of groups $\mathbb{Z}/p^{a_i}$ with $a_1 + \dots + a_k = n$. Sort the $a_i$ to get a partition. By @thm:fab-uniqueness, different partitions give groups that are not isomorphic. For general $n$, the group is the product of its Sylow subgroups, and these can be chosen independently, one abelian group of order $p_i^{e_i}$ for each $i$.
:::

The letter $p$ has two meanings here, a prime and the number of partitions; the argument of $p(\cdot)$ tells them apart. @fig:fab-partitions shows the seven partitions of 5 and the groups of order $p^5$. @fig:fab-count-orders shows the count for all orders up to 100. Every abelian group of square-free order is cyclic, and the tall bars belong to orders with a large power of a prime.

::: figure fig:fab-partitions {fig=a3-fab-partitions width=1.0}
The seven abelian groups of order $p^5$. A row of $a$ boxes stands for a factor $\mathbb{Z}/p^a$, and under each diagram are the orders of the factors.
:::

::: figure fig:fab-count-orders {fig=a3-fab-count-orders width=1.0}
The number of abelian groups of order $n$ for $n = 1, \dots, 100$. The bars of height 1, in grey, are the $n$ for which every abelian group of order $n$ is cyclic. The highest bar is $n = 64 = 2^6$, with $p(6) = 11$ groups.
:::

::: example ex:fab-order-72 (The abelian groups of order 72)
Since $72 = 2^3 \cdot 3^2$, there are $p(3) \, p(2) = 3 \cdot 2 = 6$ abelian groups of order 72. The partitions $3$, $2 + 1$ and $1 + 1 + 1$ give $\mathbb{Z}/8$, $\mathbb{Z}/4 \times \mathbb{Z}/2$ and $(\mathbb{Z}/2)^3$, and the partitions $2$ and $1 + 1$ give $\mathbb{Z}/9$ and $(\mathbb{Z}/3)^2$. The six groups and their invariant factors are:

| elementary divisors | invariant factors |
| --- | --- |
| $8, 9$ | $72$ |
| $8, 3, 3$ | $3, 24$ |
| $4, 2, 9$ | $2, 36$ |
| $4, 2, 3, 3$ | $6, 12$ |
| $2, 2, 2, 9$ | $2, 2, 18$ |
| $2, 2, 2, 3, 3$ | $2, 6, 6$ |

@fig:fab-two-forms shows the same six conversions.
:::

::: check chk:fab-elementary-divisors
1. Find the elementary divisors of $\mathbb{Z}/12 \times \mathbb{Z}/18$, and its invariant factors.
2. How many abelian groups of order 32 are there? List them.
3. Is $\mathbb{Z}/6 \times \mathbb{Z}/20$ isomorphic to $\mathbb{Z}/10 \times \mathbb{Z}/12$? Is it isomorphic to $\mathbb{Z}/2 \times \mathbb{Z}/60$?
:::
