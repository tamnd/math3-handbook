---
title: Collinearity and ridge regression
---

When two regressors move together, the data cannot separate their effects. The fit is still good, but the coefficients become unstable: a small change in the data sends one up and the other down. This section measures the problem and gives one remedy, a biased estimator with a smaller error.

## Collinear columns

The design matrix has **multicollinearity** when its columns are close to linearly dependent. The rank condition of @def:ols-linear-model still holds, but $X^{\mathsf T}X$ is close to singular, and its inverse, which is the covariance matrix of $\hat{\boldsymbol{\beta}}$ up to $\sigma^2$, has large entries. In the language of A1, the smallest singular value of $X$ is small, and the ratio of the largest singular value to the smallest, the condition number of @def:condition-number, is large.

@fig:ols-collinear shows the effect. In both panels, the model is $Y = 1 + x_1 + x_2 + \varepsilon$ with $n = 20$ and $\sigma = 1$, and each point is the pair $(\hat\beta_1, \hat\beta_2)$ of one simulated data set. When the two columns have the correlation $0.97$, the cloud is a long thin ellipse along the line $\hat\beta_1 + \hat\beta_2 = 2$. The sum of the two coefficients is well determined, but each one on its own is not. The variance of $\hat\beta_1$ is about eleven times larger than for the columns with the correlation $0.32$.

::: figure fig:ols-collinear {fig=p2-ols-collinear width=1}
The estimates $(\hat\beta_1, \hat\beta_2)$ from 200 simulated data sets, with the 95% ellipse of their normal law, for two designs. (a) The columns have the correlation $0.32$. (b) The columns have the correlation $0.97$, and the ellipse stretches along the line $\hat\beta_1 + \hat\beta_2 = 2$.
:::

## Variance inflation

How much does collinearity cost one coefficient? Regress the column $j$ of $X$ on the other columns, which include the intercept, and let $R_j^2$ be the $R^2$ of that fit. Let $S_{jj} = \sum_i (x_{ij} - \bar x_j)^2$.

::: proposition prop:ols-vif (Variance inflation)
In the model of @def:ols-linear-model with an intercept column, for each regressor $j$ other than the intercept,
$$ \operatorname{Var}\hat\beta_j = \frac{\sigma^2}{S_{jj}(1 - R_j^2)} . $$
:::

::: proof
Let $X_{-j}$ be $X$ without the column $\mathbf{x}_j$, let $H_{-j}$ be its hat matrix, and let $\mathbf{u} = (I - H_{-j})\mathbf{x}_j$, the residual of the regression of $\mathbf{x}_j$ on the other columns. Then $\mathbf{u} \ne \mathbf{0}$, because $X$ has rank $p$, and $\mathbf{u}$ lies in $C(X)$ and is orthogonal to $C(X_{-j})$. Write $X\hat{\boldsymbol{\beta}} = X_{-j}\boldsymbol{\gamma} + \hat\beta_j\mathbf{x}_j$. Since $\mathbf{e}$ is orthogonal to $C(X)$, we have $\mathbf{u}^{\mathsf T}\mathbf{Y} = \mathbf{u}^{\mathsf T}X\hat{\boldsymbol{\beta}} = \hat\beta_j\mathbf{u}^{\mathsf T}\mathbf{x}_j = \hat\beta_j\lVert\mathbf{u}\rVert^2$. So $\hat\beta_j = \frac{\mathbf{u}^{\mathsf T}\mathbf{Y}}{\lVert\mathbf{u}\rVert^2}$, and $\operatorname{Var}\hat\beta_j = \frac{\sigma^2}{\lVert\mathbf{u}\rVert^2}$. Finally $\lVert\mathbf{u}\rVert^2$ is the residual sum of squares of the regression of $\mathbf{x}_j$ on $X_{-j}$, which is $S_{jj}(1 - R_j^2)$ by @prop:ols-r2-decomposition.
:::

If the column $j$ were orthogonal to the others after centring, $R_j^2$ would be 0 and the variance would be $\frac{\sigma^2}{S_{jj}}$, as for a line. The factor
$$ \operatorname{VIF}_j = \frac{1}{1 - R_j^2} $$
is the **variance inflation factor** of the regressor $j$. A value of 10 means that collinearity multiplies the variance by 10, and the standard error by about $3.2$. In @fig:ols-collinear, $R_1^2 = 0.97^2$ in panel (b), so the factor is about 20.

What can we do? If the goal is prediction inside the range of the data, nothing: the fitted values and their intervals are fine. If we need the separate coefficients, more data of a different kind help, for example rows in which $x_1$ and $x_2$ do not move together. A third option is to accept a small bias.

## Ridge regression

::: definition def:ols-ridge (Ridge estimator)
Let $\lambda > 0$. The **ridge regression** estimator is
$$ \hat{\boldsymbol{\beta}}_\lambda = (X^{\mathsf T}X + \lambda I_p)^{-1}X^{\mathsf T}\mathbf{Y} . $$
It is the unique minimum of $\lVert\mathbf{Y} - X\mathbf{b}\rVert^2 + \lambda\lVert\mathbf{b}\rVert^2$.
:::

The matrix $X^{\mathsf T}X + \lambda I$ is positive definite, so it is invertible even when $X$ has a smaller rank. The penalty $\lambda\lVert\mathbf{b}\rVert^2$ pulls the coefficients towards 0. The penalty depends on the units of the columns, so in practice we centre $\mathbf{Y}$ and the columns, scale each column to the same length, and leave the intercept out of the penalty. Arthur Hoerl and Robert Kennard proposed the estimator in 1970, as the result of adding small positive numbers to the diagonal of $X^{\mathsf T}X$ [@hoerl1970].

The singular value decomposition shows what the penalty does. Let $X = UDV^{\mathsf T}$ with $U$ of size $n \times p$ with orthonormal columns $\mathbf{u}_j$, $V$ orthogonal with the columns $\mathbf{v}_j$, and $D = \operatorname{diag}(d_1, \dots, d_p)$ with $d_1 \ge \dots \ge d_p > 0$ (@thm:svd).

::: proposition prop:ols-ridge-svd (Ridge regression in singular coordinates)
With this decomposition,
$$ \hat{\boldsymbol{\beta}} = \sum_{j=1}^p \frac{\mathbf{u}_j^{\mathsf T}\mathbf{Y}}{d_j}\,\mathbf{v}_j , \qquad \hat{\boldsymbol{\beta}}_\lambda = \sum_{j=1}^p \frac{d_j^2}{d_j^2 + \lambda} \cdot \frac{\mathbf{u}_j^{\mathsf T}\mathbf{Y}}{d_j}\,\mathbf{v}_j . $$
:::

::: proof
Here $X^{\mathsf T}X = VD^2V^{\mathsf T}$ and $X^{\mathsf T}X + \lambda I = V(D^2 + \lambda I)V^{\mathsf T}$, so $(X^{\mathsf T}X + \lambda I)^{-1}X^{\mathsf T}\mathbf{Y} = V(D^2 + \lambda I)^{-1}DU^{\mathsf T}\mathbf{Y}$. Read this column by column. Put $\lambda = 0$ for $\hat{\boldsymbol{\beta}}$.
:::

So ridge regression multiplies the component of $\hat{\boldsymbol{\beta}}$ along $\mathbf{v}_j$ by the factor $\frac{d_j^2}{d_j^2 + \lambda}$. The factor is near 1 for a large $d_j$ and near 0 for a small one. The small singular values are the directions where the data say little and where $\hat{\boldsymbol{\beta}}$ has its large variance, so ridge regression shrinks the noisy directions most.

## Bias against variance

Is the shrinking worth its bias? Measure an estimator $\mathbf{T}$ of $\boldsymbol{\beta}$ by the total mean squared error $E\lVert\mathbf{T} - \boldsymbol{\beta}\rVert^2$, the sum of the mean squared errors of its entries (@def:pest-mse). For $\hat{\boldsymbol{\beta}}$ it is $\sigma^2\operatorname{tr}(X^{\mathsf T}X)^{-1} = \sigma^2\sum_j d_j^{-2}$, which is large when one $d_j$ is small.

::: theorem thm:ols-ridge-mse (Ridge regression can beat least squares)
In the model of @def:ols-linear-model, let $\boldsymbol{\theta} = V^{\mathsf T}\boldsymbol{\beta}$. The total mean squared error of the ridge estimator is
$$ M(\lambda) = E\lVert\hat{\boldsymbol{\beta}}_\lambda - \boldsymbol{\beta}\rVert^2 = \sum_{j=1}^p \frac{\sigma^2 d_j^2 + \lambda^2\theta_j^2}{(d_j^2 + \lambda)^2} , \qquad \lambda \ge 0 . $$
There is a $\lambda_0 > 0$ with $M(\lambda) < M(0) = E\lVert\hat{\boldsymbol{\beta}} - \boldsymbol{\beta}\rVert^2$ for all $0 < \lambda < \lambda_0$.
:::

::: proof
The matrix $V$ is orthogonal, so $\lVert\hat{\boldsymbol{\beta}}_\lambda - \boldsymbol{\beta}\rVert^2 = \sum_j (\mathbf{v}_j^{\mathsf T}\hat{\boldsymbol{\beta}}_\lambda - \theta_j)^2$. By @prop:ols-ridge-svd, $\mathbf{v}_j^{\mathsf T}\hat{\boldsymbol{\beta}}_\lambda = \frac{d_j}{d_j^2 + \lambda}\mathbf{u}_j^{\mathsf T}\mathbf{Y}$. Since $\mathbf{u}_j^{\mathsf T}X\boldsymbol{\beta} = d_j\theta_j$, the number $\mathbf{u}_j^{\mathsf T}\mathbf{Y}$ has the mean $d_j\theta_j$ and the variance $\sigma^2$. So the component $j$ has the variance $\frac{\sigma^2 d_j^2}{(d_j^2 + \lambda)^2}$ and the bias $\frac{d_j^2\theta_j}{d_j^2 + \lambda} - \theta_j = -\frac{\lambda\theta_j}{d_j^2 + \lambda}$. Add the variance and the squared bias (@thm:pest-bias-variance), and sum over $j$. The function $M$ is differentiable on $[0, \infty)$. The derivative of the variance term at $\lambda = 0$ is $-\frac{2\sigma^2}{d_j^4}$, and that of the bias term is 0, because it has the factor $\lambda^2$. So $M'(0) = -2\sigma^2\sum_j d_j^{-4} < 0$, and $M$ is smaller than $M(0)$ on some interval $(0, \lambda_0)$.
:::

The theorem says that some ridge estimator beats least squares for every $\boldsymbol{\beta}$ and $\sigma^2$, but the best $\lambda$ depends on them. @fig:ols-ridge-path shows a case with three regressors, two of them with the correlation $0.97$. Least squares has the total mean squared error $1.11$, and the best ridge estimator, near $\lambda = 5$, has $0.10$. In practice, we choose $\lambda$ from the data, for example by cross-validation (@sec:ols-model-choice). Ridge regression does not contradict the theorem of Gauss and Markov in Chapter 12, which compares only unbiased estimators.

::: figure fig:ols-ridge-path {fig=p2-ols-ridge-path width=1}
Ridge regression for a simulated design with three scaled regressors, two of them strongly correlated, $\boldsymbol{\beta} = (1, 1, 1)$ and $\sigma = 1$. (a) The ridge estimates of one data set against $\log_{10}\lambda$. At the left they are the least squares estimates; as $\lambda$ grows, all three shrink to 0. (b) The exact total mean squared error, with its two parts.
:::

::: pitfall pit:ols-ridge-scale (Ridge regression depends on the units)
Least squares gives the same fitted values in centimetres and in metres. Ridge regression does not: a column measured in metres has a coefficient 100 times larger than in centimetres, and the penalty treats it differently. Centre and scale the columns before the fit, and report the coefficients in the original units afterwards.
:::

::: check chk:ols-ridge
1. A regressor has $R_j^2 = 0.9$. What is its variance inflation factor?
2. What is $\hat{\boldsymbol{\beta}}_\lambda$ when $\lambda \to \infty$? When $\lambda \to 0$?
3. In singular coordinates, a direction has $d_j = 0.1$ and $\lambda = 1$. By which factor does ridge regression multiply that component of $\hat{\boldsymbol{\beta}}$?
:::
