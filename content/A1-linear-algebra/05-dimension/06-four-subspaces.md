---
title: The four fundamental subspaces
---

Chapter 4 gave each $m \times n$ matrix $A$ two subspaces: the column space $C(A)$ in $\mathbb{R}^m$ and the null space $N(A)$ in $\mathbb{R}^n$. The transpose $A^{\mathsf T}$ is an $n \times m$ matrix, and it has the same two subspaces. With them we have four subspaces of one matrix, two in $\mathbb{R}^n$ and two in $\mathbb{R}^m$. This section finds a basis and the dimension of each of them, by one elimination.

::: definition def:row-space (Row space)
The **row space** of an $m \times n$ matrix $A$ is the span of its rows, a subspace of $\mathbb{R}^n$. It is the column space $C(A^{\mathsf T})$ of the transpose.
:::

::: lean def:row-space
:::

::: definition def:left-null-space (Left null space)
The **left null space** of an $m \times n$ matrix $A$ is the null space $N(A^{\mathsf T})$ of the transpose, a subspace of $\mathbb{R}^m$. It holds the vectors $\mathbf{y}$ with $A^{\mathsf T}\mathbf{y} = \mathbf{0}$, that is, with $\mathbf{y}^{\mathsf T}A = \mathbf{0}^{\mathsf T}$.
:::

::: lean def:left-null-space
:::

The name "left" comes from the second form: $\mathbf{y}^{\mathsf T}$ multiplies $A$ from the left. The entries of $\mathbf{y}^{\mathsf T}A$ are $\mathbf{y} \cdot \mathbf{a}_j$ for the columns $\mathbf{a}_j$, so $\mathbf{y}$ is in $N(A^{\mathsf T})$ exactly when it is orthogonal to each column of $A$. And $\mathbf{y}^{\mathsf T}A$ is the combination of the rows of $A$ with the weights $y_1, \dots, y_m$. So a nonzero $\mathbf{y}$ in the left null space is a dependence among the rows of $A$.

## Bases from the reduced form

Let $R = \operatorname{rref}(A)$ have rank $r$. @sec:bases gave two of the bases: the $r$ pivot columns of $A$ are a basis of $C(A)$, and the $n - r$ special solutions are a basis of $N(A)$. The row space has a basis in $R$ itself.

Row operations do not change the row space. Each row operation replaces the rows by combinations of the old rows, so the new row space lies in the old one. Each row operation can be undone by a row operation, so the old row space also lies in the new one. So $A$ and $R$ have the same row space. The $r$ nonzero rows of $R$ span it. They are also independent. Row $i$ has the entry 1 at the pivot column $p_i$, where the other rows have 0, so a combination of the rows has its weight $c_i$ at place $p_i$. So the nonzero rows of $R$ are a basis of $C(A^{\mathsf T})$.

::: theorem thm:row-rank-column-rank (Row rank equals column rank)
For each matrix $A$, the row space and the column space have the same dimension, the rank of $A$:
$$ \dim C(A^{\mathsf T}) = \dim C(A) = \operatorname{rank} A . $$
:::

::: proof
The nonzero rows of $R$ are a basis of the row space, and there are $r$ of them, one for each pivot. The pivot columns of $A$ are a basis of the column space, and there are $r$ of them too. So both dimensions are $r = \operatorname{rank} A$.
:::

The theorem says that $\operatorname{rank} A^{\mathsf T} = \operatorname{rank} A$, since the rank of $A^{\mathsf T}$ is the dimension of its column space $C(A^{\mathsf T})$. That is not visible from the definition of the rank as a count of pivots. A $3 \times 5$ matrix of rank 3 has 3 independent rows of length 5, and the theorem says that some 3 of its 5 columns, vectors of $\mathbb{R}^3$, are independent too.

The left null space comes from the same elimination if we record the row operations. Reduce the block matrix $[\,A \mid I\,]$ to $[\,R \mid E\,]$. The row operations act on $I$ as they act on $A$, so $E$ is the product of their elementary matrices, by @prop:row-operation-product, and $EA = R$. The last $m - r$ rows of $R$ are zero, so the last $m - r$ rows $\mathbf{y}^{\mathsf T}$ of $E$ satisfy $\mathbf{y}^{\mathsf T}A = \mathbf{0}^{\mathsf T}$. They are independent, because $E$ is invertible. Apply @eq:dim-column-null to the $n \times m$ matrix $A^{\mathsf T}$, which has rank $r$ by the theorem:
$$ \dim N(A^{\mathsf T}) = m - r . $$
So the last $m - r$ rows of $E$ are $m - r$ independent vectors in a space of dimension $m - r$, and by @cor:n-vectors-basis they are a basis of $N(A^{\mathsf T})$.

## The four dimensions

For an $m \times n$ matrix of rank $r$ the four subspaces and their dimensions are

| subspace | lies in | dimension | basis from the elimination |
|:--|:--|:--|:--|
| row space $C(A^{\mathsf T})$ | $\mathbb{R}^n$ | $r$ | the nonzero rows of $R$ |
| null space $N(A)$ | $\mathbb{R}^n$ | $n - r$ | the special solutions |
| column space $C(A)$ | $\mathbb{R}^m$ | $r$ | the pivot columns of $A$ |
| left null space $N(A^{\mathsf T})$ | $\mathbb{R}^m$ | $m - r$ | the last $m - r$ rows of $E$ |

The two subspaces in $\mathbb{R}^n$ have dimensions that add up to $n$, and the two in $\mathbb{R}^m$ have dimensions that add up to $m$. There is more. A vector $\mathbf{x}$ of $N(A)$ satisfies $A\mathbf{x} = \mathbf{0}$, so its dot product with each row of $A$ is 0, and so with each vector of the row space. In the same way each vector of $N(A^{\mathsf T})$ is orthogonal to each vector of $C(A)$. @fig:four-subspaces draws the four subspaces in the form that Gilbert Strang made popular [@strang1993]. Chapter 10 proves that each pair is a pair of orthogonal complements.

::: figure fig:four-subspaces {fig=a1-four-subspaces width=0.95}
The four fundamental subspaces of an $m \times n$ matrix $A$ of rank $r$. On the left, in $\mathbb{R}^n$, the row space (dimension $r$) and the null space (dimension $n - r$) meet at right angles. On the right, in $\mathbb{R}^m$, the column space (dimension $r$) and the left null space (dimension $m - r$). The matrix $A$ sends $\mathbb{R}^n$ into $C(A)$ and $N(A)$ to $\mathbf{0}$; the matrix $A^{\mathsf T}$ sends $\mathbb{R}^m$ into $C(A^{\mathsf T})$ and $N(A^{\mathsf T})$ to $\mathbf{0}$.
:::

::: example ex:four-subspaces (The matrix of Chapter 2)
For the $3 \times 4$ matrix $A$ of @eq:free-example, elimination on $[\,A \mid I\,]$ gives
$$ \left[\begin{array}{cccc|ccc} 1 & 3 & 0 & 2 & 1 & 0 & 0 \\ 2 & 6 & 1 & 7 & 0 & 1 & 0 \\ 1 & 3 & 2 & 8 & 0 & 0 & 1 \end{array}\right] \longrightarrow \left[\begin{array}{cccc|ccc} 1 & 3 & 0 & 2 & 0 & 2/3 & -1/3 \\ 0 & 0 & 1 & 3 & 0 & -1/3 & 2/3 \\ 0 & 0 & 0 & 0 & 1 & -2/3 & 1/3 \end{array}\right] . $$
The rank is $r = 2$, with $m = 3$ and $n = 4$.

1. Row space: $(1, 3, 0, 2)$ and $(0, 0, 1, 3)$, dimension 2, in $\mathbb{R}^4$.
2. Null space: the special solutions $(-3, 1, 0, 0)$ and $(-2, 0, -3, 1)$, dimension 2, in $\mathbb{R}^4$.
3. Column space: the pivot columns $(1, 2, 1)$ and $(0, 1, 2)$, dimension 2, in $\mathbb{R}^3$.
4. Left null space: the last row $(1, -2/3, 1/3)$ of $E$, or its multiple $(3, -2, 1)$, dimension 1, in $\mathbb{R}^3$.

The left null space agrees with @sec:column-and-null-space, which found that $\mathbf{b}$ is in $C(A)$ exactly when $3b_1 - 2b_2 + b_3 = 0$. That condition says $\mathbf{y} \cdot \mathbf{b} = 0$ for $\mathbf{y} = (3, -2, 1)$. And $3(\text{row } 1) - 2(\text{row } 2) + (\text{row } 3) = \mathbf{0}$ is the dependence among the rows. Each special solution is orthogonal to both rows of $R$: for example $(-2, 0, -3, 1) \cdot (0, 0, 1, 3) = -3 + 3 = 0$.
:::

@fig:row-column-rank shows the smallest case with all four subspaces nonzero, a $2 \times 2$ matrix of rank 1. Each of the four subspaces is a line in $\mathbb{R}^2$.

::: figure fig:row-column-rank {fig=a1-row-column-rank width=0.95}
The four subspaces of $A = \begin{bmatrix} 1 & 2 \\ 3 & 6 \end{bmatrix}$, of rank 1. (a) In the input plane, the row space is the line through $(1, 2)$ and the null space is the line through $(-2, 1)$. (b) In the output plane, the column space is the line through $(1, 3)$ and the left null space is the line through $(-3, 1)$. Each subspace has dimension 1, as row rank equals column rank says.
:::

The Go function `FourSubspaces` reduces $[\,A \mid I\,]$ once with the function `RREF` of @sec:row-reduction and reads the four bases from the result. It uses `PivotColumns` for the column space and the function `SpecialSolutions` of Chapter 2 for the null space.

::: algorithm alg:four-subspaces (The four subspaces)
1. reduce $[\,A \mid I\,]$ to $[\,R \mid E\,]$, and let $r$ be the number of pivots in the first $n$ columns
2. column space: the pivot columns of $A$
3. row space: the first $r$ rows of $R$
4. null space: the special solutions of $R\mathbf{x} = \mathbf{0}$
5. left null space: the last $m - r$ rows of $E$
:::

```go file=examples/A1/rref/subspaces.go region=four
aug := make(Matrix, m) // the m by (n+m) matrix [a | I]
for i := range a {
    aug[i] = make([]float64, n+m)
    copy(aug[i], a[i])
    aug[i][n+i] = 1
}
r, all := RREF(aug, tol)
var s Subspaces
var pivots []int // the pivot columns of a itself
for _, p := range all {
    if p < n {
        pivots = append(pivots, p)
    }
}
rk := len(pivots)
_, s.Column = PivotColumns(a, tol) // pivot columns of a
for i := 0; i < rk; i++ {
    s.Row = append(s.Row, append([]float64(nil), r[i][:n]...)) // nonzero rows of R
}
rA := make(Matrix, m) // the left block R = rref(a)
for i := range a {
    rA[i] = r[i][:n]
}
s.Null = SpecialSolutions(rA, pivots)
for i := rk; i < m; i++ {
    s.LeftNull = append(s.LeftNull, append([]float64(nil), r[i][n:]...)) // last m-r rows of E
}
return s
```

The reduction of $[\,A \mid I\,]$ goes on past the first $n$ columns, so it may also clear entries in the block $E$. These further row operations act on whole rows, so they keep $EA = R$, and the left block is still $\operatorname{rref}(A)$ by @thm:rref-unique. The test of the package runs the matrix of @ex:four-subspaces. It checks the four dimensions, the bases of the row space and the null space, and $\mathbf{y}^{\mathsf T}A = \mathbf{0}^{\mathsf T}$ for the left null space.

The Lean library of this book defines the row space as the span of the rows and the left null space as $N(A^{\mathsf T})$. It proves @thm:row-rank-column-rank with Mathlib's `Matrix.rank_transpose`, and it proves the four dimensions $r$, $n - r$, $r$, $m - r$ of the table in one statement.

::: lean thm:row-rank-column-rank
:::

::: check chk:four-subspaces
1. A $5 \times 7$ matrix has rank 3. What are the dimensions of its four subspaces?
2. Find a basis of each of the four subspaces of $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$.
3. Can a $3 \times 3$ matrix have a row space and a null space that are both lines?
:::
