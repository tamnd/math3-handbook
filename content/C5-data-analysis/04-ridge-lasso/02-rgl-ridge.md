---
title: Ridge regression
---

Ridge regression adds a penalty on the squared length of the coefficients. This section recalls it from P2, measures its shrinking along the principal directions, and counts its effective number of parameters.

## The estimator

Let $\lambda > 0$. The ridge estimator of @def:ols-ridge is the unique minimizer of $\lVert y - Xb \rVert^2 + \lambda \lVert b \rVert^2$,
$$ \hat\beta_\lambda = (X^{\mathsf T} X + \lambda I)^{-1} X^{\mathsf T} y . $$ {#eq:rgl-ridge}
The matrix $X^{\mathsf T} X + \lambda I$ is positive definite, so the inverse exists for every $X$. We penalize the standardized coefficients and leave the intercept $\bar y$ out of the penalty, as @pit:ols-ridge-scale advises. In C3 the same problem is [[tikhonov-regularization|Tikhonov regularization]] with the penalty $\lambda^2 \lVert x \rVert^2$, so the weight $\lambda$ of this chapter is the $\lambda^2$ of @thm:svdc-filter.

The fitted values are $X \hat\beta_\lambda = H_\lambda y$ with the ridge hat matrix
$$ H_\lambda = X (X^{\mathsf T} X + \lambda I)^{-1} X^{\mathsf T} . $$ {#eq:rgl-hat}
At $\lambda = 0$ it is the [[hat-matrix|hat matrix]] of least squares, the orthogonal projection onto the column space of $X$.

## Shrinking along the principal directions

Let $X = U D V^{\mathsf T}$ be a thin singular value decomposition, with the singular values $d_1 \ge \dots \ge d_p > 0$, the columns $u_j$ of $U$ and $v_j$ of $V$. The columns of $X$ have the mean 0, so the $v_j$ are the principal directions of the training wines and $X v_j = d_j u_j$ are their principal scores (@def:eym-scores). By @prop:ols-ridge-svd,
$$ X \hat\beta_\lambda = \sum_{j=1}^p \frac{d_j^2}{d_j^2 + \lambda} \, u_j u_j^{\mathsf T} y . $$ {#eq:rgl-ridge-svd}
Least squares keeps the whole component $u_j u_j^{\mathsf T} y$ of $y$ along each principal score. Ridge regression multiplies it by the shrink factor $d_j^2 / (d_j^2 + \lambda)$. The factor is close to 1 where $d_j^2$ is large compared with $\lambda$, and close to 0 where it is small.

On the wines, $d_1^2 = 3707$ and $d_{11}^2 = 71.9$, so the condition number of $X$ is 7.18. @fig:rgl-shrink draws the factors for three weights. At $\lambda = 224$, the weight that @sec:rgl-choose picks, the factor falls from 0.943 for the first direction to 0.243 for the last.

::: figure fig:rgl-shrink {fig=c5-rgl-shrink width=0.8}
The shrink factors $d_j^2/(d_j^2 + \lambda)$ of ridge regression on the training wines, over the principal directions $j = 1, \dots, 11$, for $\lambda = 100$, 224 and 1000.
:::

The variance of the principal score $j$ is $d_j^2/n$, so the last directions are those in which the wines vary least. There the data say least about $y$, and the least squares fit has the most noise. Ridge regression trusts these directions least.

## Effective degrees of freedom

Least squares with $p$ independent columns fits $p$ parameters, and the trace of its hat matrix is $p$. Ridge regression fits the same $p$ coefficients, but the penalty holds them back. The trace counts how many it fits in effect.

::: definition def:rgl-effective-df (Effective degrees of freedom)
The **effective degrees of freedom** of ridge regression with the weight $\lambda \ge 0$ are $\operatorname{df}(\lambda) = \operatorname{tr} H_\lambda$.
:::

::: lean def:rgl-effective-df
:::

::: theorem thm:rgl-effective-df (Degrees of freedom of ridge regression)
Let $X$ have rank $p$. Then
$$ \operatorname{df}(\lambda) = \sum_{j=1}^p \frac{d_j^2}{d_j^2 + \lambda} . $$ {#eq:rgl-df}
So $\operatorname{df}(0) = p$, the function $\operatorname{df}$ is strictly decreasing on $[0, \infty)$, and $\operatorname{df}(\lambda) \to 0$ as $\lambda \to \infty$.
:::

::: proof
From $X = UDV^{\mathsf T}$ and $V^{\mathsf T} V = V V^{\mathsf T} = I$ we get $X^{\mathsf T} X + \lambda I = V (D^2 + \lambda I) V^{\mathsf T}$. Its inverse is $V (D^2 + \lambda I)^{-1} V^{\mathsf T}$, so
$$ H_\lambda = U D V^{\mathsf T} V (D^2 + \lambda I)^{-1} V^{\mathsf T} V D U^{\mathsf T} = U \operatorname{diag}\Big( \frac{d_j^2}{d_j^2 + \lambda} \Big) U^{\mathsf T} . $$
The trace satisfies $\operatorname{tr}(AB) = \operatorname{tr}(BA)$, and $U^{\mathsf T} U = I$. So $\operatorname{tr} H_\lambda$ is the trace of the diagonal matrix, which is @eq:rgl-df. Each term is 1 at $\lambda = 0$ because $d_j > 0$. Each term is strictly decreasing in $\lambda$ and tends to 0, and so does the sum.
:::

::: lean thm:rgl-effective-df
:::

So the weight $\lambda$ moves the model from least squares with $p$ parameters to the constant prediction $\bar y$ with none. @fig:rgl-ridge-path draws the ridge coefficients against $\operatorname{df}(\lambda)$ in place of $\lambda$. This scale does not depend on the units of $\lambda$. On the wines $\operatorname{df}(100) = 9.24$, $\operatorname{df}(224) = 8.07$ and $\operatorname{df}(1000) = 4.99$.

::: figure fig:rgl-ridge-path {fig=c5-rgl-ridge-path width=0.85}
The ridge coefficients of the training wines against the effective degrees of freedom. The right end is least squares, and the left end is $b = 0$. Five measurements have colours: alcohol, volatile acidity, sulphates, density and fixed acidity. The dashed line marks $\lambda = 224$.
:::

Not every coefficient moves towards 0. At $\lambda = 224$ alcohol falls from 0.317 to 0.247, but density moves from $-0.011$ to $-0.058$ and fixed acidity from 0.026 to 0.049. Ridge regression shrinks the fit along the principal directions, and a coefficient is a sum over all of them. Correlated columns tend to get similar coefficients.

## Bias, variance and a prior

The shrinking costs a bias, and it buys a smaller variance. By @thm:ols-ridge-mse some $\lambda > 0$ gives a smaller total mean squared error than least squares, for every true $\beta$. The best weight depends on $\beta$ and $\sigma^2$, which we do not know.

Two other readings of the estimator help. The first replaces the penalty by a ball, and the second by a [[prior-distribution|prior distribution]].

::: proposition prop:rgl-ridge-prior (Two readings of ridge regression) {lean="none: this library has only the reading with a ball, not the one with a normal prior"}
Let $\lambda > 0$.

1. Let $t = \lVert \hat\beta_\lambda \rVert$. Then $\hat\beta_\lambda$ minimizes $\lVert y - Xb \rVert^2$ over the ball $\lVert b \rVert \le t$.
2. Let $y = X\beta + \varepsilon$ with $\varepsilon \sim N(0, \sigma^2 I)$, and give $\beta$ the prior $N(0, \tau^2 I)$. Then the [[posterior-distribution|posterior]] of $\beta$ is normal, and its mean and its mode are $\hat\beta_\lambda$ with $\lambda = \sigma^2 / \tau^2$.
:::

::: proof
1. Let $\lVert b \rVert \le t$ and suppose that $\lVert y - Xb \rVert^2 < \lVert y - X\hat\beta_\lambda \rVert^2$. Then
$$ \lVert y - Xb \rVert^2 + \lambda \lVert b \rVert^2 < \lVert y - X\hat\beta_\lambda \rVert^2 + \lambda t^2 , $$
and the right side is the penalized objective at $\hat\beta_\lambda$. This contradicts the minimality of $\hat\beta_\lambda$.

2. The posterior density is proportional to the likelihood times the prior. Its logarithm is, up to a constant,
$$ -\frac{1}{2\sigma^2} \lVert y - Xb \rVert^2 - \frac{1}{2\tau^2} \lVert b \rVert^2 = -\frac{1}{2\sigma^2} \Big( \lVert y - Xb \rVert^2 + \lambda \lVert b \rVert^2 \Big) . $$
Expand the bracket: it is $b^{\mathsf T} (X^{\mathsf T} X + \lambda I) b - 2 b^{\mathsf T} X^{\mathsf T} y + \lVert y \rVert^2$. Complete the square with $M = X^{\mathsf T} X + \lambda I$. The bracket is $(b - \hat\beta_\lambda)^{\mathsf T} M (b - \hat\beta_\lambda)$ plus a term without $b$. So the posterior is $N(\hat\beta_\lambda, \sigma^2 M^{-1})$. A normal density has its mean at its maximum.
:::

A large prior variance $\tau^2$ means a weak belief that the coefficients are small, and it gives a small $\lambda$. @exr:rgl-prior-lasso finds the prior that gives the lasso.

## Computing the path

One singular value decomposition gives the estimator for all weights at once, by @prop:ols-ridge-svd.

::: algorithm alg:rgl-ridge (Ridge path by the SVD)
Input: the standardized $n \times p$ matrix $X$ of rank $p$, the centred response $y$, and weights $\lambda_1, \dots, \lambda_m \ge 0$.
1. compute the thin SVD $X = U D V^{\mathsf T}$ (@thm:svd)
2. $c \leftarrow U^{\mathsf T} y$
3. for $k = 1, \dots, m$:
4. | $\hat\beta_{\lambda_k} \leftarrow V w$ with $w_j = d_j c_j / (d_j^2 + \lambda_k)$
5. | $\operatorname{df}(\lambda_k) \leftarrow \sum_j d_j^2 / (d_j^2 + \lambda_k)$
6. return the coefficients and the degrees of freedom
:::

The SVD costs $O(np^2)$ operations, and each weight then costs $O(p^2)$. The type `Ridge` of `examples/C5/shrink/ridge.go` stores $D$, $V$ and $c$, and its methods `Coef`, `Shrink` and `DF` return the coefficients, the factors and the degrees of freedom.

::: check chk:rgl-ridge
1. What are $H_\lambda$ and $\operatorname{df}(\lambda)$ when $X^{\mathsf T} X = n I$?
2. On the wines, which principal direction does ridge regression with $\lambda = 224$ shrink the most, and by which factor?
3. In the reading as a posterior, what happens to $\lambda$ when the noise variance $\sigma^2$ doubles?
:::
