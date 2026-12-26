---
title: The matrix of a linear map
---

Each matrix gives a linear map. This section goes the other way: each linear map between spaces of finite dimension is given by a matrix, once we choose a basis in each space. With the matrix, a question about the map becomes a computation, and elimination can answer it.

## Maps of $\mathbb{R}^n$ to $\mathbb{R}^m$

@rem:every-linear-map found the matrix of a linear map of $\mathbb{R}^n$ to $\mathbb{R}^m$. We state the fact again as a theorem, with the uniqueness.

::: theorem thm:matrix-of-map (Each linear map of $\mathbb{R}^n$ is a matrix)
Let $T \colon \mathbb{R}^n \to \mathbb{R}^m$ be linear, and let $A$ be the $m \times n$ matrix with the columns $T\mathbf{e}_1, \dots, T\mathbf{e}_n$. Then $T\mathbf{x} = A\mathbf{x}$ for each $\mathbf{x}$ in $\mathbb{R}^n$, and $A$ is the only matrix with this property.
:::

::: proof
Each $\mathbf{x}$ is $x_1\mathbf{e}_1 + \dots + x_n\mathbf{e}_n$, so by @eq:linear-combination-map $T\mathbf{x} = x_1\,T\mathbf{e}_1 + \dots + x_n\,T\mathbf{e}_n$. This is the combination of the columns of $A$ with the weights $x_j$, which is $A\mathbf{x}$. If also $T\mathbf{x} = B\mathbf{x}$ for each $\mathbf{x}$, then column $j$ of $B$ is $B\mathbf{e}_j = T\mathbf{e}_j$, which is column $j$ of $A$. So $B = A$.
:::

We call $A$ the [standard matrix]{.idx} of $T$. Its columns are the images of the standard basis vectors, as @fig:matrix-columns shows. To find it, apply $T$ to $\mathbf{e}_1, \dots, \mathbf{e}_n$ and write the results as columns.

::: figure fig:matrix-columns {fig=a1-matrix-columns width=0.95}
The matrix of the map $T(x, y, z) = (x + 2y,\ -x + 3z)$ of $\mathbb{R}^3$ to $\mathbb{R}^2$. (a) The standard basis $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{e}_3$ of the domain. (b) Their images $T\mathbf{e}_1 = (1, -1)$, $T\mathbf{e}_2 = (2, 0)$ and $T\mathbf{e}_3 = (0, 3)$ in the plane. (c) The images are the columns of the matrix.
:::

::: example ex:standard-matrix (Standard matrices)
1. The projection $(x, y, z) \mapsto (x, y, 0)$ of $\mathbb{R}^3$ onto the plane $z = 0$ sends $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{e}_3$ to $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{0}$, so its matrix has the columns $(1, 0, 0)$, $(0, 1, 0)$, $(0, 0, 0)$.
2. The map $\mathbf{x} \mapsto \mathbf{a} \cdot \mathbf{x}$ of $\mathbb{R}^n$ to $\mathbb{R}$ sends $\mathbf{e}_j$ to $a_j$. Its matrix is the $1 \times n$ matrix $\begin{bmatrix} a_1 & \cdots & a_n \end{bmatrix}$, the row $\mathbf{a}^{\mathsf T}$.
3. The map $\mathbf{x} \mapsto \mathbf{a} \times \mathbf{x}$ of $\mathbb{R}^3$ to itself is linear by the rules of the cross product. It sends $\mathbf{e}_1$ to $(0, a_3, -a_2)$, $\mathbf{e}_2$ to $(-a_3, 0, a_1)$ and $\mathbf{e}_3$ to $(a_2, -a_1, 0)$. So its matrix is
$$ \begin{bmatrix} 0 & -a_3 & a_2 \\ a_3 & 0 & -a_1 \\ -a_2 & a_1 & 0 \end{bmatrix} . $$
:::

## Maps between any two spaces

A linear map of $\mathcal{P}_3$ to $\mathcal{P}_2$ does not act on columns of numbers. But the coordinates of @def:coordinates turn each vector into a column of numbers, and with them each linear map into a matrix. Let $\mathcal{B} = (\mathbf{v}_1, \dots, \mathbf{v}_n)$ be a basis of $V$ and $\mathcal{C} = (\mathbf{w}_1, \dots, \mathbf{w}_m)$ a basis of $W$.

::: definition def:matrix-of-map (Matrix of a linear map)
Let $T \colon V \to W$ be linear. The **matrix of a linear map** $T$ in the bases $\mathcal{B}$ and $\mathcal{C}$ is the $m \times n$ matrix $[T]_{\mathcal{C}\mathcal{B}}$ whose column $j$ is the coordinate vector $[T\mathbf{v}_j]_{\mathcal{C}}$ of the image of $\mathbf{v}_j$.
:::

::: lean def:matrix-of-map
:::

So entry $(i, j)$ of $[T]_{\mathcal{C}\mathcal{B}}$ is the coefficient $a_{ij}$ in $T\mathbf{v}_j = a_{1j}\mathbf{w}_1 + \dots + a_{mj}\mathbf{w}_m$. The basis of the target is written first and the basis of the domain second, so that the two letters $\mathcal{B}$ stand side by side in the next formula. For an operator on $V$ we use the same basis twice and write $[T]_{\mathcal{B}}$ for $[T]_{\mathcal{B}\mathcal{B}}$. For a map of $\mathbb{R}^n$ to $\mathbb{R}^m$ in the standard bases, the coordinates of a vector are its entries, and $[T]_{\mathcal{C}\mathcal{B}}$ is the standard matrix of @thm:matrix-of-map.

::: proposition prop:matrix-coordinates (The matrix acts on coordinates)
For each $\mathbf{v}$ in $V$,
$$ [T\mathbf{v}]_{\mathcal{C}} = [T]_{\mathcal{C}\mathcal{B}}\,[\mathbf{v}]_{\mathcal{B}} . $$ {#eq:matrix-coordinates}
:::

::: proof
Let $[\mathbf{v}]_{\mathcal{B}} = (c_1, \dots, c_n)$, so $\mathbf{v} = \sum c_j\mathbf{v}_j$. By @eq:linear-combination-map, $T\mathbf{v} = \sum c_j\,T\mathbf{v}_j$. Coordinates respect sums and multiples by @prop:coordinates-linear, so $[T\mathbf{v}]_{\mathcal{C}} = \sum c_j\,[T\mathbf{v}_j]_{\mathcal{C}}$. This is the combination of the columns of $[T]_{\mathcal{C}\mathcal{B}}$ with the weights $c_j$, which is $[T]_{\mathcal{C}\mathcal{B}}\,[\mathbf{v}]_{\mathcal{B}}$.
:::

::: lean prop:matrix-coordinates
:::

To apply $T$, we can now take coordinates, multiply by the matrix, and read the result in the basis $\mathcal{C}$. The matrix stores the whole map in $mn$ numbers.

::: example ex:derivative-matrix (The matrix of the derivative)
Take $D \colon \mathcal{P}_3 \to \mathcal{P}_3$ in the basis $\mathcal{B} = (1, x, x^2, x^3)$. The images of the basis are $D1 = 0$, $Dx = 1$, $Dx^2 = 2x$ and $Dx^3 = 3x^2$, with the coordinates $(0, 0, 0, 0)$, $(1, 0, 0, 0)$, $(0, 2, 0, 0)$ and $(0, 0, 3, 0)$. So
$$ [D]_{\mathcal{B}} = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 3 \\ 0 & 0 & 0 & 0 \end{bmatrix} . $$
For $p = 2 - x + 3x^2 + x^3$ the product $[D]_{\mathcal{B}}(2, -1, 3, 1) = (-1, 6, 3, 0)$ gives $p' = -1 + 6x + 3x^2$, as @fig:derivative-matrix shows.
:::

::: figure fig:derivative-matrix {fig=a1-derivative-matrix width=0.95}
The derivative as a matrix. (a) The polynomial $p = 2 - x + 3x^2 + x^3$ and its derivative $p' = -1 + 6x + 3x^2$. (b) The same step in coordinates: the matrix $[D]_{\mathcal{B}}$ moves each coefficient one place up and multiplies it by its power.
:::

The matrix of $D$ has rank 3 and one zero column, which shows the kernel, the constants. The matrix depends on the bases. In @exr:shift-polynomial you find the matrix of $D$ in another basis, and in @sec:change-of-basis we see how the matrix changes.

## Composition is the product

Chapter 3 defined the product of matrices so that $AB$ is the matrix of the composition of the maps. The same holds for linear maps in any bases.

::: theorem thm:composition-matrix (Matrix of a composition)
Let $T \colon V \to W$ and $S \colon W \to U$ be linear, and let $\mathcal{B}$, $\mathcal{C}$, $\mathcal{D}$ be bases of $V$, $W$, $U$. Then
$$ [S \circ T]_{\mathcal{D}\mathcal{B}} = [S]_{\mathcal{D}\mathcal{C}}\,[T]_{\mathcal{C}\mathcal{B}} . $$ {#eq:composition-matrix}
:::

::: proof
Column $j$ of the left side is $[S(T\mathbf{v}_j)]_{\mathcal{D}}$. By @eq:matrix-coordinates for $S$ and then for $T$, it is $[S]_{\mathcal{D}\mathcal{C}}\,[T\mathbf{v}_j]_{\mathcal{C}} = [S]_{\mathcal{D}\mathcal{C}}\,[T]_{\mathcal{C}\mathcal{B}}\,[\mathbf{v}_j]_{\mathcal{B}}$. Since $[\mathbf{v}_j]_{\mathcal{B}} = \mathbf{e}_j$, this is column $j$ of the product on the right.
:::

::: lean thm:composition-matrix
:::

The inner bases match: $\mathcal{C}$ is the target basis of $T$ and the domain basis of $S$. In @eq:composition-matrix the two letters $\mathcal{C}$ meet in the middle, as the inner sizes $n$ meet in an $m \times n$ times $n \times p$ product.

::: example ex:derivative-integral (Derivative and integral)
Take $J \colon \mathcal{P}_2 \to \mathcal{P}_3$ and $D \colon \mathcal{P}_3 \to \mathcal{P}_2$ in the monomial bases. Since $J1 = x$, $Jx = x^2/2$ and $Jx^2 = x^3/3$,
$$ [J] = \begin{bmatrix} 0 & 0 & 0 \\ 1 & 0 & 0 \\ 0 & \tfrac12 & 0 \\ 0 & 0 & \tfrac13 \end{bmatrix}, \qquad [D] = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 3 \end{bmatrix} . $$
The product $[D][J]$ is the $3 \times 3$ identity, so $DJ = I$ on $\mathcal{P}_2$. The product $[J][D]$ is the $4 \times 4$ matrix with the diagonal $0, 1, 1, 1$, so $JD$ is not the identity: it sends $p$ to $p - p(0)$. The two matrices are one-sided inverses of each other, which @thm:one-sided-inverse allows only for matrices that are not square.
:::

## Computing the matrix

For maps of $\mathbb{R}^n$ to $\mathbb{R}^m$ with other bases, the coordinates come from a linear system. Put the basis $\mathcal{C}$ as the columns of an $m \times m$ matrix $C$. By @eq:coordinates-inverse, the coordinate vector $\mathbf{y} = [T\mathbf{v}_j]_{\mathcal{C}}$ solves $C\mathbf{y} = T\mathbf{v}_j$. All $n$ systems have the same matrix $C$, so one elimination solves them together.

::: algorithm alg:matrix-of-map (Matrix of a linear map)
1. compute the images $T\mathbf{v}_1, \dots, T\mathbf{v}_n$ of the basis $\mathcal{B}$
2. form the $m \times (m + n)$ matrix $[\,C \mid T\mathbf{v}_1 \cdots T\mathbf{v}_n\,]$
3. reduce it by Gauss-Jordan elimination to $[\,I \mid M\,]$
4. if a pivot is missing, stop: the columns of $C$ are not a basis
5. return $M = [T]_{\mathcal{C}\mathcal{B}}$
:::

Step 3 works because row operations do not change the solutions of a system. Let $\mathbf{m}_j$ be column $j$ of $M$. The rows of $[\,I \mid M\,]$ say that $\mathbf{m}_j$ solves $I\mathbf{y} = \mathbf{m}_j$, so it also solves $C\mathbf{y} = T\mathbf{v}_j$. This is the method of @sec:inverses for $C^{-1}$, with the images in place of $I$, and it returns $M = C^{-1}\,[\,T\mathbf{v}_1 \cdots T\mathbf{v}_n\,]$. For the standard bases there is nothing to solve. In Go, the standard matrix is a loop over the unit vectors:

```go file=examples/A1/mat/ofmap.go region=standard
// MatrixOf returns the m by n matrix of a linear map t of R^n to R^m.
// Its column j is the image t(e_j) of the standard basis vector e_j.
func MatrixOf(t func(Vec) Vec, n, m int) (Matrix, error) {
    a := Zero(m, n)
    for j := 0; j < n; j++ {
        e := make(Vec, n)
        e[j] = 1
        col := t(e)
        if len(col) != m {
            return nil, ErrSize
        }
        for i := 0; i < m; i++ {
            a[i][j] = col[i]
        }
    }
    return a, nil
}
```

For other bases, the function `MatrixIn` takes the basis $\mathcal{C}$ as the columns of `c` and the images as the columns of `images`. It runs the reduction of step 3 with the partial pivoting of @sec:lu:

```go file=examples/A1/mat/ofmap.go region=bases
// MatrixIn returns the matrix of a linear map in two bases. The columns of
// c are the basis C of the target R^m, and the columns of images are the
// images T b_1, ..., T b_n of the basis B. Column j of the result holds the
// coordinates of T b_j in C: it solves C y = T b_j. The function reduces
// [C | images] to [I | M] and returns M.
func MatrixIn(c, images Matrix) (Matrix, error) {
    m, n := len(c), cols(images)
    if cols(c) != m || len(images) != m {
        return nil, ErrShape
    }
    w := Zero(m, m+n) // the augmented matrix [C | images]
    for i := 0; i < m; i++ {
        copy(w[i], c[i])
        copy(w[i][m:], images[i])
    }
    for k := 0; k < m; k++ {
        p := k // the row with the largest entry in column k
        for i := k + 1; i < m; i++ {
            if math.Abs(w[i][k]) > math.Abs(w[p][k]) {
                p = i
            }
        }
        if math.Abs(w[p][k]) < 1e-12 {
            return nil, ErrBasis // no pivot: the columns of c are dependent
        }
        w[k], w[p] = w[p], w[k]
        pivot := w[k][k]
        for j := k; j < m+n; j++ {
            w[k][j] /= pivot
        }
        for i := 0; i < m; i++ {
            if i != k && w[i][k] != 0 {
                f := w[i][k]
                for j := k; j < m+n; j++ {
                    w[i][j] -= f * w[k][j]
                }
            }
        }
    }
    out := Zero(m, n)
    for i := 0; i < m; i++ {
        copy(out[i], w[i][m:])
    }
    return out, nil
}
```

::: example ex:matrix-in-bases (A matrix in other bases)
Take the map $T(x, y, z) = (x + 2y,\ -x + 3z)$ of @fig:matrix-columns, the standard basis of $\mathbb{R}^3$, and the basis $\mathcal{C} = ((1, 1), (1, -1))$ of $\mathbb{R}^2$. The images are $(1, -1)$, $(2, 0)$ and $(0, 3)$, and one reduction gives
$$ \left[\begin{array}{cc|ccc} 1 & 1 & 1 & 2 & 0 \\ 1 & -1 & -1 & 0 & 3 \end{array}\right] \longrightarrow \left[\begin{array}{cc|ccc} 1 & 0 & 0 & 1 & \tfrac32 \\ 0 & 1 & 1 & 1 & -\tfrac32 \end{array}\right] . $$
So $[T]_{\mathcal{C}\mathcal{E}} = \begin{bmatrix} 0 & 1 & \tfrac32 \\ 1 & 1 & -\tfrac32 \end{bmatrix}$. As a test, $T\mathbf{e}_3 = (0, 3) = \tfrac32(1, 1) - \tfrac32(1, -1)$.
:::

Each step 3 costs about $m^2(m + n)$ operations, as for the inverse. The test with the tolerance $10^{-12}$ in the Go code treats a tiny pivot as zero, which is the usual choice for floating point numbers.

::: pitfall pit:columns-are-coordinates
The columns of $[T]_{\mathcal{C}\mathcal{B}}$ are the coordinates of the images $T\mathbf{v}_j$ in $\mathcal{C}$, not the images themselves. Only for the standard basis of $\mathbb{R}^m$ are the two the same. In @ex:matrix-in-bases the image $T\mathbf{e}_1 = (1, -1)$ appears as the column $(0, 1)$.
:::

::: pitfall pit:basis-order
A basis is a list, and its order matters. If we exchange two vectors of $\mathcal{B}$, two columns of the matrix change places. If we exchange two vectors of $\mathcal{C}$, two rows change places.
:::

The Lean library of this book defines the standard matrix `matrixOf T` by its columns $T\mathbf{e}_j$ and proves @thm:matrix-of-map. It also proves that `matrixOf` agrees with Mathlib's `LinearMap.toMatrix'`. The matrix in two bases is `matrixIn`, and it agrees with Mathlib's `LinearMap.toMatrix`. With these bridges, @prop:matrix-coordinates and @thm:composition-matrix follow from Mathlib's theorems about `toMatrix`.

::: lean thm:matrix-of-map
:::

::: check chk:matrix-of-a-map
1. Find the standard matrix of the reflection $(x, y) \mapsto (y, x)$ and of the map $(x, y, z) \mapsto (z, x)$.
2. Find the matrix of $T(a + bx + cx^2) = (a + b,\ b + 2c)$ of @ex:map-from-basis in the basis $1, x, x^2$ and the standard basis of $\mathbb{R}^2$.
3. Find the matrix of $D \colon \mathcal{P}_2 \to \mathcal{P}_2$ in the basis $1, x, x^2$, and use it to find $D(4 - 2x + 5x^2)$.
:::
