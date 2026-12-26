---
title: The Cholesky factorization
---

The proof of @thm:positive-definite-tests found $A = LDL^{\mathsf T}$ with positive pivots on the diagonal of $D$. Split $D$ into two square roots, $D = \sqrt D\sqrt D$, and give one to each side: $A = (L\sqrt D)(L\sqrt D)^{\mathsf T}$. The matrix $L\sqrt D$ is lower triangular, and its diagonal holds the square roots of the pivots.

::: definition def:cholesky-factorization (Cholesky factorization)
A **Cholesky factorization** of a square matrix $A$ is a factorization $A = LL^{\mathsf T}$ in which $L$ is lower triangular with positive entries on its diagonal.
:::

::: lean def:cholesky-factorization
:::

::: theorem thm:cholesky (Cholesky factorization)
A real symmetric matrix has a Cholesky factorization if and only if it is positive definite, and then the factorization is unique.
:::

::: proof
If $A = LL^{\mathsf T}$ with positive diagonal, then $L$ is invertible, so its transpose $R = L^{\mathsf T}$ has independent columns, and $A = R^{\mathsf T}R$ is positive definite by test 3 of @thm:positive-definite-tests. Conversely, a positive definite $A$ has $A = LDL^{\mathsf T}$ with positive pivots by @eq:ldlt, and $L\sqrt D$ is a Cholesky factor.

For uniqueness, let $LL^{\mathsf T} = MM^{\mathsf T}$ with both factors lower triangular with positive diagonals. Then $M^{-1}L = M^{\mathsf T}(L^{\mathsf T})^{-1}$. The left side is lower triangular and the right side is upper triangular, so both equal one diagonal matrix $E$, and $L = ME$. Then $MM^{\mathsf T} = LL^{\mathsf T} = ME^2M^{\mathsf T}$, so $E^2 = I$. The diagonal entries of $E$ are $l_{kk}/m_{kk} > 0$, so $E = I$ and $L = M$.
:::

::: lean thm:cholesky
:::

## Computing the factor

To compute $L$ we do not need $LDL^{\mathsf T}$ first. Compare the entries of $A$ and $LL^{\mathsf T}$ in the lower triangle. For $i \ge j$, the entry $(i, j)$ of $LL^{\mathsf T}$ is the dot product of rows $i$ and $j$ of $L$, and row $j$ ends at column $j$:
$$ a_{jj} = l_{j1}^2 + \dots + l_{jj}^2 , \qquad a_{ij} = l_{i1}l_{j1} + \dots + l_{ij}l_{jj} \quad (i > j) . $$
Go through the columns of $L$ from left to right. In column $j$, the first equation gives $l_{jj}$ from the entries of row $j$ found earlier, and the second gives each $l_{ij}$ below it.

::: algorithm alg:cholesky (Cholesky factorization)
1. for $j = 1, 2, \dots, n$
2. | set $d = a_{jj} - (l_{j1}^2 + \dots + l_{j,j-1}^2)$
3. | if $d \le 0$, stop: $A$ is not positive definite
4. | set $l_{jj} = \sqrt d$
5. | for $i = j + 1, \dots, n$, set $l_{ij} = \bigl(a_{ij} - (l_{i1}l_{j1} + \dots + l_{i,j-1}l_{j,j-1})\bigr) / l_{jj}$
6. return $L$
:::

The number $d$ of step 2 is the pivot $d_j$ of elimination, and step 3 is test 5 of @thm:positive-definite-tests. So the algorithm decides whether $A$ is positive definite, and it is the cheapest way to decide it.

::: example ex:sym-cholesky (A Cholesky factorization)
Let $A = \begin{bmatrix} 4 & 2 & 2 \\ 2 & 5 & 3 \\ 2 & 3 & 6 \end{bmatrix}$. Column 1: $l_{11} = \sqrt4 = 2$, $l_{21} = 2/2 = 1$, $l_{31} = 2/2 = 1$. Column 2: $l_{22} = \sqrt{5 - 1^2} = 2$ and $l_{32} = (3 - 1 \cdot 1)/2 = 1$. Column 3: $l_{33} = \sqrt{6 - 1^2 - 1^2} = 2$. So
$$ \begin{bmatrix} 4 & 2 & 2 \\ 2 & 5 & 3 \\ 2 & 3 & 6 \end{bmatrix} = \begin{bmatrix} 2 & 0 & 0 \\ 1 & 2 & 0 \\ 1 & 1 & 2 \end{bmatrix} \begin{bmatrix} 2 & 1 & 1 \\ 0 & 2 & 1 \\ 0 & 0 & 2 \end{bmatrix} . $$
The pivots of $A$ are the squares $4, 4, 4$ of the diagonal of $L$. To solve $A\mathbf{x} = (8, 10, 11)$, solve $L\mathbf{y} = (8, 10, 11)$ from the top: $\mathbf{y} = (4, 3, 2)$. Then solve $L^{\mathsf T}\mathbf{x} = \mathbf{y}$ from the bottom: $\mathbf{x} = (1, 1, 1)$.
:::

The Go function follows @alg:cholesky line by line. It reads only the lower triangle of $A$.

```go file=examples/A1/chol/chol.go region=cholesky
n := len(a)
l := make(Matrix, n)
for i := range l {
    l[i] = make([]float64, n)
}
for j := 0; j < n; j++ {
    d := a[j][j] // the pivot: a_jj less the squares in row j of L
    for k := 0; k < j; k++ {
        d -= l[j][k] * l[j][k]
    }
    if d <= 0 {
        return nil, ErrNotPositive
    }
    l[j][j] = math.Sqrt(d)
    for i := j + 1; i < n; i++ { // column j of L below the diagonal
        s := a[i][j]
        for k := 0; k < j; k++ {
            s -= l[i][k] * l[j][k]
        }
        l[i][j] = s / l[j][j]
    }
}
return l, nil
```

Solving $A\mathbf{x} = \mathbf{b}$ then takes two triangular solves, forward with $L$ and backward with $L^{\mathsf T}$, as in @ex:sym-cholesky:

```go file=examples/A1/chol/chol.go region=solve
n := len(l)
y := make([]float64, n)
for i := 0; i < n; i++ { // L y = b
    s := b[i]
    for k := 0; k < i; k++ {
        s -= l[i][k] * y[k]
    }
    y[i] = s / l[i][i]
}
x := make([]float64, n)
for i := n - 1; i >= 0; i-- { // L^T x = y: column i of L is row i of L^T
    s := y[i]
    for k := i + 1; k < n; k++ {
        s -= l[k][i] * x[k]
    }
    x[i] = s / l[i][i]
}
return x
```

## Cost and accuracy

The inner loops of step 5 make about $j$ multiplications for each of the $n - j$ entries below the diagonal in column $j$. The sum over $j$ is about $\sum_j j(n - j) \approx n^3/6$ multiplications and as many additions, so about $n^3/3$ operations in all. Elimination for $LU$ costs about $\tfrac23 n^3$. Cholesky saves half, because symmetry lets it compute one triangle only.

It also needs no row exchanges. In @sec:lu, partial pivoting kept the multipliers at most 1 in size to stop round-off from growing. For a positive definite matrix the first equation above gives $l_{j1}^2 + \dots + l_{jj}^2 = a_{jj}$, so no entry of row $j$ of $L$ is larger than $\sqrt{a_{jj}}$, whatever the order of the operations. The entries cannot grow, and the computed factor is accurate without pivoting [@higham2002, Chapter 10].

Large positive definite matrices, such as the matrices of the finite element method in engineering, are mostly zeros. The factor $L$ keeps a zero of $A$ only in some positions. @fig:cholesky-pattern shows how much depends on the order of the unknowns. A matrix with one full row and column first gives a full $L$. The same matrix with that row and column moved last gives an $L$ with no new nonzero entries. Programs for large sparse matrices first choose an order of the unknowns that keeps $L$ sparse [@golubvanloan2013, Section 11.1].

::: figure fig:cholesky-pattern {fig=a1-cholesky-pattern width=0.95}
The nonzero entries of an $8 \times 8$ positive definite matrix and of its Cholesky factor. (a) An arrow matrix with a full first row and column. (b) Its factor $L$ is full: the light cells are the 21 entries that are zero in $A$ and not in $L$. (c) The same matrix with the unknowns in the reverse order. (d) Its factor has the zeros of $A$.
:::

::: pitfall pit:sym-cholesky-not-symmetric
The function reads only the lower triangle. Given a matrix that is not symmetric, it returns the factor of the symmetric matrix with that lower triangle and no error. Check symmetry before you call it, or build the matrix in a way that makes it symmetric, such as $R^{\mathsf T}R$.
:::

::: check chk:sym-cholesky
1. Find the Cholesky factor of $\begin{bmatrix} 9 & 3 \\ 3 & 5 \end{bmatrix}$.
2. Run @alg:cholesky on $\begin{bmatrix} 1 & 2 \\ 2 & 3 \end{bmatrix}$. Where does it stop, and what does that say about the matrix?
3. How many multiplications does @alg:cholesky take for $n = 3$? Count them in @ex:sym-cholesky.
:::
