---
title: Reading the decomposition
---

A singular value decomposition holds the answers to most questions of the first chapters. The rank, bases of the four subspaces, the determinant and the inverse can all be read from the three factors.

::: theorem thm:svd-rank (The SVD and the four subspaces)
Let $A = U\Sigma V^{\mathsf T}$ be a singular value decomposition of the $m \times n$ matrix $A$, with $r$ positive singular values. Then $r$ is the rank of $A$, and

1. $\mathbf{v}_1, \dots, \mathbf{v}_r$ is an orthonormal basis of the row space $C(A^{\mathsf T})$;
2. $\mathbf{v}_{r+1}, \dots, \mathbf{v}_n$ is an orthonormal basis of the null space $N(A)$;
3. $\mathbf{u}_1, \dots, \mathbf{u}_r$ is an orthonormal basis of the column space $C(A)$;
4. $\mathbf{u}_{r+1}, \dots, \mathbf{u}_m$ is an orthonormal basis of the left null space $N(A^{\mathsf T})$.
:::

::: proof
Since $V$ is orthogonal, $AV = U\Sigma$ gives $A\mathbf{v}_i = \sigma_i\mathbf{u}_i$ for each $i$, with $\sigma_i = 0$ for $i > r$. In the same way $A^{\mathsf T} = V\Sigma^{\mathsf T}U^{\mathsf T}$ gives $A^{\mathsf T}\mathbf{u}_i = \sigma_i\mathbf{v}_i$, again with $\sigma_i = 0$ for $i > r$.

The vectors $A\mathbf{v}_1, \dots, A\mathbf{v}_n$ span $C(A)$, and they are $\sigma_1\mathbf{u}_1, \dots, \sigma_r\mathbf{u}_r$ and zeros. So $\mathbf{u}_1, \dots, \mathbf{u}_r$ span $C(A)$, and being orthonormal they are independent. This proves item 3 and $r = \operatorname{rank} A$. The same argument with $A^{\mathsf T}$ proves item 1.

The vectors $\mathbf{v}_{r+1}, \dots, \mathbf{v}_n$ lie in $N(A)$ and are orthonormal, so they are independent. Their number is $n - r$, which is $\dim N(A)$ by @thm:rank-nullity. So they are a basis of $N(A)$, which is item 2. Item 4 is item 2 for $A^{\mathsf T}$, whose null space has dimension $m - r$.
:::

::: lean thm:svd-rank
:::

The theorem gives orthonormal bases of all four subspaces at once, and it pairs them. @fig:svd-subspaces is the picture of the fundamental subspaces from Chapter 5 with the bases drawn in. The matrix $A$ sends the basis vector $\mathbf{v}_i$ of the row space to $\sigma_i$ times the basis vector $\mathbf{u}_i$ of the column space. In these bases, the restriction of $A$ to the row space is the diagonal matrix $\Sigma_r$, and the rest of $\mathbb{R}^n$ goes to zero. The orthogonality of row space and null space from @prop:fundamental-orthogonality is visible as the orthogonality of the columns of $V$.

::: figure fig:svd-subspaces {fig=a1-svd-subspaces width=0.9}
The four subspaces with the bases of @thm:svd-rank. The right singular vectors $\mathbf{v}_1, \dots, \mathbf{v}_r$ span the row space and $\mathbf{v}_{r+1}, \dots, \mathbf{v}_n$ span the null space. The left singular vectors split $\mathbb{R}^m$ in the same way. $A$ takes $\mathbf{v}_i$ to $\sigma_i\mathbf{u}_i$, $A^{\mathsf T}$ takes $\mathbf{u}_i$ back to $\sigma_i\mathbf{v}_i$, and both send the other basis vectors to zero.
:::

::: example ex:svd-subspaces
For the tall matrix $B$ of @ex:svd-tall, the rank is 2 and $N(B) = \{\mathbf{0}\}$, since both columns of $V$ belong to positive singular values. The column space is the plane spanned by $\mathbf{u}_1 = (2, 1, 1)/\sqrt6$ and $\mathbf{u}_2 = (0, 1, -1)/\sqrt2$, and the left null space is the line through $\mathbf{u}_3 = (1, -1, -1)/\sqrt3$. A vector $\mathbf{b}$ lies in $C(B)$ exactly when $\mathbf{u}_3 \cdot \mathbf{b} = 0$, that is $b_1 = b_2 + b_3$.
:::

## A sum of rank-one pieces

The reduced form @eq:svd-reduced writes $A$ as a sum of $r$ matrices of rank one,
$$ A = \sigma_1\mathbf{u}_1\mathbf{v}_1^{\mathsf T} + \sigma_2\mathbf{u}_2\mathbf{v}_2^{\mathsf T} + \dots + \sigma_r\mathbf{u}_r\mathbf{v}_r^{\mathsf T} . $$ {#eq:svd-rank-one-sum}
Each piece $\mathbf{u}_i\mathbf{v}_i^{\mathsf T}$ is an outer product of two unit vectors, so all its entries are at most 1 in size, and the factor $\sigma_i$ says how much the piece weighs. The pieces are orthogonal to each other in two ways: their columns lie in the orthogonal lines through the $\mathbf{u}_i$, and their rows in the orthogonal lines through the $\mathbf{v}_i$.

For the running example the two pieces are
$$ \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix} = 3\sqrt5\,\frac{1}{\sqrt{20}}\begin{bmatrix} 1 & 1 \\ 3 & 3 \end{bmatrix} + \sqrt5\,\frac{1}{\sqrt{20}}\begin{bmatrix} 3 & -3 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 1.5 & 1.5 \\ 4.5 & 4.5 \end{bmatrix} + \begin{bmatrix} 1.5 & -1.5 \\ -0.5 & 0.5 \end{bmatrix} . $$
The first piece is the larger one. Dropping the second gives a matrix of rank one, with an error of size $\sqrt5$ in two norms, as @sec:low-rank shows.

The partial sums $A_k = \sigma_1\mathbf{u}_1\mathbf{v}_1^{\mathsf T} + \dots + \sigma_k\mathbf{u}_k\mathbf{v}_k^{\mathsf T}$ are matrices of rank $k$. @fig:rank-one-sum shows them for an $8 \times 8$ matrix of zeros and ones, drawn as a picture of a window. Its rows take only three patterns, so its rank is 3, and three pieces rebuild it exactly. The first piece already gives the rough shape. This is the idea behind the compression of pictures in @sec:image-compression.

::: figure fig:rank-one-sum {fig=a1-rank-one-sum width=0.95}
Top row: the three pieces $\sigma_i\mathbf{u}_i\mathbf{v}_i^{\mathsf T}$ of an $8 \times 8$ matrix $A$ of rank 3, drawn as pictures with dark for large entries. Bottom row: the partial sums $A_1$, $A_2$ and $A_3 = A$. Each piece is an outer product, so it is constant along lines of the same row or column pattern.
:::

## Determinant, inverse and powers

For a square matrix $A = U\Sigma V^{\mathsf T}$, the determinant is $\det A = \det U \det\Sigma \det V$, and $\det U$ and $\det V$ are $\pm 1$. So
$$ |\det A| = \sigma_1\sigma_2\cdots\sigma_n . $$ {#eq:svd-det}
The volume factor of @fig:svd-opening is the product of the stretches, because rotations and reflections do not change volume. For the running example, $\det A = 15 = 3\sqrt5 \cdot \sqrt5$.

The matrix $A$ is invertible when all $n$ singular values are positive, and then
$$ A^{-1} = V\Sigma^{-1}U^{\mathsf T} = \frac{1}{\sigma_1}\mathbf{v}_1\mathbf{u}_1^{\mathsf T} + \dots + \frac{1}{\sigma_n}\mathbf{v}_n\mathbf{u}_n^{\mathsf T} . $$ {#eq:svd-inverse}
The roles of $\mathbf{u}$ and $\mathbf{v}$ switch, and the largest stretch of $A^{-1}$ is $1/\sigma_n$. A small singular value of $A$ means a large inverse. @sec:norms turns this into a measure of sensitivity, and @sec:pseudoinverse extends the formula to all matrices.

The SVD does not give powers in the way the spectral decomposition does: $A^2 = U\Sigma V^{\mathsf T}U\Sigma V^{\mathsf T}$, and $V^{\mathsf T}U$ is not the identity in general. It does give the products $A^{\mathsf T}A = V\Sigma^{\mathsf T}\Sigma V^{\mathsf T}$ and $AA^{\mathsf T} = U\Sigma\Sigma^{\mathsf T}U^{\mathsf T}$. These are spectral decompositions of the two symmetric matrices, with the eigenvalues $\sigma_i^2$ and zeros.

::: check chk:svd-reading
1. A $5 \times 3$ matrix has the singular values 4, 2, 0. What are the dimensions of its four subspaces?
2. Which columns of $U$ and $V$ in @ex:svd-tall give a basis of the left null space of $B$, and which of the null space?
3. A $3 \times 3$ matrix has the singular values 5, 2, 0.1. What is $|\det A|$, and what is the largest singular value of $A^{-1}$?
:::
