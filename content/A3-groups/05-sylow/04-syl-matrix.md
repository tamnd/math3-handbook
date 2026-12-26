---
title: Sylow subgroups of matrix groups
---

The general linear groups over finite fields give Sylow subgroups that you can write down. For a prime $p$, let $\mathbb{F}_p$ be $\mathbb{Z}/p$ with the sum and product of classes. It is a field: the rules of arithmetic hold for classes because they hold for integers, and each nonzero class has an inverse, since every nonzero class lies in $U(p)$ (@def:grp-units-mod-n). The field $\mathbb{F}_2$ of A1 is the case $p = 2$. Linear algebra over $\mathbb{F}_p$ works as over $\mathbb{R}$: a matrix is invertible exactly when its columns are linearly independent (@thm:invertible-matrix, with the same proof), and $\mathbb{F}_p^n$ has $p^n$ vectors.

## The order of GL_n(F_p)

::: proposition prop:syl-gl-order (The order of the general linear group)
For a prime $p$ and $n \geq 1$,
$$ |\mathrm{GL}_n(\mathbb{F}_p)| = (p^n - 1)(p^n - p)(p^n - p^2) \cdots (p^n - p^{n-1}) . $$ {#eq:syl-gl-order}
:::

::: proof
A matrix is invertible exactly when its $n$ columns are linearly independent. We count the ways to choose them one at a time. Suppose that the first $i$ columns $\mathbf{v}_1, \dots, \mathbf{v}_i$ are independent. Then the combinations $c_1 \mathbf{v}_1 + \dots + c_i \mathbf{v}_i$ are distinct for distinct weights, so their span has exactly $p^i$ vectors. The columns $\mathbf{v}_1, \dots, \mathbf{v}_{i+1}$ are independent exactly when $\mathbf{v}_{i+1}$ lies outside this span. So there are $p^n - p^i$ choices for column $i + 1$, for each $i$ from 0 to $n - 1$.
:::

::: lean prop:syl-gl-order
:::

For example, $|\mathrm{GL}_2(\mathbb{F}_2)| = 3 \cdot 2 = 6$, as in Chapter 1, and
$$ |\mathrm{GL}_2(\mathbb{F}_3)| = 8 \cdot 6 = 48, \qquad |\mathrm{GL}_3(\mathbb{F}_2)| = 7 \cdot 6 \cdot 4 = 168, \qquad |\mathrm{GL}_2(\mathbb{F}_5)| = 24 \cdot 20 = 480 . $$

Take out the factor $p^i$ from each term: $p^n - p^i = p^i (p^{n-i} - 1)$. The second factor is not a multiple of $p$, so the largest power of $p$ that divides $|\mathrm{GL}_n(\mathbb{F}_p)|$ is
$$ p^{0 + 1 + \dots + (n - 1)} = p^{n(n-1)/2} . $$
This is the order of a Sylow $p$-subgroup. Look for a subgroup with this many elements: there are $n(n-1)/2$ entries above the diagonal of an $n \times n$ matrix.

## The unitriangular group

::: definition def:syl-unitriangular (Unitriangular matrices)
An $n \times n$ matrix is upper unitriangular when its entries below the diagonal are 0 and its entries on the diagonal are 1. The **unitriangular group** $U_n(\mathbb{F})$ is the set of the upper unitriangular $n \times n$ matrices over a field $\mathbb{F}$, with the matrix product.
:::

::: lean def:syl-unitriangular
:::

::: proposition prop:syl-unitriangular (A Sylow subgroup of $\mathrm{GL}_n$)
$U_n(\mathbb{F})$ is a subgroup of $\mathrm{GL}_n(\mathbb{F})$. Over $\mathbb{F}_p$ it has $p^{n(n-1)/2}$ elements, so it is a Sylow $p$-subgroup of $\mathrm{GL}_n(\mathbb{F}_p)$.
:::

::: proof
Let $A$ and $B$ be upper unitriangular. The entry $(AB)_{ij} = \sum_l a_{il} b_{lj}$ has a nonzero term only when $i \leq l \leq j$. So it is 0 when $i > j$, and it is $a_{ii} b_{ii} = 1$ when $i = j$. Hence $AB$ is upper unitriangular. Write $A = I + N$, where $N$ has zeros on and below the diagonal. By the same count of terms, the entry $(N^j)_{il}$ is 0 unless $l \geq i + j$, so $N^n = 0$. Hence
$$ (I + N)(I - N + N^2 - \dots + (-1)^{n-1} N^{n-1}) = I + (-1)^{n-1} N^n = I , $$
so $A$ is invertible, and its inverse $I - N + N^2 - \dots + (-1)^{n-1} N^{n-1}$ is upper unitriangular. So $U_n(\mathbb{F})$ is a subgroup. Over $\mathbb{F}_p$ each of the $n(n-1)/2$ entries above the diagonal takes $p$ values.
:::

By @thm:syl-second every Sylow $p$-subgroup of $\mathrm{GL}_n(\mathbb{F}_p)$ is a conjugate $g U_n(\mathbb{F}_p) g^{-1}$. In the language of A1, it is the set of the matrices that are unitriangular in the basis given by the columns of $g$.

For $n = 3$ and $p = 3$ the group $U_3(\mathbb{F}_3)$ has 27 elements
$$ M(a, b, c) = \begin{bmatrix} 1 & a & c \\ 0 & 1 & b \\ 0 & 0 & 1 \end{bmatrix} , \qquad a, b, c \in \mathbb{F}_3 , $$
which you can draw as the points of a 3 by 3 by 3 box (@fig:syl-heisenberg). This is the group of @exr:act-heisenberg. Its center is the set of the three matrices $M(0, 0, c)$.

::: figure fig:syl-heisenberg {fig=a3-syl-heisenberg width=0.55}
The 27 matrices $M(a, b, c)$ of $U_3(\mathbb{F}_3)$ as the points of a box. The three large points on the vertical line $a = b = 0$ form the center. $U_3(\mathbb{F}_3)$ is a Sylow 3-subgroup of $\mathrm{GL}_3(\mathbb{F}_3)$, whose order is $26 \cdot 24 \cdot 18 = 11232 = 27 \cdot 416$.
:::

::: example ex:syl-gl-counts (Counting Sylow subgroups of matrix groups)
1. $\mathrm{GL}_2(\mathbb{F}_3)$ has order $48 = 16 \cdot 3$, and $U_2(\mathbb{F}_3)$ is the subgroup of order 3 of the matrices $\begin{bmatrix} 1 & b \\ 0 & 1 \end{bmatrix}$. These fix each vector on the line through $(1, 0)$. A Sylow 3-subgroup $gU_2g^{-1}$ fixes the vectors of the line through the first column of $g$, and different lines give different subgroups. $\mathbb{F}_3^2$ has $8/2 = 4$ lines through the origin, so $n_3 = 4$. Indeed $4$ divides 16 and $4 \equiv 1 \pmod 3$.
2. $\mathrm{GL}_3(\mathbb{F}_2)$ has order $168 = 8 \cdot 3 \cdot 7$. The program of @sec:syl-conjugacy, run on its action on the 7 nonzero vectors of $\mathbb{F}_2^3$, finds $n_2 = 21$, $n_3 = 28$ and $n_7 = 8$. Check them against @thm:syl-third: $21$ divides 21 and is odd, $28$ divides 56 and $28 \equiv 1 \pmod 3$, and $8$ divides 24 and $8 \equiv 1 \pmod 7$.
:::

The count of $n_7$ in the second example gives $8 \cdot 6 = 48$ elements of order 7, since two subgroups of order 7 meet only in $e$. @sec:syl-not-simple uses counts of this kind.

::: check chk:syl-matrix
1. Find $|\mathrm{GL}_2(\mathbb{F}_7)|$ and the order of its Sylow 7-subgroups.
2. Show that $U_2(\mathbb{F}_p)$ is isomorphic to $\mathbb{Z}/p$.
3. What is the order of a Sylow 2-subgroup of $\mathrm{GL}_4(\mathbb{F}_2)$?
:::
