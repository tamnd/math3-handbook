---
title: Computing the fit
---

A1 gave two ways to compute $\hat\beta$. The first forms $X^{\mathsf T} X$ and $X^{\mathsf T} y$ and solves the normal equations by Cholesky. The second factors $X = QR$, with $Q \in \mathbb{R}^{n \times p}$ with orthonormal columns and $R$ upper triangular, and solves the triangular system $R \hat\beta = Q^{\mathsf T} y$ (@thm:least-squares-qr). In exact arithmetic the two agree. In floating point they do not, and the [[condition-number|condition number]] $\kappa_2(X) = \sigma_1/\sigma_p$ of the design tells by how much.

## Why QR

The matrix $X^{\mathsf T} X$ has the singular values $\sigma_j^2$, so $\kappa_2(X^{\mathsf T} X) = \kappa_2(X)^2$. To form it in floating point makes an error of relative size near the [[unit-roundoff|unit roundoff]] $u = 2^{-53}$, and in a matrix of condition $\kappa^2$ this error can change the solution by a relative amount near $u \kappa^2$ (@prop:dls-normal-equations-condition). Householder QR does not form $X^{\mathsf T} X$. C3 proved that its solution is the exact least squares solution for data changed by a few units of roundoff (@thm:qrl-ls-backward-stable). With the sensitivity of the problem (@thm:qrl-ls-perturbation), its error is at most a modest multiple of
$$ u \Bigl( \frac{\kappa}{\cos\theta} + \kappa^2 \tan\theta \Bigr) , $$ {#eq:linm-qr-error}
where $\theta$ is the angle between $y$ and the column space of $X$. When the fit is close, $\theta$ is small and QR loses about $\log_{10} \kappa$ digits, half as many as the normal equations.

For the cars with the design $[\mathbf{1} \ \text{weight} \ \text{hp}]$, the weight in pounds, $\kappa_2(X) = 11474$ and $\kappa^2 = 1.32 \cdot 10^{8}$. The fit is not close: $\sin\theta = \lVert r \rVert / \lVert y \rVert = 0.171$. Then $u \kappa / \cos\theta = 1.3 \cdot 10^{-12}$ and $u \kappa^2 \tan\theta = 2.5 \cdot 10^{-9}$, so the second term of @eq:linm-qr-error rules and both methods have the bound near $u\kappa^2$. Both are far below the scatter of the data. The test `TestQRNormalAgree` of the package checks that the two fits agree to a relative $10^{-9}$, and they agree to $6.6 \cdot 10^{-16}$. The bounds are for the worst data, and on real data the methods often do better.

The difference matters when $\kappa$ is large. @sec:linm-basis meets designs with $\kappa > 10^{10}$, where $u \kappa^2 > 1$: the normal equations then give no correct digit, and Cholesky can stop because the computed $X^{\mathsf T} X$ is not positive definite. When the fit is close, QR is not hurt by the square, and so the package fits by QR. Past $\kappa \approx 1/u$ no method that works with the raw columns can be trusted, and the cure is a better basis.

::: algorithm alg:linm-qr-fit (Least squares by Householder QR)
**Input:** $X \in \mathbb{R}^{n \times p}$ of rank $p$, with $n \ge p$, and $y \in \mathbb{R}^n$.

1. Factor $X = QR$ by Householder reflections (@alg:qrl-householder-qr), and keep the reflections.
2. Apply the reflections to $y$ to get $c = Q^{\mathsf T} y$.
3. Solve $R \hat\beta = c$, with the first $p$ rows of $R$ and $c$, by back substitution.
4. Return $\hat\beta$, the residuals $r = y - X\hat\beta$, $\mathrm{RSS} = \lVert r \rVert^2$ and the hat values $h_{ii} = \lVert q_i \rVert^2$, with $q_i^{\mathsf T}$ the row $i$ of the $n \times p$ factor $Q$.

**Output:** the fit. The cost is about $2np^2 - \frac23 p^3$ flops for the factorization and $O(np)$ for the rest.
:::

The hat values come for free, since $H = X (X^{\mathsf T} X)^{-1} X^{\mathsf T} = Q R (R^{\mathsf T} R)^{-1} R^{\mathsf T} Q^{\mathsf T} = Q Q^{\mathsf T}$. The Go function calls the package `examples/C3/qr` for the factorization and then does the back substitution.

```go file=examples/C5/linmodel/linmodel.go region=qr-fit
h := qr.HouseholderQR(X)
c := h.QTVec(y) // Qᵀy; its last n - p entries are the residual in the rotated basis
p := X.Cols
beta := make([]float64, p)
for i := p - 1; i >= 0; i-- { // back substitution with R
    s := c[i]
    for j := i + 1; j < p; j++ {
        s -= h.R.At(i, j) * beta[j]
    }
    beta[i] = s / h.R.At(i, i)
}
```

## Centring

The condition number 11474 is large for a problem with three columns. Its cause is the units and the place of the data, not the cars. The weight lies between 1613 and 5140 pounds, far from 0, so the weight column is nearly a multiple of the column of ones. For one variable the effect has an exact form.

::: theorem thm:linm-centring (Centring and the condition number)
Let $x \in \mathbb{R}^n$ not be constant, with the mean $m = \frac1n \sum_i x_i$ and $v = \frac1n \sum_i (x_i - m)^2$, and let $X = [\mathbf{1} \ x]$. Then
$$ \kappa_2(X) + \frac{1}{\kappa_2(X)} = \frac{1 + v + m^2}{\sqrt{v}} . $$ {#eq:linm-centring}
Among the shifted columns $x - c \mathbf{1}$, the condition number is least for $c = m$, and then $\kappa_2(X) = \max(\sqrt{v}, 1/\sqrt{v})$. If the column is also scaled so that $v = 1$, then $\kappa_2(X) = 1$.
:::

::: proof
The matrix $X^{\mathsf T} X$ has the entries $n$, $\sum_i x_i = nm$ and $\sum_i x_i^2 = n(v + m^2)$, so
$$ X^{\mathsf T} X = n \begin{bmatrix} 1 & m \\ m & v + m^2 \end{bmatrix} . $$
Its trace is $T = n(1 + v + m^2)$ and its determinant is $D = n^2 (v + m^2 - m^2) = n^2 v > 0$. Its eigenvalues $\lambda_1 \ge \lambda_2 > 0$ are $\sigma_1^2$ and $\sigma_2^2$, so $\kappa^2 = \lambda_1/\lambda_2$ with $\kappa = \kappa_2(X)$. Then
$$ \Bigl( \kappa + \frac1\kappa \Bigr)^2 = \frac{\lambda_1}{\lambda_2} + 2 + \frac{\lambda_2}{\lambda_1} = \frac{(\lambda_1 + \lambda_2)^2}{\lambda_1 \lambda_2} = \frac{T^2}{D} = \frac{(1 + v + m^2)^2}{v} . $$
Both sides of @eq:linm-centring are positive, so @eq:linm-centring follows.

A shift $x - c\mathbf{1}$ keeps $v$ and changes $m$ to $m - c$. The right side of @eq:linm-centring is then least for $c = m$. The function $t \mapsto t + 1/t$ increases on $[1, \infty)$, and $\kappa \ge 1$, so $\kappa$ is least where $\kappa + 1/\kappa$ is least. For $m = 0$ the right side is $\sqrt{v} + 1/\sqrt{v}$, whose roots in $t + 1/t = \sqrt{v} + 1/\sqrt{v}$ are $\sqrt{v}$ and $1/\sqrt{v}$. So $\kappa = \max(\sqrt{v}, 1/\sqrt{v})$, which is 1 for $v = 1$.
:::

For the weight in pounds, $m = 2977.6$ and $\sqrt{v} = 848.3$, and @eq:linm-centring gives $\kappa_2([\mathbf{1} \ x]) = 11299.6$. After centring, $\kappa_2 = 848.3$: the units still matter. In units of 1000 pounds, $\kappa_2 = 12.40$, and after centring $\kappa_2 = 1/0.8483 = 1.179$. @exr:linm-centring proves the theorem a second way.

A shift of $x$ changes the column space of $[\mathbf{1} \ x]$ not at all, so the fitted values, the residuals and the slope stay the same. Only the intercept changes, and after centring it is the fitted value at the mean weight. The least squares line passes through $(m, \bar y)$, since the residuals add up to 0, so the centred intercept is the mean fuel economy 23.446.

With more columns there is no formula, but the effect is the same. For $[\mathbf{1} \ \text{weight} \ \text{hp}]$, $\kappa_2$ falls from 11474 to 849.0 when both columns are centred, and to 3.71 when they are also scaled to variance 1. The rest does not go away. For two standardized columns with the correlation $\rho$, the matrix $X^{\mathsf T} X$ is $n$ times the block diagonal matrix with the blocks $1$ and $\begin{bmatrix} 1 & \rho \\ \rho & 1 \end{bmatrix}$. Its eigenvalues are $n$, $n(1 + \rho)$ and $n(1 - \rho)$, so
$$ \kappa_2(X) = \sqrt{\frac{1 + \rho}{1 - \rho}} = \sqrt{\frac{1.8645}{0.1355}} = 3.71 $$
for $\rho = 0.8645$, the correlation of the weight and the horsepower. No change of units or origin removes it, because it is a fact about the cars. Chapter 4 treats designs whose columns are nearly dependent.

::: check chk:linm-computing
1. Why does the matrix $X^{\mathsf T} X$ have condition number $\kappa_2(X)^2$?
2. Use @eq:linm-centring to find $\kappa_2([\mathbf{1} \ x])$ for $x = (0, 2)$.
3. Which of $\hat\beta_0$, $\hat\beta_1$ and the residuals change when we centre the weight?
:::
