---
title: The product rule
---

The determinant does not respect sums (@pit:det-sum), but it respects products. Before we prove this, we answer the first question of the chapter: which matrices have a nonzero determinant?

## Invertible matrices

::: theorem thm:det-invertible (The determinant decides invertibility)
A square matrix $A$ is invertible exactly when $\det A \neq 0$.
:::

::: proof
Gauss-Jordan reduction takes $A$ to its reduced echelon form $R$, and by @thm:det-elimination, $\det A$ is a nonzero number times $\det R$. If $A$ is invertible, then $R = I$ by @thm:invertible-elementary, and $\det A \neq 0$. If $A$ is not invertible, then $R \neq I$, so $R$ has a zero row and $\det R = 0$, and $\det A = 0$.
:::

::: lean thm:det-invertible
:::

This adds an eighth statement to the list of @thm:invertible-matrix: $A$ is invertible exactly when $\det A \neq 0$. A matrix with $\det A = 0$ is called [singular]{.idx}.

The rows of $A$ give a second reading. If $\det A = 0$, the parallelepiped on the rows is flat, and the map $\mathbf{x} \mapsto A\mathbf{x}$ squeezes the whole space into a smaller one, as @fig:singular-flat shows. This is the test that Chapter 1 promised for $n$ vectors $\mathbf{v}_1, \dots, \mathbf{v}_n$ in $\mathbb{R}^n$: they span $\mathbb{R}^n$ exactly when the matrix $A$ with these vectors as its columns has $\det A \neq 0$. Indeed, they span $\mathbb{R}^n$ exactly when $A\mathbf{x} = \mathbf{b}$ has a solution for each $\mathbf{b}$, which for a square matrix holds exactly when its echelon form has $n$ pivots, that is, when $A$ is invertible. By @prop:det-transpose the test works with the vectors as rows too.

::: figure fig:singular-flat {fig=a1-singular-flat width=0.95}
A singular matrix flattens space. (a) The unit cube. (b) Its image under $A = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 0 & 1 & 1 \end{bmatrix}$, whose third column is the sum of the first two, so that $\det A = 0$. The image of the cube is a flat hexagon in the plane through the columns, with volume 0.
:::

## The product rule

::: theorem thm:det-product (The product rule)
For $n \times n$ matrices $A$ and $B$,
$$ \det(AB) = \det A \, \det B . $$
If $A$ is invertible, then $\det(A^{-1}) = 1 / \det A$.
:::

::: proof
First let $A = E$ be an elementary matrix. By @prop:row-operation-product, $EB$ comes from $B$ by the row operation of $E$. This operation multiplies the determinant by $-1$, by $c$ or by $1$, which by @eq:det-elementary is $\det E$. So $\det(EB) = \det E \det B$.

Now let $A$ be invertible. By @thm:invertible-elementary, $A = E_1 E_2 \cdots E_k$ with elementary matrices $E_i$. Apply the first case $k$ times:
$$ \det(AB) = \det E_1 \det(E_2 \cdots E_k B) = \dots = \det E_1 \cdots \det E_k \det B . $$
The same steps with $B = I$ give $\det A = \det E_1 \cdots \det E_k$. So $\det(AB) = \det A \det B$.

Last, let $A$ be singular. Then $AB$ is singular too: if $AB$ had an inverse $C$, then $A(BC) = I$, and $A$ would be invertible by @thm:one-sided-inverse. By @thm:det-invertible both sides of the rule are 0.

For the inverse, $\det A \det A^{-1} = \det(AA^{-1}) = \det I = 1$.
:::

::: lean thm:det-product
:::

In pictures, the rule says that scale factors multiply. The map $B$ multiplies each area by $|\det B|$, and then $A$ multiplies each area by $|\det A|$. So "first $B$, then $A$", which is $AB$ by @thm:product-composition, multiplies each area by $|\det A| \, |\det B|$. @fig:product-rule shows this for two maps of the plane. @sec:volume-scaling proves that a matrix multiplies every area by the same factor $|\det A|$, which makes this reading exact. The signs multiply too: two maps that turn the plane over give a map that does not.

::: figure fig:product-rule {fig=a1-product-rule width=1.0}
Scale factors multiply. (a) The unit square, area 1. (b) Its image under $B = \begin{bmatrix} 1 & 0.5 \\ 0 & 2 \end{bmatrix}$, area $\det B = 2$. (c) The image of that under $A = \begin{bmatrix} 1.5 & 0 \\ 0.5 & 1 \end{bmatrix}$, area $\det A \det B = 1.5 \cdot 2 = 3$, which is $\det(AB)$.
:::

## Consequences

The rule gives several facts at once.

1. $\det(A^k) = (\det A)^k$ for each $k \ge 1$, and for negative $k$ when $A$ is invertible.
2. $\det(AB) = \det(BA)$, although in general $AB \neq BA$.
3. $\det(S^{-1}AS) = \det A$ for each invertible $S$. By @thm:change-of-basis, $S^{-1}AS$ is the matrix of the same map in another basis, so the determinant belongs to the map, not to the basis.
4. If $PA = LU$, then $\det P \det A = \det L \det U$. Here $\det L = 1$, since $L$ is triangular with ones on its diagonal, and $\det P = \pm 1$. This is the method of @sec:by-elimination again.
5. If $Q^{\mathsf T}Q = I$, then $(\det Q)^2 = \det Q^{\mathsf T} \det Q = 1$, so $\det Q = \pm 1$. Rotations have $\det = 1$ and reflections $\det = -1$.

For example, a matrix with $A^2 = 0$ has $(\det A)^2 = 0$, so it is singular. A matrix with $A^2 = A$ has $\det A = 0$ or $1$.

::: pitfall pit:product-square
The product rule is for square matrices of the same size. If $A$ is $2 \times 3$ and $B$ is $3 \times 2$, then $AB$ is $2 \times 2$ and $BA$ is $3 \times 3$, and the two determinants can differ. The matrix $BA$ has rank at most 2, so $\det(BA) = 0$, while $\det(AB)$ can be any number. Neither $A$ nor $B$ has a determinant.
:::

::: check chk:product-rule
1. $\det A = 3$ and $\det B = -2$ for two $4 \times 4$ matrices. Find $\det(AB)$, $\det(A^{-1}B)$, $\det(A^{\mathsf T}B^2)$ and $\det(2A)$.
2. Show that $\det(A^{\mathsf T}A) \ge 0$ for each square matrix $A$.
3. Is there a real $3 \times 3$ matrix with $A^2 = -I$? Use the determinant.
:::
