---
title: The Schur complement
---

The outer product form @eq:luc-outer leaves after one step the matrix $A_{22} - v w^{\mathsf T}/a_{11}$, and the blocked form @eq:luc-blocked leaves $A_{22} - L_{21} U_{12}$. Both are the same object, the Schur complement, and it explains why elimination keeps the good properties of a matrix.

## Definition and the block factorization

::: definition def:luc-schur-complement (Schur complement)
Let $A$ be an $n \times n$ matrix in the block form
$$ A = \begin{pmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{pmatrix} , $$
with $A_{11}$ of order $k$ and invertible. The **Schur complement** of $A_{11}$ in $A$ is the matrix of order $n - k$
$$ S = A_{22} - A_{21} A_{11}^{-1} A_{12} . $$ {#eq:luc-schur}
:::

For $k = 1$ the block $A_{11}$ is the number $a_{11}$, and $S$ is the matrix of @eq:luc-outer.

::: proposition prop:luc-schur-det (Block elimination)
Let $A$, $A_{11}$ and $S$ be as in @def:luc-schur-complement.

1. $A = \begin{pmatrix} I & 0 \\ A_{21} A_{11}^{-1} & I \end{pmatrix} \begin{pmatrix} A_{11} & A_{12} \\ 0 & S \end{pmatrix}$, and $\det A = \det A_{11} \cdot \det S$.
2. $A$ is invertible if and only if $S$ is, and then the block $(2, 2)$ of $A^{-1}$ is $S^{-1}$.
3. If elimination without pivoting runs $k$ steps on $A$ with nonzero pivots, then the active block after these $k$ steps is $S$.
:::

::: proof
1. Multiply out: the block $(2, 1)$ of the product is $A_{21} A_{11}^{-1} A_{11} = A_{21}$, and the block $(2, 2)$ is $A_{21} A_{11}^{-1} A_{12} + S = A_{22}$. The first factor is unit lower triangular in blocks, so its determinant is 1. The second is upper triangular in blocks, so its determinant is $\det A_{11} \det S$.
2. By part 1, $\det A = 0$ if and only if $\det S = 0$. If both are invertible, then $A^{-1}$ is the inverse of the second factor times the inverse of the first. The inverse of the second factor has $S^{-1}$ in its block $(2, 2)$ and 0 in its block $(2, 1)$. The inverse of the first is $\begin{pmatrix} I & 0 \\ -A_{21} A_{11}^{-1} & I \end{pmatrix}$. In the product, the block $(2, 2)$ is $0 \cdot 0 + S^{-1} I = S^{-1}$.
3. Each step of elimination applies @eq:luc-outer to the active block. After $k$ steps this gives
$$ A = \begin{pmatrix} L_{11} & 0 \\ L_{21} & I \end{pmatrix} \begin{pmatrix} U_{11} & U_{12} \\ 0 & \tilde{A}_{22} \end{pmatrix} , $$
where $L_{11}$ is unit lower triangular, $U_{11}$ is upper triangular with the $k$ nonzero pivots on its diagonal, and $\tilde{A}_{22}$ is the active block. Compare the blocks: $A_{11} = L_{11} U_{11}$, so $A_{11}$ is invertible, and $A_{12} = L_{11} U_{12}$, $A_{21} = L_{21} U_{11}$ and $A_{22} = L_{21} U_{12} + \tilde{A}_{22}$. Hence
$$ \tilde{A}_{22} = A_{22} - L_{21} U_{12} = A_{22} - (A_{21} U_{11}^{-1})(L_{11}^{-1} A_{12}) = A_{22} - A_{21} A_{11}^{-1} A_{12} = S . $$
:::

Part 3 says that elimination does not depend on the way it is grouped. Eliminate one column at a time or a block of $k$ columns at once, as the blocked algorithm does, and the same matrix remains. It also gives the pivots in terms of determinants. Let $A_k$ be the leading block of order $k$. By parts 1 and 3, $\det A_k$ is the product of the first $k$ pivots, so the pivot of step $k$ is $\det A_k / \det A_{k - 1}$. This is the formula on which Wilkinson built the bound @eq:luc-complete-bound.

Take the matrix
$$ A = \begin{pmatrix} 2 & 1 & 1 \\ 4 & 3 & 3 \\ 8 & 7 & 9 \end{pmatrix} . $$
The Schur complement of $a_{11} = 2$ is
$$ S_1 = \begin{pmatrix} 3 & 3 \\ 7 & 9 \end{pmatrix} - \frac{1}{2} \begin{pmatrix} 4 \\ 8 \end{pmatrix} \begin{pmatrix} 1 & 1 \end{pmatrix} = \begin{pmatrix} 1 & 1 \\ 3 & 5 \end{pmatrix} , $$
with $\det S_1 = 2$, so $\det A = 2 \cdot 2 = 4$. With $k = 2$, the block $A_{11} = \begin{pmatrix} 2 & 1 \\ 4 & 3 \end{pmatrix}$ has $A_{11}^{-1} \begin{pmatrix} 1 \\ 3 \end{pmatrix} = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$, and the Schur complement is $S_2 = 9 - (8, 7) \cdot (0, 1)^{\mathsf T} = 2$. It is also the Schur complement of the entry 1 in $S_1$, namely $5 - 3 \cdot 1 = 2$. @fig:luc-schur shows the chain. The test `TestSchur` computes both complements and the determinant.

::: figure fig:luc-schur {fig=c3-luc-schur width=0.95}
Elimination as a chain of Schur complements. The matrix $A$ of order 3 (left) has the pivot 2 (accent). Its Schur complement $S_1$ of order 2 (middle) has the pivot 1, and the Schur complement of that pivot is $S_2 = 2$ (right). The pivots $2$, $1$ and $2$ are the diagonal of $U$, and their product is $\det A = 4$.
:::

## What the Schur complement keeps

::: theorem thm:luc-schur-spd (Schur complements of positive definite matrices)
Let $A$ be symmetric and [[positive-definite|positive definite]], in the block form of @def:luc-schur-complement. Then $A_{11}$ is positive definite, hence invertible, and the Schur complement $S$ is symmetric and positive definite.
:::

::: proof
For $x \ne 0$ of length $k$, $x^{\mathsf T} A_{11} x$ is the quadratic form of $A$ at the vector $(x, 0)$, so it is positive. Since $A$ is symmetric, $A_{21} = A_{12}^{\mathsf T}$, and $S^{\mathsf T} = A_{22}^{\mathsf T} - A_{12}^{\mathsf T} A_{11}^{-\mathsf T} A_{21}^{\mathsf T} = S$. Let $y \ne 0$ have length $n - k$, and put $x = -A_{11}^{-1} A_{12} y$. Then
$$ \begin{pmatrix} x \\ y \end{pmatrix}^{\mathsf T} A \begin{pmatrix} x \\ y \end{pmatrix} = x^{\mathsf T} A_{11} x + 2 x^{\mathsf T} A_{12} y + y^{\mathsf T} A_{22} y = y^{\mathsf T} A_{21} A_{11}^{-1} A_{12} y - 2 y^{\mathsf T} A_{21} A_{11}^{-1} A_{12} y + y^{\mathsf T} A_{22} y , $$
which is $y^{\mathsf T} S y$. The vector $(x, y)$ is not 0, so $y^{\mathsf T} S y > 0$.
:::

With $k = 1$ the theorem gives the existence of the [[cholesky-factorization|Cholesky factorization]] again (@thm:cholesky): the pivot $a_{11}$ is positive, the Schur complement is positive definite, and induction does the rest. So elimination without pivoting never fails on a positive definite matrix, and every pivot is positive. The test `TestSchur` checks this on random positive definite matrices of order 12 for every $k$.

The same holds for diagonal dominance. C1 proved that one step of elimination keeps strict diagonal dominance by rows (@thm:dls-diagonal-dominance).

::: proposition prop:luc-dominance-kept (Schur complements of diagonally dominant matrices)
If $A$ is [[strictly-diagonally-dominant|strictly diagonally dominant]] by rows, then for every $k$ the block $A_{11}$ is invertible and the Schur complement of $A_{11}$ is strictly diagonally dominant by rows. The same holds by columns.
:::

::: proof
By @thm:dls-diagonal-dominance, elimination without pivoting runs $k$ steps with nonzero pivots, and each active block is strictly diagonally dominant by rows. By part 3 of @prop:luc-schur-det, $A_{11}$ is invertible and the active block after $k$ steps is $S$. For columns, apply this to $A^{\mathsf T}$: the Schur complement of $A_{11}^{\mathsf T}$ in $A^{\mathsf T}$ is $A_{22}^{\mathsf T} - A_{12}^{\mathsf T} A_{11}^{-\mathsf T} A_{21}^{\mathsf T} = S^{\mathsf T}$.
:::

The Schur complement returns in later chapters. A sparse direct solver eliminates groups of unknowns and passes the Schur complements up a tree, the multifrontal method of @sec:spm-nested-dissection. Domain decomposition eliminates the unknowns inside each subdomain and solves a Schur complement system on the interfaces. Both rely on @prop:luc-schur-det and @thm:luc-schur-spd.

::: check chk:luc-schur
1. Compute the Schur complement of $a_{11} = 4$ in $\begin{pmatrix} 4 & 2 \\ 2 & 5 \end{pmatrix}$, and the determinant from it.
2. Why is the Schur complement of a symmetric matrix symmetric?
3. If $A$ is positive definite of order 5, how many of the pivots of elimination without pivoting are positive?
:::
