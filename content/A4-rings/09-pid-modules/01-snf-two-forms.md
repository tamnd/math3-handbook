---
title: Two Smith forms, one theorem
---

We start with two reductions from the earlier volumes, side by side. The first is over the ring $\mathbb{Q}[x]$, the second over $\mathbb{Z}$.

::: example ex:snf-two-reductions (Two reductions)
1. Let $A = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$, so that $xI - A = \begin{pmatrix} x - 2 & -1 \\ 0 & x - 2 \end{pmatrix}$ over $\mathbb{Q}[x]$. The entry of least degree is $-1$. Swap the columns, add $x - 2$ times row $1$ to row $2$, add $x - 2$ times column $1$ to column $2$, and change the sign of row $1$:
$$ \begin{pmatrix} -1 & x - 2 \\ x - 2 & 0 \end{pmatrix} \to \begin{pmatrix} -1 & x - 2 \\ 0 & (x - 2)^2 \end{pmatrix} \to \begin{pmatrix} -1 & 0 \\ 0 & (x - 2)^2 \end{pmatrix} \to \begin{pmatrix} 1 & 0 \\ 0 & (x - 2)^2 \end{pmatrix} . $$
2. Let $B = \begin{pmatrix} 4 & 6 \\ 6 & 4 \end{pmatrix}$ over $\mathbb{Z}$. The entry of least absolute value is $4$. Division gives $6 = 1 \cdot 4 + 2$, so subtract row $1$ from row $2$. The remainder $2$ is smaller than $4$, so swap the rows. Then subtract $2$ times row $1$ from row $2$, and add column $1$ to column $2$:
$$ \begin{pmatrix} 4 & 6 \\ 2 & -2 \end{pmatrix} \to \begin{pmatrix} 2 & -2 \\ 4 & 6 \end{pmatrix} \to \begin{pmatrix} 2 & -2 \\ 0 & 10 \end{pmatrix} \to \begin{pmatrix} 2 & 0 \\ 0 & 10 \end{pmatrix} . $$
:::

@fig:snf-two-forms puts the two results next to each other. In the first case $\mathbb{Q}[x]^2 / (xI - A)\mathbb{Q}[x]^2 \cong \mathbb{Q}[x]/((x - 2)^2)$, so the module $V_A$ of Chapter 8 is cyclic, and $A$ is similar to the companion matrix of $(x - 2)^2$. In the second case $\mathbb{Z}^2 / B\mathbb{Z}^2 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/10$, a group of order $20 = |\det B|$, as Chapter 8 found with @alg:modh-quotient-order.

::: figure fig:snf-two-forms {fig=a4-snf-two-forms width=0.9}
One reduction in two rings. Left: the matrix $xI - A$ over $\mathbb{Q}[x]$ and its Smith normal form $\operatorname{diag}(1, (x - 2)^2)$. Right: the integer matrix $B$ and its Smith normal form $\operatorname{diag}(2, 10)$. Under each matrix is the module that it presents.
:::

The two runs use the same three facts about the ring. Each nonzero element has a size: the degree of a polynomial, the absolute value of an integer. Division leaves a remainder of smaller size. And a unit, a nonzero constant or $\pm 1$, can be divided out to make the diagonal entries monic or positive. These are the properties of a Euclidean domain (@def:ufd-euclidean). The table lists the dictionary.

| | $\mathbb{Z}$ | $F[x]$ |
| --- | --- | --- |
| size of $a \neq 0$ | $\lvert a \rvert$ | $\deg a$ |
| units | $\pm 1$ | nonzero constants |
| chosen associate | $a > 0$ | $a$ monic |
| irreducible elements | primes $p$ | irreducible polynomials |
| a module | an abelian group | a space $V$ with an operator $T$ |
| a cyclic module | $\mathbb{Z}/(d)$ | $F[x]/(d)$, a companion matrix |
| presentation | relations among generators | $xI - A$ |

The chapter proves the theorem once for every principal ideal domain. A principal ideal domain need not have division with remainder: by Chapter 4, $\mathbb{Z}[\tfrac{1 + \sqrt{-19}}{2}]$ is a principal ideal domain that is not Euclidean. In its place we use Bézout's identity, which holds in every principal ideal domain (@prop:ufd-pid-bezout). For the Euclidean domains $\mathbb{Z}$ and $F[x]$ the algorithm with division remains the fast way to compute.

## Equivalent matrices

In this chapter $R$ is a principal ideal domain, unless we say otherwise. The next definition works over every commutative ring.

::: definition def:snf-equivalent (Equivalent matrices)
Let $R$ be a commutative ring. Two $n \times k$ matrices $A$ and $B$ over $R$ are *equivalent* when $B = PAQ$ for an invertible $n \times n$ matrix $P$ and an invertible $k \times k$ matrix $Q$ over $R$.
:::

::: lean def:snf-equivalent
:::

Equivalence is an equivalence relation, since the invertible matrices of each size form a group. By @prop:modh-free-matrices a square matrix over $R$ is invertible exactly when its determinant is a unit of $R$. By @prop:modh-change-presentation equivalent matrices present isomorphic modules. The converse is false: the $1 \times 1$ matrix $(2)$ and the $2 \times 2$ matrix $\operatorname{diag}(1, 2)$ both present $\mathbb{Z}/2$, and matrices of different sizes are never equivalent. @sec:snf-uniqueness finds the right invariant of the module.

The *elementary operations* on the rows of a matrix over $R$ are these:

1. swap two rows;
2. multiply a row by a unit of $R$;
3. add $c$ times one row to another row, for some $c \in R$.

Each of them is a product $EA$ with an invertible matrix $E$, and the elementary operations on the columns are products $AE$. So a sequence of elementary operations takes $A$ to an equivalent matrix. Over a principal ideal domain we need one more step, which works on two rows at once. It is the Bézout step of @sec:snf-smith.

::: check chk:snf-two-forms
1. Find the Smith normal form of $xI - A$ over $\mathbb{Q}[x]$ for $A = \begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix}$. Which module does it present?
2. Find the Smith normal form of $\begin{pmatrix} 6 & 4 \\ 4 & 6 \end{pmatrix}$ over $\mathbb{Z}$, and the order of the group that it presents.
3. Show that $\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ and $\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$ are equivalent over $\mathbb{Z}$. Show that over $\mathbb{Q}$ both are equivalent to the identity matrix, and that over $\mathbb{Z}$ neither is.
:::
