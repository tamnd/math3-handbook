---
title: Matrices that nearly keep lengths
---

Suppose that two different $k$-sparse vectors $x$ and $z$ have nearly the same data. Then no method can tell them apart when there is noise. Their difference is $2k$-sparse. So a good matrix should not make a sparse vector much shorter, and for convenience we ask that it does not make it much longer either.

::: definition def:cpsr-isometry (Restricted isometry constant)
Let $A$ be an $m \times N$ matrix and $1 \le k \le N$. The **restricted isometry constant** $\delta_k$ of $A$ is the smallest number $\delta \ge 0$ with
$$ (1 - \delta) \lVert x \rVert^2 \le \lVert Ax \rVert^2 \le (1 + \delta) \lVert x \rVert^2 \quad \text{for all } k\text{-sparse } x \in \mathbb{K}^N . $$ {#eq:cpsr-isometry}
We say that $A$ has the **restricted isometry property** of order $k$ when $\delta_k$ is less than a bound that the context gives.
:::

::: lean def:cpsr-isometry
:::

A linear map with $\delta = 0$ in @eq:cpsr-isometry for all $x$ is an isometry. It has a null space $\{0\}$, so this is impossible for $m < N$. The condition is only for sparse $x$, hence the word *restricted*. The constants do not fall when the order grows: $\delta_1 \le \delta_2 \le \dots \le \delta_N$. The first one, $\delta_1$, compares the squared norms of the columns with $1$. If $\delta_{2k} < 1$, then two different $k$-sparse vectors never have the same data (@exr:cpsr-injective).

For a set $S$ of $k$ indices let $A_S$ hold the columns with indices in $S$. For nonzero vectors $x$ with support in $S$ the quotient $\frac{\lVert A x \rVert^2}{\lVert x \rVert^2}$ is the Rayleigh quotient of the matrix $A_S^* A_S$. So it runs from the smallest to the largest eigenvalue of this matrix (@thm:rayleigh for real matrices, and @eq:man-rayleigh-average for complex ones). Therefore $\delta_k$ is the largest distance from $1$ of an eigenvalue of the matrices $A_S^* A_S$ with $|S| = k$.

::: example ex:cpsr-tetrahedron (A matrix with 3 rows and 4 columns)
Let
$$ A = \frac{1}{\sqrt3} \begin{pmatrix} 1 & 1 & -1 & -1 \\ 1 & -1 & 1 & -1 \\ 1 & -1 & -1 & 1 \end{pmatrix} . $$
The columns are unit vectors from the center of a regular tetrahedron to its corners. The product of two different columns is $-\frac13$, so $\delta_1 = 0$ and $\mu = \frac13$. For a set $S$ of $s$ columns, $A_S^{\mathsf T} A_S = \frac43 I - \frac13 J$, where all entries of $J$ are $1$. Its eigenvalues are $\frac43 - \frac s3$ for the vector $(1, \dots, 1)$ and $\frac43$ for the vectors orthogonal to it.

For $s = 2$ they are $\frac23$ and $\frac43$, so $\delta_2 = \frac13$. For $s = 3$ they are $\frac13$ and $\frac43$, so $\delta_3 = \frac23$. For $s = 4$ the eigenvalue $0$ appears, and $\delta_4 = 1$. In every matrix with fewer rows than columns the eigenvalue $0$ appears at $s = N$, so $\delta_N \ge 1$.
:::

In the example $\delta_k = (k - 1)\mu$. In general this number is an upper bound.

::: proposition prop:cpsr-coherence (Isometry constants and coherence) {lean="none: the bound on the isometry constant needs the Gershgorin bound for the Gram matrix of the columns on a support, which Mathlib does not give in this form"}
Let the columns of $A$ have norm $1$, and let $\mu$ be the largest $|\langle a_i, a_j \rangle|$ with $i \ne j$. Then $\delta_k \le (k - 1) \mu$.
:::

The idea is to expand $\lVert Ax \rVert^2 = \sum_{i,j} \overline{x_i} x_j \langle a_i, a_j \rangle$. The terms with $i = j$ give $\lVert x \rVert^2$, and the others are at most $\mu |x_i| |x_j|$ in size. @exr:cpsr-coherence asks for the proof.

By the Welch bound (@prop:sprs-welch) the coherence is at least of order $\frac{1}{\sqrt m}$ when $N \ge 2m$. So the proposition can prove $\delta_{2k} < \frac13$ only for $k$ up to the order $\sqrt m$. Random matrices do much better, but one proves it in another way.

## Almost orthogonal images

An isometry keeps the inner products as well as the lengths. A matrix with a small isometry constant nearly keeps the products of sparse vectors.

::: lemma lem:cpsr-disjoint (Products of sparse vectors) {lean="none: the bound for products of sparse vectors needs the polarization identity with the isometry constant on the union of the supports, which has no short proof from Mathlib"}
Let $u, v \in \mathbb{K}^N$, and suppose that $\operatorname{supp} u \cup \operatorname{supp} v$ has at most $t$ elements. Then
$$ |\langle Au, Av \rangle - \langle u, v \rangle| \le \delta_t \lVert u \rVert \lVert v \rVert . $$ {#eq:cpsr-products}
In particular, if $u$ and $v$ have disjoint supports with $r$ and $s$ elements, then $|\langle Au, Av \rangle| \le \delta_{r+s} \lVert u \rVert \lVert v \rVert$.
:::

The proof writes the product of two vectors in terms of the squared norms of their sum and difference, and applies @eq:cpsr-isometry to both (@exr:cpsr-disjoint).

## What experiments say

We cannot compute $\delta_8$ for a matrix with $256$ columns from the definition, since there are $\binom{256}{8} \approx 4.1 \cdot 10^{14}$ sets $S$. A random search gives lower bounds. @fig:cpsr-isometry shows the extreme eigenvalues of $A_S^{\mathsf T} A_S$ for $1000$ random sets $S$. The matrix with $64$ rows is of the same kind as the one of @ex:cpsr-vector, but with other random entries. It stretches some $8$-sparse vectors by the factor $2.09$ in the squared norm. So $\delta_8 \ge 1.09$ for this matrix. With $128$ rows the search gives $\delta_8 \ge 0.77$.

::: figure fig:cpsr-isometry {fig=c6-cpsr-isometry width=0.85}
The largest and the smallest eigenvalue of $A_S^{\mathsf T} A_S$ for $1000$ random sets $S$ of $8$ columns, each sorted by size. The matrices have $256$ columns and $m$ rows of independent normal entries with the variance $\frac1m$.
:::

For the matrix of @ex:cpsr-vector such a search gives $\delta_8 \ge 1.1$, and still basis pursuit found the running vector from its $64$ measurements. The property asks for more than one good vector: it must hold for the worst set $S$. We shall find that it is a sufficient condition that we can prove, and that experiments succeed long before it holds.

::: check chk:cpsr-isometry
1. What is $\delta_1$ if the columns of $A$ have the norms $1$, $1$ and $\frac12$?
2. Let $c > 0$. How do the eigenvalues of $A_S^* A_S$ change when we replace $A$ by $cA$? Does the null space property change?
3. The matrix $A$ has $\delta_{2k} = 0.1$, and $x$ and $z$ are $k$-sparse with $\lVert Ax - Az \rVert \le 0.01$. How large can $\lVert x - z \rVert$ be?
:::
