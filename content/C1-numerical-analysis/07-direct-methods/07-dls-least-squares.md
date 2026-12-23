---
title: Least squares problems
---

Fit a polynomial of degree 9 to 50 equally spaced values on $[0, 1]$, taken from $p(t) = 1 + t + \dots + t^{9}$, so that the exact coefficients are all 1 and the fit is exact. Solved by the normal equations with Cholesky, the computed coefficients have an error of $1.5 \cdot 10^{-4}$. Solved by Householder QR, the error is $1.8 \cdot 10^{-10}$. Both methods are backward stable for the system they solve, so the six digits of difference must come from the systems themselves. This section explains the difference and shows when it matters.

## Two ways to solve the problem

Let $A$ be $m \times n$ with $m \ge n$ and rank $n$. The [[least-squares-solution|least squares solution]] minimizes $\lVert Ax - b \rVert_2$. By @thm:normal-equations it solves the [[normal-equations|normal equations]] $A^{\mathsf T} A x = A^{\mathsf T} b$. The matrix $A^{\mathsf T} A$ is symmetric positive definite, so Cholesky applies: form $A^{\mathsf T} A$ in $mn^{2}$ flops, using its symmetry, and factor it in $\frac{1}{3} n^{3}$.

The other way uses the [[qr-factorization|QR factorization]] $A = QR$ by [[householder-reflection|Householder reflections]] (@alg:householder-qr). Since $Q$ is orthogonal, $\lVert Ax - b \rVert_2 = \lVert Rx - Q^{\mathsf T} b \rVert_2$, and the minimum is attained at the solution of the triangular system $R_1 x = c_1$, where $R_1$ is the top $n \times n$ block of $R$ and $c_1$ the first $n$ entries of $Q^{\mathsf T} b$. The Go function `LeastSquares` applies the reflections to the extended matrix $[A \; b]$, so it never forms $Q$:

```go file=examples/C1/linsys/linsys.go region=householder-ls
for k := 0; k < n; k++ {
    norm := 0.0
    for i := k; i < m; i++ {
        norm = math.Hypot(norm, a[i][k])
    }
    if a[k][k] > 0 { // map column k to -sign(a_kk)||x|| e_k: no cancellation in v_k
        norm = -norm
    }
    vv := 0.0
    for i := k; i < m; i++ {
        v[i] = a[i][k]
        vv += v[i] * v[i]
    }
    vv += -2*v[k]*norm + norm*norm
    v[k] -= norm
    for j := k; j <= n; j++ { // apply I - 2vv^T/(v^Tv) to column j of [A b]
        s := 0.0
        for i := k; i < m; i++ {
            s += v[i] * a[i][j]
        }
        s *= 2 / vv
        for i := k; i < m; i++ {
            a[i][j] -= s * v[i]
        }
    }
}
x := make([]float64, n)
for i := range x {
    x[i] = a[i][n] // the first n entries of Q^T b
}
BackSub(a[:n], x) // Rx = (Q^T b)_{1..n}
```

The cost is $2mn^{2} - \frac{2}{3} n^{3}$ flops, about twice that of the normal equations when $m \gg n$. By @prop:nla-householder-stable the computed $\hat{x}$ is the exact least squares solution for a matrix $A + \Delta A$ with $\lVert \Delta a_j \rVert_2 \le c_{mn} u \lVert a_j \rVert_2$ for each column, and for a slightly changed $b$ [@higham2002, Chapter 20].

## The condition number is squared

For a matrix of full rank we use $\kappa_2(A) = \sigma_1 / \sigma_n$, the ratio of the largest and the smallest [[singular-value|singular values]]. For a square matrix this is the [[condition-number|condition number]] in the 2-norm.

::: proposition prop:dls-normal-equations-condition (Condition of the normal equations) {lean="none: Mathlib has no singular values of a rectangular matrix, so no condition number kappa_2"}
If $A$ is $m \times n$ with rank $n$, then $\kappa_2(A^{\mathsf T} A) = \kappa_2(A)^{2}$.
:::

::: proof
Write the [[svd|singular value decomposition]] $A = U \Sigma V^{\mathsf T}$, with $\Sigma$ the $m \times n$ matrix with $\sigma_1 \ge \dots \ge \sigma_n > 0$ on the diagonal. Then $A^{\mathsf T} A = V (\Sigma^{\mathsf T} \Sigma) V^{\mathsf T}$, and $\Sigma^{\mathsf T} \Sigma = \operatorname{diag}(\sigma_1^{2}, \dots, \sigma_n^{2})$. This is an orthogonal diagonalization of the symmetric matrix $A^{\mathsf T} A$, so its singular values are $\sigma_i^{2}$, and $\kappa_2(A^{\mathsf T} A) = \sigma_1^{2} / \sigma_n^{2}$.
:::

The rounding errors in forming $A^{\mathsf T} A$ and $A^{\mathsf T} b$, and in Cholesky, are of relative size $u$ for the normal equations. So by @thm:man-perturbation the computed solution has a relative error of the size $\kappa_2(A)^{2} u$, even when the data fit exactly. Householder QR gives an error of the size $\kappa_2(A) u$ in that case. In the example above, $\kappa_2(A) \approx 3.6 \cdot 10^{6}$ for degree 9, so $\kappa_2(A) u \approx 4 \cdot 10^{-10}$ and $\kappa_2(A)^{2} u \approx 1.4 \cdot 10^{-3}$. Both errors are at or below these sizes.

@fig:dls-least-squares shows the two errors for all degrees up to 14. On the scale of powers of ten the accent line rises about twice as fast as the black line, as the squared condition number predicts. At $d = 12$, $\kappa_2(A) \approx 6.8 \cdot 10^{8}$ and $\kappa_2(A)^{2} \approx 4.6 \cdot 10^{17}$ is about 50 times $1/u$, so the computed $A^{\mathsf T} A$ is not positive definite and Cholesky fails, while QR still gives 7 correct digits.

::: figure fig:dls-least-squares {fig=c1-dls-least-squares width=0.9}
The largest error of a coefficient in the least squares fit of $1 + t + \dots + t^{d}$ at 50 equally spaced points of $[0, 1]$, in the monomial basis, against the degree $d$, on a scale of powers of ten. Black: Householder QR. Accent: the normal equations with Cholesky; from $d = 12$ on, where $\kappa_2(A)^{2} u$ is 50 or more, Cholesky meets a pivot that is not positive, and the hollow points at the top mark these failures.
:::

Non-example: the normal equations can fail although $A$ is well conditioned for the precision. Take the Läuchli matrix [@lauchli1961]
$$ A = \begin{pmatrix} 1 & 1 \\ \epsilon & 0 \\ 0 & \epsilon \end{pmatrix} , \qquad A^{\mathsf T} A = \begin{pmatrix} 1 + \epsilon^{2} & 1 \\ 1 & 1 + \epsilon^{2} \end{pmatrix} . $$
For $\epsilon = 10^{-9}$ the matrix $A$ has rank 2 and $\kappa_2(A) \approx 1.4 \cdot 10^{9}$, so QR solves the problem with about 7 correct digits. But $\epsilon^{2} = 10^{-18}$ is below $u$, so $\operatorname{fl}(1 + \epsilon^{2}) = 1$, and the computed $A^{\mathsf T} A$ is the singular matrix with all entries 1. The information in $A$ was lost when the products were formed, before any equation was solved.

## When the residual is large

The squared condition number is not only a defect of the normal equations. The least squares problem itself is more sensitive when the fit is poor. A perturbation of $A$ of relative size $\epsilon$ changes the solution by a relative amount of order
$$ \epsilon \left( \kappa_2(A) + \kappa_2(A)^{2} \frac{\lVert r \rVert_2}{\lVert A \rVert_2 \lVert x \rVert_2} \right) , $$
where $r = b - Ax$ is the residual at the solution [@bjorck1996, Chapter 1]. When the residual is small, the first term dominates, and QR is better than the normal equations by a factor $\kappa_2(A)$. When the residual is large, any method has the $\kappa^{2}$ term, and the normal equations lose little. They are also faster, and they are the method of choice when $\kappa_2(A)$ is small, say below $10^{3}$, since then $\kappa_2(A)^{2} u$ is still small.

::: pitfall pit:dls-monomials
The monomials $1, t, \dots, t^{d}$ on $[0, 1]$ make a badly conditioned basis: $\kappa_2(A)$ grows by a factor of about 6 per degree in @fig:dls-least-squares. No solver can repair this. Use a basis of [[orthogonal-polynomial|orthogonal polynomials]] or of Chebyshev polynomials for fits of high degree (@sec:bap-least-squares).
:::

::: check chk:dls-least-squares
1. If $\kappa_2(A) = 10^{5}$, about how many correct digits do the normal equations and Householder QR give in double precision, for data with a small residual?
2. Why does `LeastSquares` apply the reflections to $[A \; b]$ instead of forming $Q$?
3. For which $\epsilon$ does the computed $A^{\mathsf T} A$ of the Läuchli matrix become exactly singular?
:::
