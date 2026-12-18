---
title: Abelian groups from relations
---

## From relations to invariant factors

An abelian group is often given by generators and relations. Take generators $e_1, e_2$ and the relations
$$ 2e_1 + 2e_2 = 0, \qquad -2e_1 + 4e_2 = 0 . $$
Write each relation as a column of coefficients. The group is $G = \mathbb{Z}^2 / A\mathbb{Z}^2$ with
$$ A = \begin{pmatrix} 2 & -2 \\ 2 & 4 \end{pmatrix} , $$
since the elements $a_1e_1 + a_2e_2$ that the relations force to be $0$ are the integer combinations of the columns. Here $\Delta_1 = 2$ and $\Delta_2 = \det A = 12$, so the Smith normal form is $\operatorname{diag}(2, 6)$ and $G \cong \mathbb{Z}/2 \oplus \mathbb{Z}/6$. @fig:pidm-relations draws the lattice $A\mathbb{Z}^2$ inside $\mathbb{Z}^2$. Its basis cell has area $|\det A| = 12$, and it holds $12$ points of $\mathbb{Z}^2$, one for each element of $G$.

::: figure fig:pidm-relations {fig=a6-pidm-relations width=0.9}
Left: the lattice $\mathbb{Z}^2$, with the points of $A\mathbb{Z}^2$ spanned by the relations $(2, 2)$ and $(-2, 4)$ marked. The cell spanned by the two relations is tinted, and its $12$ points, counted with one corner, are the elements of $G = \mathbb{Z}^2 / A\mathbb{Z}^2$. Right: the same $12$ elements as a grid of $2 \times 6$ cells, the group $\mathbb{Z}/2 \oplus \mathbb{Z}/6$ that the Smith normal form gives.
:::

The steps for any finitely generated abelian group are these.

1. Choose generators $e_1, \dots, e_n$, and write each relation $\sum_i a_i e_i = 0$ as a column $(a_1, \dots, a_n)$. Put the $k$ columns into an $n \times k$ matrix $A$.
2. Find the Smith normal form $\operatorname{diag}(d_1, \dots, d_r, 0, \dots)$ of $A$, with $d_i > 0$.
3. Read off $G \cong \mathbb{Z}/d_1 \oplus \dots \oplus \mathbb{Z}/d_r \oplus \mathbb{Z}^{n - r}$ by @eq:pidm-presented, and drop the summands with $d_i = 1$.

The remaining $d_i$ are the invariant factors of @cor:snf-abelian-groups, and $n - r$ is the rank. For the three matrices of @sec:pidm-by-hand this gives $\mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/12$, then $\mathbb{Z}/3$, then $\mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/36$. When $A$ is square with $\det A \neq 0$, the group is finite of order $|\det A|$, as in @prop:fab-index-det.

## The abelian groups of order 360

By @cor:snf-abelian-groups, part 3, a finite abelian group is a direct sum of cyclic groups of prime power order, and these orders are fixed by the group. So the abelian groups of order $p^e$ correspond to the partitions of $e$, and for $n = p_1^{e_1} \cdots p_s^{e_s}$ we choose one partition for each prime.

::: proposition prop:pidm-count-360 (The abelian groups of order 360)
There are exactly six abelian groups of order $360 = 2^3 \cdot 3^2 \cdot 5$ up to isomorphism. Their invariant factors are
$$ [360], \quad [3, 120], \quad [2, 180], \quad [6, 60], \quad [2, 2, 90], \quad [2, 6, 30] , $$
and the numbers of their elements of order $2$ and of order $3$ are, in this order, $(1, 2)$, $(1, 8)$, $(3, 2)$, $(3, 8)$, $(7, 2)$ and $(7, 8)$. So these two numbers tell the six groups apart.
:::

::: proof
The exponent $3$ of $2$ has the three partitions $3$, $2 + 1$ and $1 + 1 + 1$. The exponent $2$ of $3$ has two, $2$ and $1 + 1$, and the exponent $1$ of $5$ has one. This gives $3 \cdot 2 \cdot 1 = 6$ groups. For the elementary divisors $2^2, 2, 3, 3, 5$, say, @thm:snf-elementary puts the largest power of each prime into the last invariant factor and the next ones into the factor before it: $d_2 = 4 \cdot 3 \cdot 5 = 60$ and $d_1 = 2 \cdot 3 = 6$. The other five lists come the same way.

In $\mathbb{Z}/d$ the equation $px = 0$, for a prime $p$, has $\gcd(p, d)$ solutions: $x$ must be a multiple of $d/\gcd(p, d)$. In $G = \mathbb{Z}/d_1 \oplus \dots \oplus \mathbb{Z}/d_t$ the solutions are the tuples of solutions, so there are $p^m$ of them, where $m$ is the number of $d_i$ divisible by $p$. The elements of order $p$ are these solutions other than $0$, so there are $p^m - 1$ of them. For $p = 2$ the six lists have $m = 1, 1, 2, 2, 3, 3$, and for $p = 3$ they have $m = 1, 2, 1, 2, 1, 2$.
:::

@fig:pidm-groups-360 lays out the six groups. The number $m$ in the proof is the number of parts of the partition for $p$. So the counts of elements of prime order see only the numbers of parts, and in general they do not tell groups apart: $\mathbb{Z}/4 \oplus \mathbb{Z}/4$ and $\mathbb{Z}/2 \oplus \mathbb{Z}/8$ both have $3$ elements of order $2$. The solutions of $4x = 0$ tell these two apart: the first group has $16$ of them and the second $8$.

::: figure fig:pidm-groups-360 {fig=a6-pidm-groups-360 width=0.95}
The six abelian groups of order $360$, in the order of @prop:pidm-count-360. Each group chooses a partition of $3$ for the prime $2$ and a partition of $2$ for the prime $3$, drawn as columns of boxes with the largest part first, one row for each prime; the prime $5$ adds one box to the first column. The invariant factors are the products down the columns. The two numbers under each group count its elements of order $2$ and of order $3$.
:::

The cyclic group $\mathbb{Z}/360$ has $\varphi(360) = 360 \cdot \tfrac{1}{2} \cdot \tfrac{2}{3} \cdot \tfrac{4}{5} = 96$ elements of order $360$. The other five groups have none, since in $\mathbb{Z}/d_1 \oplus \dots \oplus \mathbb{Z}/d_t$ every element $x$ satisfies $d_t x = 0$, and $d_t < 360$ when $t \geq 2$. This gives another proof that $\mathbb{Z}/360$ is the only cyclic one.

::: check chk:pidm-abelian
1. Find the group with generators $e_1, e_2, e_3$ and the relations $2e_1 = 0$, $4e_2 = 0$, $6e_3 = 0$, $e_1 + e_2 + e_3 = 0$.
2. List the invariant factors of the abelian groups of order $16$.
3. How many elements of order $2$ does $\mathbb{Z}/2 \oplus \mathbb{Z}/6 \oplus \mathbb{Z}/30$ have, and how many of order $5$?
:::
