---
title: The QR algorithm
---

The power method of A1 (@alg:power-method) finds one eigenvalue, the largest in size. The QR algorithm of J. Francis [@francis1961] and V. Kublanovskaya [@kublanovskaya1962] finds all of them, and it is the method behind the eigenvalue routines of every numerical library. It runs in two phases. A finite phase brings the matrix to a form with many zeros, and an iteration then drives the remaining entries below the diagonal to 0.

## The Hessenberg form

::: definition def:nla-hessenberg (Hessenberg matrix)
A square matrix $H$ is an upper **Hessenberg matrix** if $h_{ij} = 0$ whenever $i > j + 1$. It is unreduced if moreover $h_{j + 1, j} \neq 0$ for every $j$.
:::

::: lean def:nla-hessenberg
:::

So all the entries below the subdiagonal are 0. A triangular matrix would be better still, but a finite process of rational operations and square roots cannot reach it in general, since it would give the roots of every polynomial through its companion matrix. The Hessenberg form is the best that a finite process gives.

::: theorem thm:nla-hessenberg (Reduction to Hessenberg form) {lean="none: the proof is long: an induction on the columns with one Householder reflection for each column"}
For every real $n \times n$ matrix $A$ there is an orthogonal $Q$, a product of $n - 2$ Householder reflections, such that $Q^{\mathsf T} A Q$ is upper Hessenberg.
:::

::: proof
We work on the columns $k = 1, \dots, n - 2$ in turn, and we assume that the columns before $k$ already have zeros below their subdiagonal. By @prop:orth-householder-target there is a reflection $P_k$ that acts on the coordinates $k + 1, \dots, n$ only and maps the entries $k + 1, \dots, n$ of column $k$ to a multiple of $e_{k + 1}$. Multiplication on the left by $P_k$ makes the entries $k + 2, \dots, n$ of column $k$ zero and leaves the rows $1, \dots, k$ unchanged. Multiplication on the right by $P_k = P_k^{\mathsf T}$ mixes only the columns $k + 1, \dots, n$, so the zeros of the columns $1, \dots, k$ stay. After $n - 2$ steps, $Q = P_1 P_2 \cdots P_{n - 2}$.
:::

A reflection that made column 1 zero below the diagonal would act on all the rows, and its product on the right would fill column 1 again. That is why the reduction stops one row lower. It costs about $\frac{10}{3} n^3$ operations, and `Hessenberg` in `examples/A2/qralg` carries it out.

## The QR step

::: theorem thm:nla-qr-step (A QR step)
Let $H$ be an $n \times n$ upper Hessenberg matrix and $s$ a real number. Let $G_1, \dots, G_{n - 1}$ be the plane rotations, $G_k$ in the coordinates $k$ and $k + 1$, that reduce $H - sI$ to an upper triangular $R = G_{n - 1}^{\mathsf T} \cdots G_1^{\mathsf T} (H - sI)$, and let $Q = G_1 \cdots G_{n - 1}$. Then
$$ H' = RQ + sI = Q^{\mathsf T} H Q , $$ {#eq:nla-qr-step}
so $H'$ has the eigenvalues of $H$, and $H'$ is upper Hessenberg.
:::

::: proof
From $H - sI = QR$ we get $R = Q^{\mathsf T}(H - sI)$, so $RQ + sI = Q^{\mathsf T}(H - sI) Q + sI = Q^{\mathsf T} H Q$. A similarity keeps the eigenvalues. For the shape, $RQ = R G_1 \cdots G_{n - 1}$, and multiplication on the right by $G_k$ combines the columns $k$ and $k + 1$. Below the diagonal it can fill only the position $(k + 1, k)$. Starting from the triangular $R$, the $n - 1$ products fill at most the subdiagonal.
:::

::: lean thm:nla-qr-step
:::

If $s$ is not an eigenvalue, $H - sI$ is invertible, and its QR factorization is unique up to the signs of the columns of $Q$. So the same holds for every QR factorization. One step costs about $6n^2$ multiplications, against $n^3$ for a dense matrix. In Go the step stores the rotations, applies them to the rows, and then to the columns of $R$:

```go file=examples/A2/qralg/qralg.go region=step
c := make([]float64, n)
sn := make([]float64, n)
for k := 0; k < n-1; k++ { // rotate rows k, k+1 to zero r[k+1][k]
    x, y := r[k][k], r[k+1][k]
    d := math.Hypot(x, y)
    c[k], sn[k] = 1, 0
    if d > 0 {
        c[k], sn[k] = x/d, y/d
    }
    for j := k; j < n; j++ {
        a, b := r[k][j], r[k+1][j]
        r[k][j] = c[k]*a + sn[k]*b
        r[k+1][j] = -sn[k]*a + c[k]*b
    }
}
for k := 0; k < n-1; k++ { // R Q: rotate columns k, k+1 back
    top := k + 2
    if top > n {
        top = n
    }
    for i := 0; i < top; i++ {
        a, b := r[i][k], r[i][k+1]
        r[i][k] = c[k]*a + sn[k]*b
        r[i][k+1] = -sn[k]*a + c[k]*b
    }
}
for i := 0; i < n; i++ {
    r[i][i] += s
}
```

## Why the steps converge

Take $s = 0$ and write $H_0 = A$ and $H_{k - 1} = Q_k R_k$, $H_k = R_k Q_k$. By induction, $A^k = (Q_1 \cdots Q_k)(R_k \cdots R_1)$ (@exr:nla-qr-power), which is a QR factorization of $A^k$. So the first column of $Q_1 \cdots Q_k$ is $A^k e_1$ scaled to length 1, the vector of the power method. The first $j$ columns span $A^k$ applied to the span of $e_1, \dots, e_j$. If the eigenvalues have distinct sizes $\lvert \lambda_1 \rvert > \cdots > \lvert \lambda_n \rvert$, these spans converge to invariant subspaces, and the entry $(j + 1, j)$ of $H_k$ tends to 0 like $\lvert \lambda_{j + 1} / \lambda_j \rvert^k$. @fig:nla-opening shows this with the ratio $1/2$.

A ratio near 1 makes this slow, and a shift repairs it. From $A^{-k} = (R_k \cdots R_1)^{-1} (Q_1 \cdots Q_k)^{\mathsf T}$ the last column of $Q_1 \cdots Q_k$ is $(A^{\mathsf T})^{-k} e_n$ scaled, so it runs inverse iteration. With a shift $s$ it runs inverse iteration with $(A^{\mathsf T} - sI)^{-1}$, and the entry $(n, n - 1)$ shrinks by the factor $\lvert \lambda_n - s \rvert / \lvert \lambda_{n - 1} - s \rvert$ at each step, where $\lambda_n$ is the eigenvalue nearest to $s$ and $\lambda_{n - 1}$ the next nearest. A shift close to $\lambda_n$ makes the factor tiny. The Rayleigh shift $s = h_{nn}$ is the current estimate of $\lambda_n$, and it doubles the number of correct digits at each step. The Wilkinson shift, the eigenvalue of the last $2 \times 2$ block of $H$ nearer to $h_{nn}$, does as well and avoids the cases where the Rayleigh shift stalls (@exr:nla-qr-by-hand). @fig:nla-qr-convergence compares the three choices.

::: figure fig:nla-qr-convergence {fig=a2-nla-qr-convergence width=0.95}
The size of the entry $(6, 5)$ of $H_k$ for the matrix of @fig:nla-opening. With no shift (circles) it falls by the factor $\lambda_6 / \lambda_5 = 1/2$ per step. With the Rayleigh shift $s = h_{nn}$ and with the Wilkinson shift it falls below $10^{-15}$ within six steps.
:::

When $\lvert h_{n, n - 1} \rvert$ is below a tolerance times $\lvert h_{n - 1, n - 1} \rvert + \lvert h_{nn} \rvert$, we set it to 0. Then $h_{nn}$ is an eigenvalue of a matrix within the tolerance of $H$, and we continue with the first $n - 1$ rows and columns. This is deflation.

::: algorithm alg:nla-qr (Shifted QR algorithm)
1. reduce $A$ to Hessenberg form $H$ by @thm:nla-hessenberg
2. while $H$ is larger than $1 \times 1$
3. | if $\lvert h_{n, n - 1} \rvert$ is below the tolerance, record $h_{nn}$ and remove the last row and column
4. | else take the Wilkinson shift $s$ and replace $H$ by $RQ + sI$ by @thm:nla-qr-step
5. record the last entry
:::

In practice about two steps per eigenvalue suffice, so the whole algorithm costs about $10 n^3$ operations, most of them in the reduction. Every step is orthogonal, so by the argument of @prop:nla-householder-stable the computed eigenvalues are the exact ones of a matrix $A + E$ with $\lVert E \rVert_2$ a modest multiple of $u \lVert A \rVert_2$. A real matrix can have complex eigenvalues, and real shifts cannot converge to them. Francis's double shift handles them in real arithmetic (@exr:nla-francis). For a symmetric matrix the Hessenberg form is tridiagonal, and a step costs only $O(n)$ (@exr:nla-tridiagonal).

::: check chk:nla-qr-algorithm
1. Which entries of a $5 \times 5$ upper Hessenberg matrix must be 0?
2. Why does the QR step keep the eigenvalues?
3. With the eigenvalues $10$, $9.9$ and $1$ and no shift, which subdiagonal entry tends to 0 slowly?
:::
