---
title: Transpose and symmetric matrices
---

The rows and the columns of a matrix play two different parts in a product. The transpose exchanges them.

::: definition def:transpose (Transpose)
The **transpose** of an $m \times n$ matrix $A$ is the $n \times m$ matrix $A^{\mathsf T}$ with the entries
$$ (A^{\mathsf T})_{ij} = a_{ji} . $$
Row $i$ of $A^{\mathsf T}$ is column $i$ of $A$.
:::

::: lean def:transpose
:::

For example,
$$ \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}^{\mathsf T} = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}. $$
The transpose of a column vector $\mathbf{x}$ in $\mathbb{R}^n$ is a $1 \times n$ matrix, a row. With this notation the [[dot-product|dot product]] is a matrix product: $\mathbf{x}^{\mathsf T}\mathbf{y} = x_1y_1 + \dots + x_ny_n = \mathbf{x} \cdot \mathbf{y}$, where we read the $1 \times 1$ matrix as a number.

::: proposition prop:transpose-rules (Rules of the transpose)
When the sizes make each side defined, $(A^{\mathsf T})^{\mathsf T} = A$, $(A + B)^{\mathsf T} = A^{\mathsf T} + B^{\mathsf T}$, $(cA)^{\mathsf T} = cA^{\mathsf T}$, and $I^{\mathsf T} = I$.
:::

::: lean prop:transpose-rules
:::

Each rule holds entry by entry. The rule for the product reverses the order, as the rule for the inverse does.

::: proposition prop:transpose-product (Transpose of a product)
If $A$ is $m \times n$ and $B$ is $n \times p$, then $(AB)^{\mathsf T} = B^{\mathsf T} A^{\mathsf T}$. If $A$ is invertible, so is $A^{\mathsf T}$, and $(A^{\mathsf T})^{-1} = (A^{-1})^{\mathsf T}$.
:::

::: proof
The entry $(i, j)$ of $(AB)^{\mathsf T}$ is the entry $(j, i)$ of $AB$, which is $\sum_k a_{jk}b_{ki}$. The entry $(i, j)$ of $B^{\mathsf T}A^{\mathsf T}$ is $\sum_k (B^{\mathsf T})_{ik}(A^{\mathsf T})_{kj} = \sum_k b_{ki}a_{jk}$, the same sum. For the second claim, transpose $AA^{-1} = I$ to get $(A^{-1})^{\mathsf T}A^{\mathsf T} = I^{\mathsf T} = I$, and use @thm:one-sided-inverse.
:::

::: lean prop:transpose-product
:::

The first rule moves a matrix across the dot product. For $\mathbf{x}$ in $\mathbb{R}^n$ and $\mathbf{y}$ in $\mathbb{R}^m$,
$$ (A\mathbf{x}) \cdot \mathbf{y} = (A\mathbf{x})^{\mathsf T}\mathbf{y} = \mathbf{x}^{\mathsf T}A^{\mathsf T}\mathbf{y} = \mathbf{x} \cdot (A^{\mathsf T}\mathbf{y}) . $$ {#eq:transpose-dot}
This identity is the reason the transpose matters. It returns in Chapter 10 for projections and in Chapter 11 for least squares.

## Symmetric and skew-symmetric matrices

::: definition def:symmetric-matrix (Symmetric matrix)
A square matrix $A$ is **symmetric** when $A^{\mathsf T} = A$, that is, $a_{ij} = a_{ji}$ for all $i$ and $j$. It is [skew-symmetric]{.idx} when $A^{\mathsf T} = -A$.
:::

::: lean def:symmetric-matrix
:::

A symmetric matrix is a mirror image of itself in its diagonal:
$$ \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix} \text{ is symmetric}, \qquad \begin{bmatrix} 0 & 3 \\ -3 & 0 \end{bmatrix} \text{ is skew-symmetric}. $$
The diagonal of a skew-symmetric matrix is zero, since $a_{ii} = -a_{ii}$. Each square matrix is the sum of a symmetric and a skew-symmetric matrix:
$$ A = \tfrac12 (A + A^{\mathsf T}) + \tfrac12 (A - A^{\mathsf T}) , $$
and @exr:symmetric-split asks you to show that these two parts are unique.

Symmetric matrices come from many sources. Examples are the table of distances between cities, the adjacency matrix of a road network in @sec:walks, and the second derivatives of a function of several variables. Chapter 12 shows that a symmetric matrix has a full set of perpendicular directions that it only stretches.

## The matrix A transpose A

For any $m \times n$ matrix $A$, the $n \times n$ matrix $A^{\mathsf T}A$ is symmetric, because $(A^{\mathsf T}A)^{\mathsf T} = A^{\mathsf T}(A^{\mathsf T})^{\mathsf T} = A^{\mathsf T}A$ by @prop:transpose-product. Its entry $(i, j)$ is $\mathbf{a}_i \cdot \mathbf{a}_j$, the dot product of columns $i$ and $j$ of $A$. Its diagonal holds the squared lengths $\|\mathbf{a}_i\|^2$. By @eq:transpose-dot,
$$ \mathbf{x} \cdot (A^{\mathsf T}A\mathbf{x}) = (A\mathbf{x}) \cdot (A\mathbf{x}) = \|A\mathbf{x}\|^2 \ge 0 . $$
This number is zero only when $A\mathbf{x} = \mathbf{0}$. So $A^{\mathsf T}A$ and $A$ have the same solutions of the homogeneous system: $A^{\mathsf T}A\mathbf{x} = \mathbf{0}$ gives $\|A\mathbf{x}\|^2 = 0$, so $A\mathbf{x} = \mathbf{0}$.

::: example ex:gram (The matrix of dot products)
Let $A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix}$, with columns $\mathbf{a}_1 = (1, 1, 0)$ and $\mathbf{a}_2 = (0, 1, 1)$. Then
$$ A^{\mathsf T}A = \begin{bmatrix} \mathbf{a}_1 \cdot \mathbf{a}_1 & \mathbf{a}_1 \cdot \mathbf{a}_2 \\ \mathbf{a}_2 \cdot \mathbf{a}_1 & \mathbf{a}_2 \cdot \mathbf{a}_2 \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}, \qquad AA^{\mathsf T} = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 1 \end{bmatrix}. $$
Both are symmetric, and they have different sizes. The angle between the columns has $\cos\theta = 1/(\sqrt2\sqrt2) = \tfrac12$, so $\theta = 60^\circ$.
:::

::: pitfall pit:transpose-order
$(AB)^{\mathsf T}$ is $B^{\mathsf T}A^{\mathsf T}$, not $A^{\mathsf T}B^{\mathsf T}$. For a $2 \times 3$ matrix $A$ and a $3 \times 4$ matrix $B$, the product $A^{\mathsf T}B^{\mathsf T}$ is not even defined.
:::

::: pitfall pit:symmetric-product
The product of two symmetric matrices is in general not symmetric. $(AB)^{\mathsf T} = B^{\mathsf T}A^{\mathsf T} = BA$, and this is $AB$ only when $A$ and $B$ commute.
:::

::: check chk:transpose
1. Write the transpose of $\begin{bmatrix} 1 & 0 & 2 \\ 3 & -1 & 4 \end{bmatrix}$.
2. Show that $A + A^{\mathsf T}$ is symmetric for each square matrix $A$.
3. For $\mathbf{u} = (1, 2)$, compute the $2 \times 2$ matrix $\mathbf{u}\mathbf{u}^{\mathsf T}$ and the number $\mathbf{u}^{\mathsf T}\mathbf{u}$.
:::
