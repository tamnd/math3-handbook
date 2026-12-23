---
title: Positive definite, band and tridiagonal systems
---

The natural cubic spline of Chapter 3 with 1,000 knots needs the solution of the system @eq:itp-spline-system of order 999. Dense LU would spend $\frac{2}{3} \cdot 999^{3} \approx 6.6 \cdot 10^{8}$ flops on it. But each row has at most three nonzero entries, next to the diagonal, and elimination never needs to touch the zeros far from it. The solve then costs about $8 \cdot 999 \approx 8{,}000$ flops, and as we prove below, no row exchanges are needed. This section collects the structures that make elimination cheaper or safer: positive definite matrices, band matrices and diagonally dominant matrices.

## Band matrices

::: definition def:dls-band (Band matrix)
An $n \times n$ matrix $A$ is a **band matrix** with lower bandwidth $p$ and upper bandwidth $q$ if $a_{ij} = 0$ whenever $i > j + p$ or $j > i + q$. A band matrix with $p = q = 1$ is a **tridiagonal matrix**.
:::

::: lean def:dls-band
:::

Example: the matrix of @eq:itp-spline-system is tridiagonal. The matrix of the second difference $-u_{i - 1} + 2u_i - u_{i + 1}$ on a line is tridiagonal; on a square grid of $m \times m$ points, numbered row by row, it is a band matrix with $p = q = m$.

Non-example: a matrix with a full last row and last column and a diagonal elsewhere (an arrow pointing down and right) has bandwidth $n - 1$, although it has only $3n - 2$ nonzero entries. Bandwidth depends on the order of the unknowns.

::: proposition prop:dls-band-lu (LU of a band matrix) {lean="none: the proof is long: an induction on the steps of elimination that follows the zero entries"}
Let $A$ have lower bandwidth $p$ and upper bandwidth $q$.

1. If elimination without pivoting runs to the end, then $L$ has lower bandwidth $p$, $U$ has upper bandwidth $q$, and the factorization costs at most $n(2pq + p)$ flops.
2. With partial pivoting, $U$ has upper bandwidth at most $p + q$, and each column of $L$ has at most $p$ nonzero entries below the diagonal.
:::

::: proof
(1) By induction on the step $k$. Suppose the remaining block has the band form. Column $k$ has nonzeros only in rows $k, \dots, k + p$ and row $k$ only in columns $k, \dots, k + q$. So step $k$ computes at most $p$ multipliers, each by one division, and changes only the entries $(i, j)$ with $k < i \le k + p$ and $k < j \le k + q$, each by one multiplication and one subtraction. For such an entry $i - j \le (k + p) - (k + 1) < p$ and $j - i \le (k + q) - (k + 1) < q$, so every changed entry lies in the band and the zeros outside it stay zero. So the band form is kept, and step $k$ costs at most $p + 2pq$ flops.

(2) At step $k$ the candidates for the pivot are in rows $k, \dots, k + p$. Row $k + p$ has nonzeros up to column $k + p + q$, so after the exchange row $k$ of $U$ has nonzeros up to column $k + p + q$. The multipliers of step $k$ are the entries in rows $k + 1, \dots, k + p$ of column $k$, so each column of $L$ has at most $p$ of them. An induction on $k$ shows that row $i$ of every remaining block has nonzeros only up to column $i + p + q$ (@exr:dls-band-pivot).
:::

For $p, q \ll n$ the cost $2npq$ is linear in $n$, and the storage is $n(p + q + 1)$ numbers instead of $n^{2}$. @fig:dls-band shows the patterns for a matrix with $p = 2$ and $q = 1$.

::: figure fig:dls-band {fig=c1-dls-band width=0.95}
The nonzero pattern of a random $10 \times 10$ band matrix with $p = 2$ and $q = 1$ (a), of the factors $L$ (b) and $U$ (c) of elimination without pivoting, and of $U$ with partial pivoting (d). Without pivoting the factors stay in the band. With pivoting, a row from up to $p$ places below can become the pivot row, and $U$ gets upper bandwidth $p + q = 3$; the entries outside the band of $U$ in (c) are in accent.
:::

## Positive definite matrices

For a symmetric [[positive-definite|positive definite]] matrix the [[cholesky-factorization|Cholesky factorization]] $A = LL^{\mathsf T}$ of A1 (@thm:cholesky) needs no pivoting, costs $\frac{1}{3} n^{3}$ flops, half of LU, and keeps any band structure of $A$. The Go function `Cholesky` computes $L$ column by column, and returns an error if a pivot is not positive:

```go file=examples/C1/linsys/linsys.go region=cholesky
for j := 0; j < n; j++ {
    s := A[j][j]
    for k := 0; k < j; k++ {
        s -= L[j][k] * L[j][k]
    }
    if s <= 0 {
        return nil, ErrNotPositive
    }
    L[j][j] = math.Sqrt(s)
    for i := j + 1; i < n; i++ {
        t := A[i][j]
        for k := 0; k < j; k++ {
            t -= L[i][k] * L[j][k]
        }
        L[i][j] = t / L[j][j]
    }
}
```

No pivoting is needed because the entries cannot grow. Row $i$ of $L L^{\mathsf T} = A$ gives $\sum_{k \le i} l_{ik}^{2} = a_{ii}$, so $\lvert l_{ik} \rvert \le \sqrt{a_{ii}}$ for every $k$. The rounding errors are bounded in the same way.

::: theorem thm:dls-cholesky-stable (Backward error of Cholesky) {lean="none: the proof is long: an induction on the columns in the standard model of this library"}
Let $A$ be symmetric positive definite of order $n$ with $(n + 1) u < 1$, and suppose that the Cholesky factorization in floating point runs to the end with computed factor $\hat{L}$. Then $\hat{L} \hat{L}^{\mathsf T} = A + \Delta A$ with
$$ \lvert \Delta a_{ij} \rvert \le \frac{\gamma_{n + 1}}{1 - \gamma_{n + 1}} \sqrt{a_{ii} a_{jj}} \quad \text{for all } i, j . $$
:::

::: proof
The proof of @thm:dls-wilkinson applies to the loops of `Cholesky` with one change: the diagonal entry is $\hat{l}_{jj} = \operatorname{fl}(\sqrt{s})$, and the square root adds one more rounding factor. So $\lvert \Delta A \rvert \le \gamma_{n + 1} \lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T}$. Write $\ell_i$ for row $i$ of $\hat{L}$. By the Cauchy-Schwarz inequality, $(\lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T})_{ij} = \sum_k \lvert \hat{l}_{ik} \rvert \lvert \hat{l}_{jk} \rvert \le \lVert \ell_i \rVert_2 \lVert \ell_j \rVert_2$. The diagonal entry of the first statement gives $\lVert \ell_i \rVert_2^{2} = a_{ii} + \Delta a_{ii} \le a_{ii} + \gamma_{n + 1} \lVert \ell_i \rVert_2^{2}$, so $\lVert \ell_i \rVert_2^{2} \le a_{ii}/(1 - \gamma_{n + 1})$. Hence $\lvert \Delta a_{ij} \rvert \le \gamma_{n + 1} \sqrt{a_{ii} a_{jj}}/(1 - \gamma_{n + 1})$.
:::

The bound has no growth factor, so Cholesky is backward stable for every positive definite matrix. The factorization runs to the end when $\kappa_2(A) u$ is small enough compared with a power of $n$ [@higham2002, Chapter 10]. Otherwise rounding can make a pivot negative, and the matrix is too ill conditioned for the precision. The solve with $\hat{L}$ and $\hat{L}^{\mathsf T}$ has a backward error of the same kind (@exr:dls-cholesky-solve).

## Diagonal dominance

::: definition def:dls-diagonally-dominant (Strictly diagonally dominant)
A square matrix $A$ is **strictly diagonally dominant** by rows if $\lvert a_{ii} \rvert > \sum_{j \ne i} \lvert a_{ij} \rvert$ for every $i$, and by columns if $A^{\mathsf T}$ is strictly diagonally dominant by rows.
:::

::: lean def:dls-diagonally-dominant
:::

Example: the spline matrix has the diagonal entry $2(h_{i - 1} + h_i)$ and the off-diagonal sum $h_{i - 1} + h_i$, so it is strictly diagonally dominant by rows. The matrix of the second difference, with rows $(-1, 2, -1)$, is not: equality holds in the inner rows. It is positive definite instead.

::: theorem thm:dls-diagonal-dominance (Elimination on diagonally dominant matrices)
Let $A$ be strictly diagonally dominant by rows. Then elimination without pivoting runs to the end, every remaining block is strictly diagonally dominant by rows, and the growth factor satisfies $\rho_n \le 2$.
:::

::: proof
Consider the first step; the others are the same step on the remaining block. Since $\lvert a_{11} \rvert > \sum_{j \ge 2} \lvert a_{1j} \rvert \ge 0$, the pivot is not zero. The new entries are $a'_{ij} = a_{ij} - a_{i1} a_{1j} / a_{11}$ for $i, j \ge 2$. For a row $i \ge 2$,
$$ \sum_{j \ge 2, \, j \ne i} \lvert a'_{ij} \rvert \le \sum_{j \ge 2, \, j \ne i} \lvert a_{ij} \rvert + \frac{\lvert a_{i1} \rvert}{\lvert a_{11} \rvert} \sum_{j \ge 2, \, j \ne i} \lvert a_{1j} \rvert , \qquad \lvert a'_{ii} \rvert \ge \lvert a_{ii} \rvert - \frac{\lvert a_{i1} \rvert}{\lvert a_{11} \rvert} \lvert a_{1i} \rvert . $$
Subtract: $\lvert a'_{ii} \rvert - \sum_{j \ge 2, j \ne i} \lvert a'_{ij} \rvert \ge \lvert a_{ii} \rvert - \sum_{j \ge 2, j \ne i} \lvert a_{ij} \rvert - \frac{\lvert a_{i1} \rvert}{\lvert a_{11} \rvert} \sum_{j \ge 2} \lvert a_{1j} \rvert \ge \lvert a_{ii} \rvert - \sum_{j \ne i} \lvert a_{ij} \rvert > 0$, where we used $\sum_{j \ge 2} \lvert a_{1j} \rvert \le \lvert a_{11} \rvert$. So the remaining block is strictly diagonally dominant by rows, and by induction every pivot is nonzero.

For the growth, the same estimate without the term $j = i$ removed gives $\sum_{j \ge 2} \lvert a'_{ij} \rvert \le \sum_{j \ge 2} \lvert a_{ij} \rvert + \lvert a_{i1} \rvert = \sum_{j} \lvert a_{ij} \rvert$. So the sum of the absolute values in a row never increases during the elimination, and every entry of every intermediate matrix in row $i$ is at most $\sum_j \lvert a_{ij} \rvert < 2 \lvert a_{ii} \rvert \le 2 \max \lvert a_{ij} \rvert$. Hence $\rho_n \le 2$.
:::

::: lean thm:dls-diagonal-dominance
:::

By @thm:dls-wilkinson and @cor:dls-normwise, elimination without pivoting is then backward stable. For a matrix that is strictly diagonally dominant by columns, partial pivoting makes no exchanges at all (@exr:dls-dominance-columns), and again $\rho_n \le 2$.

## The Thomas algorithm

For a tridiagonal matrix with subdiagonal $a_2, \dots, a_n$, diagonal $b_1, \dots, b_n$ and superdiagonal $c_1, \dots, c_{n - 1}$, the factors of @prop:dls-band-lu are $L$ with the subdiagonal $m_2, \dots, m_n$ and $U$ with the diagonal $u_1, \dots, u_n$ and the superdiagonal $c_i$ unchanged. Elimination reduces to three short recurrences.

::: proposition prop:dls-thomas (The Thomas algorithm)
If elimination without pivoting on the tridiagonal matrix runs to the end, the solution of $Ax = d$ is given by
$$ u_1 = b_1 , \quad m_i = \frac{a_i}{u_{i - 1}} , \quad u_i = b_i - m_i c_{i - 1} , \quad y_1 = d_1 , \quad y_i = d_i - m_i y_{i - 1} \quad (i = 2, \dots, n) , $$
$$ x_n = \frac{y_n}{u_n} , \qquad x_i = \frac{y_i - c_i x_{i + 1}}{u_i} \quad (i = n - 1, \dots, 1) , $$
and costs $8n - 7$ flops.
:::

::: proof
The recurrences for $m_i$ and $u_i$ are step $i - 1$ of elimination: only one multiplier is nonzero, and only the diagonal entry of the next row changes. The recurrence for $y_i$ is forward substitution with the unit bidiagonal $L$, and the last line is back substitution with the bidiagonal $U$. The forward sweep costs one division, two multiplications and two subtractions for each $i \ge 2$, so $5(n - 1)$ flops. The back sweep costs $1 + 3(n - 1)$. The total is $8(n - 1) + 1 = 8n - 7$.
:::

::: lean prop:dls-thomas
:::

The solve of a tridiagonal system by these recurrences is called the **Thomas algorithm**. The Go function `Thomas` overwrites a copy of $d$ by $y$ and then by $x$:

```go file=examples/C1/linsys/linsys.go region=thomas
u[0] = b[0]
for i := 1; i < n; i++ {
    m := a[i] / u[i-1] // the multiplier l_i
    u[i] = b[i] - m*c[i-1]
    x[i] -= m * x[i-1] // forward substitution, Ly = d
}
x[n-1] /= u[n-1]
for i := n - 2; i >= 0; i-- { // back substitution, Ux = y
    x[i] = (x[i] - c[i]*x[i+1]) / u[i]
}
```

By @thm:dls-diagonal-dominance the recurrences are safe for the spline system of @prop:itp-spline-system and for any strictly diagonally dominant tridiagonal matrix. They are also safe for positive definite tridiagonal matrices, since elimination without pivoting on a positive definite matrix has $\rho_n \le 1$ (@exr:dls-cholesky-positive).

Non-example: for $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ the Thomas algorithm divides by $u_1 = 0$, although the matrix is a permutation. A general tridiagonal system needs partial pivoting, and then $U$ has two superdiagonals.

::: pitfall pit:dls-band-inverse
The inverse of a band matrix is in general full. The inverse of the tridiagonal matrix with rows $(-1, 2, -1)$ has no zero entries. Store and use the factors, which stay in the band.
:::

::: check chk:dls-band
1. What are the lower and upper bandwidths of an upper bidiagonal matrix?
2. How many flops does the Thomas algorithm take for $n = 1{,}000$?
3. Is $\begin{pmatrix} 3 & 1 & 1 \\ 1 & 3 & 1 \\ 2 & 0 & 3 \end{pmatrix}$ strictly diagonally dominant by rows? By columns?
:::
