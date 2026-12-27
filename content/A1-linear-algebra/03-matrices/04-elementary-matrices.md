---
title: Elementary matrices
---

Chapter 2 changed a matrix by [[row-operation|row operations]]. Each row operation is also a product: it is multiplication on the left by a matrix. This turns elimination into algebra with matrices, and it gives the main test for invertibility.

::: definition def:elementary-matrix (Elementary matrix)
An $n \times n$ **elementary matrix** is a matrix that one row operation makes from the identity $I_n$. There are three kinds:

1. $P_{ij}$, from $I$ by the swap $R_i \leftrightarrow R_j$;
2. $D_i(c)$, from $I$ by $R_i \to cR_i$ with $c \neq 0$;
3. $E_{ij}(c)$, from $I$ by $R_i \to R_i + cR_j$ with $i \neq j$.
:::

::: lean def:elementary-matrix
:::

For $n = 3$, three examples are
$$ P_{12} = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad D_2(5) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 5 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad E_{31}(-2) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ -2 & 0 & 1 \end{bmatrix}. $$

::: proposition prop:row-operation-product (A row operation is a product)
Let $A$ be an $n \times p$ matrix, and let $E$ be the elementary matrix that a row operation makes from $I_n$. Then the same row operation makes $EA$ from $A$.
:::

::: proof
By the row view of the product, row $i$ of $EA$ is row $i$ of $E$ times $A$. It is the combination of the rows of $A$ with the entries of row $i$ of $E$ as weights. For a row $i$ that the operation does not change, row $i$ of $E$ is $\mathbf{e}_i$, and row $i$ of $EA$ is row $i$ of $A$. For the swap, row $i$ of $P_{ij}$ is $\mathbf{e}_j$, so row $i$ of $P_{ij}A$ is row $j$ of $A$, and the other way round. For $D_i(c)$, row $i$ of $D_i(c)$ is $c\mathbf{e}_i$, which gives $c$ times row $i$ of $A$. For $E_{ij}(c)$, row $i$ is $\mathbf{e}_i + c\mathbf{e}_j$, which gives row $i$ of $A$ plus $c$ times row $j$ of $A$.
:::

::: lean prop:row-operation-product
:::

So to do a row operation, multiply on the left by its elementary matrix. Multiplication on the right acts on columns instead: $AE$ is the result of the same operation on the columns of $A$. For $E_{ij}(c)$ the roles of $i$ and $j$ are exchanged.

## The three elementary maps of the plane

In the plane, the three kinds are three simple maps. The swap $P_{12}$ is the reflection in the line $y = x$. The scaling $D_1(c)$ stretches along the $x$ axis by the factor $c$, and flips the plane when $c < 0$. The matrix $E_{12}(c)$ is a shear: it keeps the $x$ axis and slides each horizontal line by $c$ times its height. @fig:elementary-matrices shows the three maps.

::: figure fig:elementary-matrices {fig=a1-elementary-matrices width=1.0}
The three kinds of elementary matrices act on the grid and a house. (a) The swap $P_{12}$ reflects in the line $y = x$. (b) The scaling $D_1(2)$ stretches along the $x$ axis. (c) The matrix $E_{12}(1)$ shears to the right. Each map has an inverse of the same kind.
:::

## Inverses of elementary matrices

Chapter 2 showed that each row operation can be undone by a row operation of the same kind. In the language of matrices this says:
$$ P_{ij}^{-1} = P_{ij}, \qquad D_i(c)^{-1} = D_i(1/c), \qquad E_{ij}(c)^{-1} = E_{ij}(-c). $$ {#eq:elementary-inverses}
For example, $E_{ij}(-c)E_{ij}(c)$ is the result of $R_i \to R_i - cR_j$ on $E_{ij}(c)$, by @prop:row-operation-product. That operation undoes $R_i \to R_i + cR_j$ and gives $I$. So each elementary matrix is invertible, and its inverse is elementary.

## Elimination as a product

Row reduction of $A$ is a sequence of row operations. If they have the elementary matrices $E_1, E_2, \dots, E_k$ in this order, then by @prop:row-operation-product
$$ E_k \cdots E_2 E_1 A = R , $$ {#eq:elimination-product}
where $R$ is the reduced echelon form of $A$. The product $E = E_k \cdots E_1$ is invertible by @prop:inverse-product, and $EA = R$.

::: example ex:elimination-product (Elimination as a product)
Let $A = \begin{bmatrix} 2 & 1 \\ 6 & 4 \end{bmatrix}$. The operation $R_2 \to R_2 - 3R_1$ gives $\begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix}$. Then $R_1 \to R_1 - R_2$ gives $\begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$, and $R_1 \to \tfrac12 R_1$ gives $I$. So
$$ D_1(\tfrac12)\, E_{12}(-1)\, E_{21}(-3)\, A = I . $$
By @thm:one-sided-inverse, $A^{-1} = D_1(\tfrac12) E_{12}(-1) E_{21}(-3) = \begin{bmatrix} 2 & -\tfrac12 \\ -3 & 1 \end{bmatrix}$, which agrees with @eq:inverse-two. Undo each factor in the opposite order:
$$ A = E_{21}(3)\, E_{12}(1)\, D_1(2) . $$
So $A$ is a product of three elementary matrices: a stretch, a shear, and a second shear.
:::

The example works for each invertible matrix. This gives the main theorem of the section.

::: theorem thm:invertible-elementary (Invertible matrices)
For an $n \times n$ matrix $A$, these statements are equivalent:

1. $A$ is invertible;
2. the system $A\mathbf{x} = \mathbf{0}$ has only the solution $\mathbf{x} = \mathbf{0}$;
3. the reduced echelon form of $A$ is $I$;
4. $A$ is a product of elementary matrices.
:::

::: proof
From 1 to 2: $A\mathbf{x} = \mathbf{0}$ gives $\mathbf{x} = A^{-1}A\mathbf{x} = \mathbf{0}$. From 2 to 3: with no free variable, each of the $n$ columns has a pivot, so the reduced echelon form of the square matrix $A$ is $I$. From 3 to 4: by @eq:elimination-product, $E_k \cdots E_1 A = I$. Multiply on the left by $E_1^{-1} \cdots E_k^{-1}$ to get $A = E_1^{-1} \cdots E_k^{-1}$, a product of elementary matrices by @eq:elementary-inverses. From 4 to 1: elementary matrices are invertible, and so is a product of invertible matrices, by @prop:inverse-product.
:::

::: lean thm:invertible-elementary
:::

Read with @fig:elementary-matrices, statement 4 is a picture: each invertible map of the plane is a sequence of reflections, stretches and shears. Chapter 6 adds more statements to the list, and Chapter 7 adds one about the determinant.

::: pitfall pit:left-or-right
The order of the factors matters. In @eq:elimination-product the first row operation is $E_1$, and it stands next to $A$, on the far right of the product of the $E$s. Multiplication on the right by $E$ does a column operation, not a row operation.
:::

::: check chk:elementary-matrices
1. Write the $3 \times 3$ elementary matrix for $R_3 \to R_3 + 4R_1$, and its inverse.
2. Compute $P_{12} \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ and $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} P_{12}$. Which one swaps rows?
3. Write $\begin{bmatrix} 1 & 0 \\ 3 & 2 \end{bmatrix}$ as a product of elementary matrices.
:::
