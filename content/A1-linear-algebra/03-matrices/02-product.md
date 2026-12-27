---
title: The product
---

Do one map of the plane and then another. The result is again a map that keeps sums and multiples, so by @rem:every-linear-map it has a matrix. This section finds that matrix. We call it the product of the two matrices, and the whole rule for the product follows from this one idea.

## The product as composition

Let $B$ be an $n \times p$ matrix and $A$ an $m \times n$ matrix. The map of $B$ takes $\mathbb{R}^p$ to $\mathbb{R}^n$, and the map of $A$ takes $\mathbb{R}^n$ to $\mathbb{R}^m$. So we can do $B$ first and $A$ second: $\mathbf{x} \mapsto A(B\mathbf{x})$. By @eq:columns-images, column $j$ of the matrix of this map is the image of $\mathbf{e}_j$, which is $A(B\mathbf{e}_j) = A\mathbf{b}_j$.

::: definition def:matrix-product (Matrix product)
Let $A$ be an $m \times n$ matrix and $B$ an $n \times p$ matrix with columns $\mathbf{b}_1, \dots, \mathbf{b}_p$. The **matrix product** $AB$ is the $m \times p$ matrix with the columns $A\mathbf{b}_1, \dots, A\mathbf{b}_p$:
$$ AB = \begin{bmatrix} A\mathbf{b}_1 & A\mathbf{b}_2 & \cdots & A\mathbf{b}_p \end{bmatrix}. $$
The product is defined only when the number of columns of $A$ is equal to the number of rows of $B$.
:::

::: lean def:matrix-product
:::

::: theorem thm:product-composition (The product is the composition)
Let $A$ be an $m \times n$ matrix and $B$ an $n \times p$ matrix. For each $\mathbf{x}$ in $\mathbb{R}^p$,
$$ (AB)\mathbf{x} = A(B\mathbf{x}). $$
So the map of $AB$ is the map of $B$ followed by the map of $A$.
:::

::: proof
Write $\mathbf{x} = x_1\mathbf{e}_1 + \dots + x_p\mathbf{e}_p$. Then $B\mathbf{x} = x_1\mathbf{b}_1 + \dots + x_p\mathbf{b}_p$. The map of $A$ keeps sums and multiples by @prop:mulvec-linear, so
$$ A(B\mathbf{x}) = x_1 A\mathbf{b}_1 + \dots + x_p A\mathbf{b}_p . $$
The right side is the combination of the columns of $AB$ with the weights $x_1, \dots, x_p$, which is $(AB)\mathbf{x}$.
:::

::: lean thm:product-composition
:::

Read $AB$ from right to left: $B$ acts first. This order is the same as in $f(g(x))$, where $g$ acts first.

## Four ways to compute a product

The definition gives the product column by column. Three other ways come from the same numbers in a different order, and each is useful. Let $A$ be $m \times n$ and $B$ be $n \times p$.

1. *Entries.* The entry in row $i$ and column $j$ of $AB$ is row $i$ of $A$ times column $j$ of $B$:
$$ (AB)_{ij} = a_{i1}b_{1j} + a_{i2}b_{2j} + \dots + a_{in}b_{nj} = \sum_{k=1}^{n} a_{ik} b_{kj} . $$ {#eq:product-entry}
This is the dot product of row $i$ of $A$ with column $j$ of $B$.
2. *Columns.* Column $j$ of $AB$ is $A\mathbf{b}_j$, a combination of the columns of $A$ with the entries of $\mathbf{b}_j$ as weights. This is the definition.
3. *Rows.* Row $i$ of $AB$ is row $i$ of $A$ times $B$, a combination of the rows of $B$ with the entries of row $i$ of $A$ as weights.
4. *Sums of columns times rows.* $AB$ is the sum over $k$ of column $k$ of $A$ times row $k$ of $B$. Each term is an $m \times p$ matrix with entries $a_{ik}b_{kj}$, called an [outer product]{.idx}.

All four give the same sum $\sum_k a_{ik}b_{kj}$ in place $(i, j)$, so they agree. For the entry formula, the column $A\mathbf{b}_j$ has entry $i$ equal to $a_{i1}b_{1j} + \dots + a_{in}b_{nj}$, which is @eq:product-entry.

::: example ex:product-four-ways (One product, four ways)
Let
$$ A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}, \qquad B = \begin{bmatrix} 2 & 0 \\ 1 & 3 \end{bmatrix}. $$
By entries, $(AB)_{11} = 1 \cdot 2 + 2 \cdot 1 = 4$, $(AB)_{12} = 1 \cdot 0 + 2 \cdot 3 = 6$, $(AB)_{21} = 3 \cdot 2 + 4 \cdot 1 = 10$ and $(AB)_{22} = 3 \cdot 0 + 4 \cdot 3 = 12$. By columns, the first column is $2(1, 3) + 1(2, 4) = (4, 10)$. By rows, the first row is $1 \cdot (2, 0) + 2 \cdot (1, 3) = (4, 6)$. By outer products,
$$ AB = \begin{bmatrix} 1 \\ 3 \end{bmatrix} \begin{bmatrix} 2 & 0 \end{bmatrix} + \begin{bmatrix} 2 \\ 4 \end{bmatrix} \begin{bmatrix} 1 & 3 \end{bmatrix} = \begin{bmatrix} 2 & 0 \\ 6 & 0 \end{bmatrix} + \begin{bmatrix} 2 & 6 \\ 4 & 12 \end{bmatrix} = \begin{bmatrix} 4 & 6 \\ 10 & 12 \end{bmatrix}. $$
:::

@fig:product-four-ways colours the numbers that each of the four ways uses.

::: figure fig:product-four-ways {fig=a1-product-four-ways width=1.0}
The four views of the product of @ex:product-four-ways. The coloured cells of $A$ and $B$ are the numbers that make the coloured cells of $AB$. (a) One entry is a row times a column. (b) One column is $A$ times a column of $B$. (c) One row is a row of $A$ times $B$. (d) The product is the sum of two outer products.
:::

## The order matters

In the same example,
$$ BA = \begin{bmatrix} 2 & 0 \\ 1 & 3 \end{bmatrix} \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} = \begin{bmatrix} 2 & 4 \\ 10 & 14 \end{bmatrix} \neq AB . $$
So the matrix product is not commutative. The picture explains why. A rotation followed by a shear moves a house to a place that differs from the place of the shear followed by the rotation.

::: example ex:composition-order (Rotate and shear)
Let $S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ be the shear and $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ the rotation by $90^\circ$. The rotation first and the shear second is
$$ SR = \begin{bmatrix} 1 & -1 \\ 1 & 0 \end{bmatrix}, \qquad \text{and} \qquad RS = \begin{bmatrix} 0 & -1 \\ 1 & 1 \end{bmatrix} $$
is the shear first and the rotation second. Follow $\mathbf{e}_1$: the rotation turns it to $\mathbf{e}_2$, and the shear moves $\mathbf{e}_2$ to $(1, 1)$. In the other order, the shear keeps $\mathbf{e}_1$, and the rotation turns it to $(0, 1)$.
:::

@fig:composition draws both orders on a picture of a house.

::: figure fig:composition {fig=a1-composition width=1.0}
Two orders of the same two maps on a house. Top row: (a) the house, (b) after the rotation $R$, (c) after the shear $S$, which gives $SR$. Bottom row: (d) the house, (e) after $S$, (f) after $R$, which gives $RS$. The end pictures differ, so $SR \neq RS$.
:::

Some pairs commute. Every matrix commutes with itself, with the zero matrix and with the identity matrix below. Two rotations of the plane commute, since both orders turn by the sum of the angles. @exr:commuting asks which matrices commute with a given one.

## The identity and the rules of the product

::: definition def:identity-matrix (Identity matrix)
The $n \times n$ **identity matrix** $I$, or $I_n$, has the entries 1 on the diagonal and 0 elsewhere. Its columns are $\mathbf{e}_1, \dots, \mathbf{e}_n$, so $I\mathbf{x} = \mathbf{x}$ for each $\mathbf{x}$ in $\mathbb{R}^n$.
:::

::: lean def:identity-matrix
:::

::: proposition prop:product-rules (Rules of the product)
Let $A$, $B$ and $C$ be matrices and $c$ a number. When the sizes make each side defined,

1. $(AB)C = A(BC)$;
2. $A(B + C) = AB + AC$ and $(A + B)C = AC + BC$;
3. $c(AB) = (cA)B = A(cB)$;
4. $I_m A = A = A I_n$ for an $m \times n$ matrix $A$.
:::

::: proof
For rule 1, both sides are matrices whose map is $\mathbf{x} \mapsto A(B(C\mathbf{x}))$, by @thm:product-composition applied twice. A matrix is fixed by its map, because its columns are the images of $\mathbf{e}_1, \dots, \mathbf{e}_n$. So the two sides are equal. Rules 2 and 3 follow from @eq:product-entry, since $\sum_k a_{ik}(b_{kj} + c_{kj}) = \sum_k a_{ik}b_{kj} + \sum_k a_{ik}c_{kj}$, and the same for the other rules. For rule 4, column $j$ of $IA$ is $I\mathbf{a}_j = \mathbf{a}_j$, and column $j$ of $AI$ is $A\mathbf{e}_j = \mathbf{a}_j$.
:::

::: lean prop:product-rules
:::

Rule 1 lets us write $ABC$ with no brackets, and it lets us define powers of a square matrix: $A^2 = AA$, $A^3 = AAA$, and $A^0 = I$. The rotation $R$ by $90^\circ$ has $R^2 = -I$, a half turn, and $R^4 = I$, a full turn.

::: pitfall pit:cancel
From $AB = AC$ you cannot conclude $B = C$, and from $AB = 0$ you cannot conclude $A = 0$ or $B = 0$. For example $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ has $A^2 = 0$, but $A \neq 0$. The map of $A$ sends $\mathbf{e}_2$ to $\mathbf{e}_1$ and $\mathbf{e}_1$ to $\mathbf{0}$, so two steps send everything to $\mathbf{0}$. Cancellation is allowed only when $A$ has an inverse, the subject of @sec:inverses.
:::

::: pitfall pit:entrywise
The product is not the entry-by-entry product. The matrix with entries $a_{ij}b_{ij}$ has a name of its own, the Hadamard product, and it is not the matrix of a composition.
:::

## Computing the product

The entry formula @eq:product-entry is the textbook loop with three indices $i$, $j$, $k$. Each of the $mp$ entries needs $n$ multiplications and $n - 1$ additions, so the product costs about $2mnp$ operations, and $2n^3$ for two $n \times n$ matrices.

::: algorithm alg:matrix-product (Matrix product)
1. set $C$ to the $m \times p$ zero matrix
2. for $i = 1, 2, \dots, m$
3. | for $k = 1, 2, \dots, n$
4. | | add $a_{ik}$ times row $k$ of $B$ to row $i$ of $C$
5. return $C$
:::

The loop in the algorithm puts $k$ in the middle. The inner loop then runs along one row of $B$ and one row of $C$, which lie next to each other in memory. This is the row view of the product, and on a computer it is faster than the order $i$, $j$, $k$ of the entry formula. The listing is the Go code of the book.

```go file=examples/A1/mat/mul.go region=ijk
// Mul returns the product ab of an m by n matrix a and an n by p
// matrix b. The loop order i, k, j reads b and c row by row.
func Mul(a, b Matrix) (Matrix, error) {
    m, n, p := len(a), len(b), cols(b)
    if cols(a) != n {
        return nil, ErrShape
    }
    c := Zero(m, p)
    for i := 0; i < m; i++ {
        ci := c[i]
        for k := 0; k < n; k++ {
            aik := a[i][k]
            bk := b[k]
            for j := 0; j < p; j++ {
                ci[j] += aik * bk[j]
            }
        }
    }
    return c, nil
}
```

For large matrices the cost is not only in the operations. A processor keeps a small amount of memory close to it, the cache. When $B$ does not fit in the cache, each pass over $B$ fetches it again from main memory. @sec:blocks cuts the matrices into tiles that fit in the cache and measures the gain.

::: check chk:product
1. Compute $AB$ and $BA$ for $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$ and $B = \begin{bmatrix} 3 & 0 \\ 1 & 1 \end{bmatrix}$.
2. If $A$ is $2 \times 3$ and $B$ is $3 \times 4$, which of $AB$ and $BA$ is defined, and what size is it?
3. Show that $R_\alpha R_\beta = R_{\alpha + \beta}$ for the rotation matrices of @sec:matrices-as-maps.
:::
