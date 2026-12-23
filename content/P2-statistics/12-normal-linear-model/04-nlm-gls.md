---
title: Generalized least squares
---

The Gauss-Markov theorem needs errors with equal variances and no correlation. Many data sets break this. Measurements of a large quantity often have a larger spread than those of a small one. Readings taken one after another in time are often correlated. Averages of groups of different sizes have different variances. This section treats errors with any known pattern of variances and correlations.

## The model and the estimator

Let $V$ be a known $n \times n$ [[positive-definite|positive definite]] matrix, and assume
$$ \mathbf{Y} = X\boldsymbol{\beta} + \boldsymbol{\varepsilon} , \qquad E\boldsymbol{\varepsilon} = \mathbf{0} , \qquad \operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 V , $$
with $\operatorname{rank} X = p$. The scale $\sigma^2$ is unknown, and $V$ fixes the shape of the covariance. The ordinary least squares estimator is still unbiased, since $E\hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}X\boldsymbol{\beta} = \boldsymbol{\beta}$. But its covariance is now
$$ \operatorname{Cov}\hat{\boldsymbol{\beta}} = \sigma^2 (X^{\mathsf T}X)^{-1}X^{\mathsf T}VX(X^{\mathsf T}X)^{-1} , $$ {#eq:nlm-ols-wrong-cov}
not $\sigma^2(X^{\mathsf T}X)^{-1}$, and the standard errors of Chapter 10 are wrong.

::: definition def:nlm-gls (Generalized least squares)
In the model with $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 V$, the **generalized least squares** estimator is the vector $\hat{\boldsymbol{\beta}}_{\mathrm{GLS}}$ that minimizes $(\mathbf{y} - X\mathbf{b})^{\mathsf T}V^{-1}(\mathbf{y} - X\mathbf{b})$, namely
$$ \hat{\boldsymbol{\beta}}_{\mathrm{GLS}} = (X^{\mathsf T}V^{-1}X)^{-1}X^{\mathsf T}V^{-1}\mathbf{Y} . $$ {#eq:nlm-gls}
When $V = \operatorname{diag}(v_1, \dots, v_n)$, it minimizes $\sum_i w_i(y_i - \mathbf{x}_i^{\mathsf T}\mathbf{b})^2$ with the weights $w_i = \frac{1}{v_i}$, and it is called **weighted least squares**.
:::

::: lean def:nlm-gls
:::

The weights of weighted least squares are the inverse variances. A reading with twice the variance counts half as much. The formula @eq:nlm-gls follows from the next theorem, which turns the problem into an ordinary one.

## Whitening

The matrix $V$ is positive definite, so it has a positive definite square root $V^{1/2}$, with $V^{1/2}V^{1/2} = V$ (@thm:spec-square-root). The inverse $V^{-1/2} = (V^{1/2})^{-1}$ is symmetric too. Multiply the model on the left by $V^{-1/2}$:
$$ \mathbf{Y}^* = X^*\boldsymbol{\beta} + \boldsymbol{\varepsilon}^* , \qquad \mathbf{Y}^* = V^{-1/2}\mathbf{Y} , \quad X^* = V^{-1/2}X , \quad \boldsymbol{\varepsilon}^* = V^{-1/2}\boldsymbol{\varepsilon} . $$
The new errors have the mean $\mathbf{0}$ and the covariance $\sigma^2 V^{-1/2}VV^{-1/2} = \sigma^2 I_n$. The step is called whitening, because errors with the covariance $\sigma^2 I_n$ are called white noise. The new model satisfies the conditions of Chapter 10.

::: theorem thm:nlm-aitken (Aitken's theorem)
Assume $\mathbf{Y} = X\boldsymbol{\beta} + \boldsymbol{\varepsilon}$ with $\operatorname{rank} X = p$, $E\boldsymbol{\varepsilon} = \mathbf{0}$ and $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 V$, where $V$ is known and positive definite.

1. For every $\mathbf{a} \in \mathbb{R}^p$, $\mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}}_{\mathrm{GLS}}$ is the best linear unbiased estimator of $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$.
2. $\operatorname{Cov}\hat{\boldsymbol{\beta}}_{\mathrm{GLS}} = \sigma^2(X^{\mathsf T}V^{-1}X)^{-1}$.
3. The statistic $s_V^2 = \frac{1}{n - p}(\mathbf{Y} - X\hat{\boldsymbol{\beta}}_{\mathrm{GLS}})^{\mathsf T}V^{-1}(\mathbf{Y} - X\hat{\boldsymbol{\beta}}_{\mathrm{GLS}})$ is unbiased for $\sigma^2$.
4. If the errors are normal, the results of @thm:ols-normal-inference hold with $\hat{\boldsymbol{\beta}}_{\mathrm{GLS}}$, $s_V^2$ and $(X^{\mathsf T}V^{-1}X)^{-1}$ in place of $\hat{\boldsymbol{\beta}}$, $s^2$ and $(X^{\mathsf T}X)^{-1}$.
:::

::: proof
The matrix $X^* = V^{-1/2}X$ has rank $p$, since $V^{-1/2}$ is invertible. Its least squares estimator is
$$ (X^{*\mathsf T}X^*)^{-1}X^{*\mathsf T}\mathbf{Y}^* = (X^{\mathsf T}V^{-1/2}V^{-1/2}X)^{-1}X^{\mathsf T}V^{-1/2}V^{-1/2}\mathbf{Y} = \hat{\boldsymbol{\beta}}_{\mathrm{GLS}} , $$
since $V^{-1/2}V^{-1/2} = V^{-1}$. It minimizes $\lVert \mathbf{y}^* - X^*\mathbf{b} \rVert^2 = (\mathbf{y} - X\mathbf{b})^{\mathsf T}V^{-1}(\mathbf{y} - X\mathbf{b})$, which proves @eq:nlm-gls.

1. A linear estimator $\mathbf{c}^{\mathsf T}\mathbf{Y}$ equals $(V^{1/2}\mathbf{c})^{\mathsf T}\mathbf{Y}^*$, and $\mathbf{c} \mapsto V^{1/2}\mathbf{c}$ is a bijection of $\mathbb{R}^n$. So the linear unbiased estimators of $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ from $\mathbf{Y}$ and from $\mathbf{Y}^*$ are the same random variables. In the whitened model, @thm:nlm-gauss-markov applies.
2. By @thm:ols-moments in the whitened model, the covariance is $\sigma^2(X^{*\mathsf T}X^*)^{-1} = \sigma^2(X^{\mathsf T}V^{-1}X)^{-1}$.
3. The statistic is the residual sum of squares of the whitened model divided by $n - p$, which is unbiased by @prop:ols-rss-expectation.
4. If $\boldsymbol{\varepsilon}$ is normal, so is $\boldsymbol{\varepsilon}^* = V^{-1/2}\boldsymbol{\varepsilon}$ (@thm:sdist-mvn-affine), with the covariance $\sigma^2 I_n$. Apply @thm:ols-normal-inference to the whitened model.
:::

::: lean thm:nlm-aitken
:::

Any invertible $L$ with $LL^{\mathsf T} = V$ whitens as well: $L^{-1}\boldsymbol{\varepsilon}$ has the covariance $\sigma^2 L^{-1}VL^{-\mathsf T} = \sigma^2 I_n$, and the proof goes through. A program uses the [[cholesky-factorization|Cholesky factor]] of @thm:cholesky, which is triangular and cheap, rather than the symmetric square root.

::: example ex:nlm-spring-wls (The spring with a spread that grows with the load)
Suppose that the error of the spring reading at the load $x_i$ has the variance $\sigma^2 x_i$, so $V = \operatorname{diag}(1, 2, 3, 4, 5)$ and the weights are $w_i = \frac{1}{x_i}$. Then
$$ X^{\mathsf T}V^{-1}X = \begin{pmatrix} 2.2833 & 5 \\ 5 & 15 \end{pmatrix} , \qquad X^{\mathsf T}V^{-1}\mathbf{y} = \begin{pmatrix} 7.3667 \\ 20 \end{pmatrix} , $$
and @eq:nlm-gls gives $\hat{\boldsymbol{\beta}}_{\mathrm{GLS}} = (1.135, 0.955)$. Its covariance is $\sigma^2\begin{pmatrix} 1.622 & -0.541 \\ -0.541 & 0.247 \end{pmatrix}$. Under the same $V$, @eq:nlm-ols-wrong-cov gives the covariance $\sigma^2\begin{pmatrix} 2.1 & -0.7 \\ -0.7 & 0.3 \end{pmatrix}$ for ordinary least squares, and the difference is positive semidefinite, as the theorem says. From the data, $s_V^2 = 0.191$, and the standard errors are $0.556$ for the intercept and $0.217$ for the slope.
:::

@fig:nlm-gls shows what the weights do. The points on the right are noisy, and ordinary least squares lets them move the line. Weighted least squares listens mostly to the quiet points on the left. Both estimators are unbiased, but the weighted slope has the smaller spread, as @thm:nlm-aitken predicts.

::: figure fig:nlm-gls {fig=p2-nlm-gls width=1}
Forty simulated points with $Y_i = 2 + 0.5x_i + \varepsilon_i$ and $\operatorname{sd}\varepsilon_i = 0.25x_i$, so the spread grows with $x$ (seed 7). Panel (a) shows the data, the true line, the ordinary least squares line and the weighted least squares line with the weights $x_i^{-2}$. Panel (b) shows the sampling laws of the two slope estimators over 2000 simulated data sets: both are centered at $0.5$, and the weighted one is narrower.
:::

## Computing

::: algorithm alg:nlm-gls (Generalized least squares by whitening)
Input: an $n \times p$ matrix $X$ of rank $p$, $\mathbf{y} \in \mathbb{R}^n$, and a positive definite $V$. Output: $\hat{\boldsymbol{\beta}}_{\mathrm{GLS}}$ and its standard errors.

1. Compute the Cholesky factor $L$ of $V$, lower triangular with $LL^{\mathsf T} = V$. If a pivot is not positive, stop: $V$ is not positive definite.
2. Solve $L X^* = X$ column by column, and $L\mathbf{y}^* = \mathbf{y}$, by forward substitution.
3. Fit $\mathbf{y}^*$ on $X^*$ by ordinary least squares with @alg:ols-qr.
4. Report the coefficients, $s_V^2$ and the standard errors of the whitened fit.
:::

Step 2 never forms $V^{-1}$. Here it is in `GLS` of the package `linmodel`, which then calls `regress.Fit` of Chapter 10:

```go file=examples/P2/linmodel/linmodel.go region=whiten
    p := len(X[0])
    Xw := make([][]float64, n)
    for i := range Xw {
        Xw[i] = make([]float64, p)
    }
    col := make([]float64, n)
    for j := 0; j < p; j++ { // solve L x* = x for each column x of X
        for i := range col {
            col[i] = X[i][j]
        }
        for i, v := range forward(L, col) {
            Xw[i][j] = v
        }
    }
    yw := forward(L, y) // Cov(L^{-1} Y) = sigma^2 L^{-1} V L^{-T} = sigma^2 I
```

For weighted least squares, $L = \operatorname{diag}(\sqrt{v_i})$, and step 2 multiplies row $i$ of $X$ and $y_i$ by $\sqrt{w_i}$. The function `WLS` does this without the general solver. A test checks that `GLS` with $V = I$ gives the ordinary fit, and that `GLS` with a diagonal $V$ gives the same fit as `WLS`.

::: pitfall pit:nlm-estimated-v (An estimated V is not a known V)
In practice $V$ is rarely known. A common recipe fits ordinary least squares, models the variances from the residuals, and then refits with the estimated weights. The result is useful, but @thm:nlm-aitken does not apply to it: the weights depend on the data, the estimator is no longer linear, and its standard errors ignore the error in the weights. If the variance model is wrong, they can be much too small. The sandwich standard errors of @sec:nlm-robustness do not need a model for the variances.
:::

Alexander Aitken gave the estimator @eq:nlm-gls, and the proof that it is best, in a paper of 1936 [@aitken1936].

::: check chk:nlm-gls
1. Three readings have the variances $\sigma^2$, $4\sigma^2$ and $4\sigma^2$, and the same mean $\mu$. Find the weights of the best linear unbiased estimator of $\mu$.
2. Why is $\operatorname{Cov}\boldsymbol{\varepsilon}^* = \sigma^2 I_n$ in the whitened model?
3. In @ex:nlm-spring-wls, which slope estimator has the smaller variance, and by what factor?
:::
