---
title: Computing
---

The formula $\hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf{y}$ suggests a program: form $X^{\mathsf T}X$, solve the normal equations, done. For many data sets this works. For some it returns numbers with no correct digit, with no warning. This section shows why, and computes the fit with Householder QR instead, as statistical programs do.

## Two routes to the same estimate

The first route forms $X^{\mathsf T}X$ and $X^{\mathsf T}\mathbf{y}$, and solves the normal equations by Cholesky's method, since $X^{\mathsf T}X$ is positive definite. The second route factors $X = Q_1R$, where $Q_1$ is $n \times p$ with orthonormal columns and $R$ is upper triangular, and solves $R\hat{\boldsymbol{\beta}} = Q_1^{\mathsf T}\mathbf{y}$ by back substitution (@thm:least-squares-qr). In exact arithmetic the two give the same answer, since $R^{\mathsf T}R = X^{\mathsf T}X$.

In floating point they differ. A solver of a system with the matrix $A$ can lose about $\log_{10}\kappa(A)$ decimal digits of the about 16 digits of double precision, where $\kappa$ is the condition number of @def:condition-number. The singular values of $X^{\mathsf T}X$ are the squares of those of $X$, so
$$ \kappa(X^{\mathsf T}X) = \kappa(X)^2 . $$
The normal equations double the number of lost digits before they start. The QR route works with $X$ itself, and its error is governed by $\kappa(X)$ for a fit with small residuals.

::: example ex:ols-ill-conditioned (A polynomial on a short interval)
Take the 30 points $x_i = 10 + \frac{i}{29}$, $i = 0, \dots, 29$, the columns $1, x, x^2, x^3, x^4$, all coefficients equal to 1, and $\mathbf{y} = X\boldsymbol{\beta}$ with no noise. The columns are nearly parallel, since $x^4$ hardly differs from a combination of lower powers on $[10, 11]$. Here $\kappa(X) = 3.0 \cdot 10^{10}$ and $\kappa(X^{\mathsf T}X) = 3.1 \cdot 10^{19}$, more than the inverse $4.5 \cdot 10^{15}$ of the machine precision. The test `TestIllConditioned` of the package solves the problem both ways. Householder QR returns $\hat{\boldsymbol{\beta}}$ with the relative error $9.6 \cdot 10^{-7}$. The normal equations return a vector with the relative error 45: no digit is right. For degree 5, $\kappa(X^{\mathsf T}X) = 4.3 \cdot 10^{21}$, and Cholesky's method stops, because the computed $X^{\mathsf T}X$ is not positive definite.
:::

The condition numbers grow fast with the degree: $\kappa(X)$ is $1.6 \cdot 10^5$, $6.8 \cdot 10^7$, $3.0 \cdot 10^{10}$ and $1.3 \cdot 10^{13}$ for the degrees 2 to 5. Much of this is self-made. Replace $x$ by $t = \frac{x - \bar x}{s_x}$ before forming the powers, and the design of degree 4 has $\kappa = 14.7$. The fitted values are the same, since the columns span the same space.

## Householder QR

A Householder reflection $I - 2\frac{\mathbf{v}\mathbf{v}^{\mathsf T}}{\mathbf{v}^{\mathsf T}\mathbf{v}}$ maps a chosen vector onto a multiple of $\mathbf{e}_1$ (@def:householder-reflection). Applied to the columns of $X$ one at a time, such reflections make $X$ upper triangular. Each reflection is orthogonal, so it keeps lengths and does not raise the condition number. Alston Householder introduced this triangularization in 1958 [@householder1958], and Gene Golub used it in 1965 to solve least squares problems without the matrix of the normal equations [@golub1965b].

::: algorithm alg:ols-qr (Least squares by Householder QR)
Input: an $n \times p$ matrix $X$ with $n \ge p$, and $\mathbf{y} \in \mathbb{R}^n$. Output: $\hat{\boldsymbol{\beta}}$, or a report that the columns are dependent.

1. Copy $X$ into $R$. For $k = 1, \dots, p$:
2. Let $\mathbf{a}$ be the entries $k, \dots, n$ of column $k$ of $R$. If $\lVert\mathbf{a}\rVert$ is below a small tolerance times the size of $X$, stop: column $k$ is in the span of the earlier columns.
3. Let $\alpha = -\operatorname{sign}(a_1)\lVert\mathbf{a}\rVert$ and $\mathbf{v} = \mathbf{a} - \alpha\mathbf{e}_1$. Apply the reflection of $\mathbf{v}$ to the rows $k, \dots, n$ of the columns $k, \dots, p$ of $R$, and keep $\mathbf{v}$.
4. Apply the $p$ stored reflections, in order, to $\mathbf{y}$, and let $\mathbf{c}$ be the first $p$ entries of the result.
5. Solve the triangular system $R\hat{\boldsymbol{\beta}} = \mathbf{c}$, with the upper $p \times p$ block of $R$, by back substitution.
:::

The sign of $\alpha$ is the opposite of the sign of $a_1$, so that $a_1 - \alpha$ is a sum of two numbers of the same sign, and no digits cancel. The program does not form $Q_1$ to solve the problem. It keeps the vectors $\mathbf{v}$ and applies the reflections to $\mathbf{y}$. Here is step 3 in `HouseholderQR`:

```go file=examples/P2/regress/regress.go region=householder
norm := colNorm(R, k, k) // the length of the column below row k
if norm <= 1e-13*scale {
    return nil, ErrRank // column k is in the span of the others
}
alpha := -math.Copysign(norm, R[k][k])
v := make([]float64, n-k)
for i := k; i < n; i++ {
    v[i-k] = R[i][k]
}
v[0] -= alpha // v = a - alpha e_1, with no cancellation
vv := dot(v, v)
for j := k; j < p; j++ { // apply H = I - 2 v v^T / (v^T v)
    s := 0.0
    for i := k; i < n; i++ {
        s += v[i-k] * R[i][j]
    }
    s *= 2 / vv
    for i := k; i < n; i++ {
        R[i][j] -= s * v[i-k]
    }
}
```

The variable `scale` is the largest column length of $X$, and the test of step 2 catches a rank-deficient design, such as the dummy trap of @pit:ols-dummy-trap, with the error `ErrRank`. Step 3 costs about $2(n - k)(p - k)$ multiplications and as many additions, so the whole factorization costs about $2np^2 - \frac23p^3$ operations. Forming $X^{\mathsf T}X$ costs about $np^2$, so QR is at most twice as slow, a small price.

## The diagnostics from the factorization

The factorization gives the other quantities of the chapter without forming $X^{\mathsf T}X$. From $X = Q_1R$ and $Q_1^{\mathsf T}Q_1 = I$,
$$ H = Q_1R(R^{\mathsf T}R)^{-1}R^{\mathsf T}Q_1^{\mathsf T} = Q_1Q_1^{\mathsf T} , \qquad (X^{\mathsf T}X)^{-1} = R^{-1}R^{-\mathsf T} . $$
So the hat value $h_{ii}$ is the squared length of row $i$ of $Q_1$, and the standard errors need only the inverse of the triangular matrix $R$. `Fit` computes the coefficients, the residuals, the hat values, $s^2$, the standard errors and the $t$ statistics in this way. The methods of a fitted model give the standardized residuals, Cook's distances, CV, $R^2$ and $\bar R^2$. `CoefInterval` gives the interval for a coefficient, with the $t$ points of `examples/P2/dist`, and `Predict` gives the two standard errors of @sec:ols-inference at a new row. For Anscombe's first set, `Predict` at $x_0 = 10$ returns $\hat y_0 = 8.001$ and the standard errors $0.391$ and $1.297$ of @ex:ols-anscombe-bands. `Ridge` solves the ridge problem as the least squares problem of the stacked matrix $\begin{bmatrix} X \\ \sqrt\lambda I \end{bmatrix}$ with the response $(\mathbf{y}, \mathbf{0})$, again by QR. It penalizes every column, so give it centred and scaled columns without an intercept.

::: pitfall pit:ols-raw-powers (Raw powers make a bad design)
Powers $x, x^2, x^3, \dots$ of a variable far from 0 are nearly parallel, as @ex:ols-ill-conditioned shows. Centre and scale the variable first, or use orthogonal polynomials. The model and the fitted values do not change, but the condition number can drop by many orders of magnitude.
:::

::: check chk:ols-computing
1. A design has $\kappa(X) = 10^6$. About how many digits can the normal equations lose? And QR?
2. Why is $\kappa(X^{\mathsf T}X) = \kappa(X)^2$? Use the SVD.
3. For $X = Q_1R$, show that $\sum_i h_{ii} = p$ from $Q_1^{\mathsf T}Q_1 = I$.
:::
