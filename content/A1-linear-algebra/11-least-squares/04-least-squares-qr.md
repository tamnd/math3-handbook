---
title: Least squares by QR
---

Take the matrix and the right side
$$ A = \begin{bmatrix} 1 & 1 \\ \varepsilon & 0 \\ 0 & \varepsilon \end{bmatrix}, \qquad \mathbf{b} = \begin{bmatrix} 2 \\ \varepsilon \\ \varepsilon \end{bmatrix}, \qquad \varepsilon = 10^{-8} . $$
The columns are independent, and $A\mathbf{x} = \mathbf{b}$ has the exact solution $\mathbf{x} = (1, 1)$. The normal equations have the matrix
$$ A^{\mathsf T}A = \begin{bmatrix} 1 + \varepsilon^2 & 1 \\ 1 & 1 + \varepsilon^2 \end{bmatrix} , $$
and $\varepsilon^2 = 10^{-16}$. In double precision, $1 + 10^{-16}$ rounds to $1$, because the numbers next to $1$ are $1 \pm 2^{-53}$ or more away, and $2^{-53} \approx 1.1 \cdot 10^{-16}$. So the computer stores $A^{\mathsf T}A$ as the singular matrix with four entries $1$, and the normal equations fail, although $A$ itself is far from a problem. This matrix is due to Peter Läuchli. This section solves least squares problems without $A^{\mathsf T}A$.

## The triangular system

::: theorem thm:least-squares-qr (Least squares by QR)
Let $A$ be an $m \times n$ matrix with independent columns, and let $A = QR$ with $Q$ of size $m \times n$ with orthonormal columns and $R$ upper triangular and invertible. The least squares solution of $A\mathbf{x} = \mathbf{b}$ is the solution of the triangular system
$$ R\,\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b} . $$ {#eq:lsq-qr}
:::

::: proof
Since $Q^{\mathsf T}Q = I$, the normal equations @eq:lsq-normal-equations read $R^{\mathsf T}Q^{\mathsf T}QR\hat{\mathbf{x}} = R^{\mathsf T}Q^{\mathsf T}\mathbf{b}$, that is $R^{\mathsf T}R\hat{\mathbf{x}} = R^{\mathsf T}Q^{\mathsf T}\mathbf{b}$. The matrix $R^{\mathsf T}$ is invertible, so this holds exactly when $R\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b}$.
:::

::: lean thm:least-squares-qr
:::

The Householder method of @sec:householder gives more: an $m \times m$ orthogonal matrix $Q$ and an $m \times n$ matrix whose top $n \times n$ block $R_1$ is upper triangular and whose other rows are 0. This gives a second proof, and it shows the size of the residual. An orthogonal matrix keeps lengths (@prop:orthogonal-matrix), so for each $\mathbf{x}$
$$ \lVert \mathbf{b} - A\mathbf{x} \rVert^2 = \lVert Q^{\mathsf T}\mathbf{b} - Q^{\mathsf T}A\mathbf{x} \rVert^2 = \left\lVert \begin{bmatrix} \mathbf{c}_1 \\ \mathbf{c}_2 \end{bmatrix} - \begin{bmatrix} R_1\mathbf{x} \\ \mathbf{0} \end{bmatrix} \right\rVert^2 = \lVert \mathbf{c}_1 - R_1\mathbf{x} \rVert^2 + \lVert \mathbf{c}_2 \rVert^2 , $$ {#eq:lsq-qr-split}
where $\mathbf{c}_1$ holds the first $n$ entries of $Q^{\mathsf T}\mathbf{b}$ and $\mathbf{c}_2$ the other $m - n$. The second term does not depend on $\mathbf{x}$. The first is 0 for the solution of $R_1\mathbf{x} = \mathbf{c}_1$ and positive for each other $\mathbf{x}$. So the least squares solution solves $R_1\hat{\mathbf{x}} = \mathbf{c}_1$, and the least squared error is $\lVert \mathbf{c}_2 \rVert^2$, with no need to compute the residual.

::: example ex:lsq-qr-line (The spring by QR)
For the four points of @eq:lsq-four-points, Gram-Schmidt on the columns $\mathbf{1} = (1, 1, 1, 1)$ and $\mathbf{t} = (0, 1, 2, 3)$ gives the following.

1. $r_{11} = \lVert \mathbf{1} \rVert = 2$ and $\mathbf{q}_1 = \tfrac12(1, 1, 1, 1)$.
2. $r_{12} = \mathbf{q}_1 \cdot \mathbf{t} = 3$ and $\mathbf{v}_2 = \mathbf{t} - 3\mathbf{q}_1 = (-1.5, -0.5, 0.5, 1.5)$.
3. $r_{22} = \lVert \mathbf{v}_2 \rVert = \sqrt5$ and $\mathbf{q}_2 = \mathbf{v}_2/\sqrt5$.
4. $Q^{\mathsf T}\mathbf{b} = (\mathbf{q}_1 \cdot \mathbf{b}, \mathbf{q}_2 \cdot \mathbf{b}) = (4.5, 4.5/\sqrt5)$ for $\mathbf{b} = (1, 2, 2, 4)$.
5. The system $R\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b}$ is $2c + 3d = 4.5$ and $\sqrt5\,d = 4.5/\sqrt5$. Back substitution gives $d = 0.9$ and $c = (4.5 - 2.7)/2 = 0.9$.

This is the line of @ex:lsq-regression. The vector $\mathbf{q}_2$ is $\mathbf{t} - \bar t\,\mathbf{1}$ divided by its length, so the formula @eq:lsq-regression-line is QR in other words.
:::

## Two algorithms

::: algorithm alg:lsq-normal (Least squares by the normal equations)
1. $G \leftarrow A^{\mathsf T}A$ and $\mathbf{c} \leftarrow A^{\mathsf T}\mathbf{b}$
2. solve $G\hat{\mathbf{x}} = \mathbf{c}$ by elimination (or by the Cholesky factorization of Chapter 12)
3. return $\hat{\mathbf{x}}$
:::

::: algorithm alg:lsq-qr (Least squares by QR)
1. factor $A = QR$ by Householder reflections (@alg:householder-qr)
2. for $i = 1, \dots, n$:
3. | $c_i \leftarrow \mathbf{q}_i \cdot \mathbf{b}$
4. solve $R\hat{\mathbf{x}} = \mathbf{c}$ by back substitution
5. return $\hat{\mathbf{x}}$
:::

The Go functions `Normal` and `QR` of the package `lsq` follow the two algorithms. They use the matrices and the function `Householder` of the package `qr` of Chapter 10. The function `Solve` does elimination with row exchanges and reports `ErrSingular` when a column has no nonzero pivot.

```go file=examples/A1/lsq/lsq.go region=normal
at := qr.Transpose(a)
g := qr.Mul(at, a) // the n by n matrix A^T A
c := make([]float64, len(at))
for i := range at {
    c[i] = qr.Dot(at[i], b) // entry i of A^T b
}
return Solve(g, c)
```

```go file=examples/A1/lsq/lsq.go region=qr
c := make([]float64, n)
for i := 0; i < n; i++ {
    c[i] = qr.Dot(qr.Column(q, i), b) // entry i of Q^T b
}
return BackSubstitute(r, c) // R x = c, with the top n rows of R
```

In exact arithmetic the two give the same $\hat{\mathbf{x}}$. Their costs are close. Forming $A^{\mathsf T}A$ takes about $mn^2$ operations, since it is symmetric, and solving the $n \times n$ system adds about $\tfrac13 n^3$. Householder QR takes about $2mn^2 - \tfrac23 n^3$. For a tall matrix the normal equations take about half the work.

Their accuracy is not close. The tests run both on the matrix of Läuchli. The function `Normal` returns `ErrSingular`, for the reason given at the start of this section. The function `QR` returns $(1, 1)$ with an error below $10^{-7}$. Its first reflection maps the first column $(1, 10^{-8}, 0)$ to $(-1, 0, 0)$ up to round-off, and the small entries $\varepsilon$ stay in $R$ and in $Q^{\mathsf T}\mathbf{b}$, where they decide the answer. A second test fits a polynomial of degree 10 to 21 points on $[0, 1]$, with data from a known polynomial. QR finds the coefficients with a relative error of about $10^{-11}$, and the normal equations with an error of about $10^{-3}$.

The reason is the squaring in $A^{\mathsf T}A$. The entries of $A$ carry information at the size $\varepsilon$, and in $A^{\mathsf T}A$ that information has the size $\varepsilon^2$. The floating point numbers keep a fixed number of digits relative to the largest entries, so a computer loses the information twice as soon. @sec:conditioning measures this with the condition number. The factorization works on $A$ itself, with orthogonal matrices that do not make errors grow.

::: pitfall pit:lsq-qqt
For an $m \times n$ matrix $Q$ with orthonormal columns and $m > n$, $Q^{\mathsf T}Q = I_n$, but $QQ^{\mathsf T} \neq I_m$. So you cannot multiply $R\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b}$ on the left by $Q$ and conclude $A\hat{\mathbf{x}} = \mathbf{b}$. What you get is $A\hat{\mathbf{x}} = QQ^{\mathsf T}\mathbf{b}$, and $QQ^{\mathsf T}$ is the projection matrix on $C(A)$. That is the right answer: the fit is the projection of $\mathbf{b}$, not $\mathbf{b}$.
:::

::: pitfall pit:lsq-form-q
Software does not need $Q$ as a matrix. It can apply the reflections to $\mathbf{b}$ while it factors $A$, as if $\mathbf{b}$ were one more column, and then $Q^{\mathsf T}\mathbf{b}$ comes out at the end. Our Go code forms $Q$ because it is short. For a large problem, forming $Q$ costs time and storage for nothing.
:::

::: check chk:least-squares-qr
1. If $A = QR$ with $Q = \tfrac12\begin{bmatrix} 1 & 1 \\ 1 & -1 \\ 1 & 1 \\ 1 & -1 \end{bmatrix}$ and $R = \begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix}$, find the least squares solution for $\mathbf{b} = (1, 0, 1, 2)$.
2. In @eq:lsq-qr-split, what is $\lVert \mathbf{c}_2 \rVert$ when $\mathbf{b}$ is in $C(A)$?
3. Why does a computer store $1 + 10^{-16}$ as $1$, but $1 + 10^{-8}$ as a number different from $1$?
:::
