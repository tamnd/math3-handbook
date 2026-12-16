---
title: Solutions
---

## Check yourself

::: answer chk:ols-line
1. $\bar x = 1$, $\bar y = 2$, $S_{xx} = 2$ and $S_{xy} = 1$, so the slope is $0.5$, the intercept is $2 - 0.5 = 1.5$, and the line is $y = 1.5 + 0.5x$.
2. The son is predicted $0.5 \cdot 14 = 7$ cm above the mean of the sons.
3. The intercept is $\bar y - \hat\beta_1\bar x$, so the line takes the value $\bar y$ at $\bar x$.
:::

::: answer chk:ols-model
1. The rows are $(1, -1, 1)$, $(1, 0, 0)$, $(1, 1, 1)$ and $(1, 2, 4)$. The rank is 3, since three distinct $x$ values fix a quadratic.
2. The fitted values are the group means: 5, 5, 5, 8, 8, 8.
3. The first is not, since it is not linear in $\beta_1$. The second is, with the regressor $e^{x_i}$.
:::

::: answer chk:ols-estimator
1. $X^{\mathsf T}X = \begin{bmatrix} 5 & 15 \\ 15 & 55 \end{bmatrix}$ and $X^{\mathsf T}\mathbf{y} = (20, 69)$. The inverse is $\frac{1}{50}\begin{bmatrix} 55 & -15 \\ -15 & 5 \end{bmatrix}$, and $\hat{\boldsymbol{\beta}} = \frac{1}{50}(1100 - 1035, -300 + 345) = (1.3, 0.9)$.
2. $(I - H)^2 = I - 2H + H^2 = I - H$, since $H^2 = H$.
3. $\operatorname{tr} H = 4$, so the mean hat value is $\frac{4}{20} = 0.2$.
:::

::: answer chk:ols-moments
1. $\hat\beta_0 = \bar Y$, with the variance $\frac{\sigma^2}{n}$, and $s^2$ is the sample variance.
2. Five loads at 0 kg and five at 10 kg. This makes $S_{xx} = 250$ as large as possible, and $\operatorname{Var}\hat\beta_1 = \frac{\sigma^2}{S_{xx}}$. It gives no check that the response is linear in between.
3. The fitted value at $x$ has the variance $\sigma^2\big(\frac1n + \frac{(x - \bar x)^2}{S_{xx}}\big)$, smallest at $\bar x = 5.5$.
:::

::: answer chk:ols-inference
1. $t_2 = \frac{1.8}{0.6} = 3$, with $25 - 3 = 22$ degrees of freedom.
2. Its variance $\sigma^2(1 + q_0)$ adds the variance of the new error to the variance $\sigma^2q_0$ of the fitted value.
3. Parts 2 and 4 use $s^2 = \frac{\operatorname{RSS}}{n - p}$. When $p = n$, the fit passes through every point, $\operatorname{RSS} = 0$, and nothing is left to estimate $\sigma^2$.
:::

::: answer chk:ols-diagnostics
1. $\frac{2p}{n} = 0.2$, and $0.45 > 0.2$, so yes.
2. $D_i = \frac{4}{2} \cdot \frac{0.5}{0.5} = 2$.
3. For a line, $R^2 = r^2$, and the correlation is symmetric in $x$ and $y$.
:::

::: answer chk:ols-ridge
1. $\frac{1}{1 - 0.9} = 10$.
2. It tends to $\mathbf{0}$ as $\lambda \to \infty$, and to $\hat{\boldsymbol{\beta}}$ as $\lambda \to 0$.
3. By $\frac{d_j^2}{d_j^2 + \lambda} = \frac{0.01}{1.01} \approx 0.0099$: that component almost vanishes.
:::

::: answer chk:ols-model-choice
1. $\bar R^2 = 1 - 0.40 \cdot \frac{39}{35} = 0.554$.
2. $\frac{0.3}{1 - 0.9} = 3$.
3. Each term $\frac{e_i^2}{(1 - h_{ii})^2}$ is at least $e_i^2$, since $0 \le h_{ii} < 1$.
:::

::: answer chk:ols-computing
1. About 12 of the 16 digits with the normal equations, since $\kappa(X^{\mathsf T}X) = 10^{12}$, and about 6 with QR.
2. $X^{\mathsf T}X = VD^2V^{\mathsf T}$, so its singular values are the $d_j^2$, and the ratio of the largest to the smallest is squared.
3. $\sum_i h_{ii}$ is the sum of the squared entries of $Q_1$, which is $\operatorname{tr}(Q_1^{\mathsf T}Q_1) = \operatorname{tr} I_p = p$.
:::

## Exercises

::: solution exr:ols-five-points
1. $\bar x = 2$, $\bar y = 5$, $S_{xx} = 10$ and $S_{xy} = 17$, so $\hat\beta_1 = 1.7$, $\hat\beta_0 = 5 - 3.4 = 1.6$, and the line is $y = 1.6 + 1.7x$.
2. The fitted values are $1.6, 3.3, 5.0, 6.7, 8.4$, and the residuals are $0.4, -0.3, 0, -0.7, 0.6$. They add up to 0, and $\sum_i x_ie_i = 0 - 0.3 + 0 - 2.1 + 2.4 = 0$.
3. $\operatorname{RSS} = 0.16 + 0.09 + 0 + 0.49 + 0.36 = 1.10$ and $s^2 = \frac{1.10}{3} = 0.367$.
:::

::: solution exr:ols-design
1. The rows are $(1, 0, 0)$ twice, $(1, 1, 0)$ twice and $(1, 0, 1)$ twice. The rank is 3.
2. The rows are $(1, 1, 0, 0)$, $(1, 0, 1, 0)$ and $(1, 0, 0, 1)$, each twice. The three indicators add up to the first column, so the rank is 3, not 4.
3. One column $(1, 2, 3, 4, 5, 6)$, of rank 1.

Model 2 has the dummy trap of @pit:ols-dummy-trap, and no unique estimate.
:::

::: solution exr:ols-r-squared
1. $\operatorname{TSS} = 9 + 4 + 0 + 1 + 16 = 30$ and $R^2 = 1 - \frac{1.1}{30} = 0.963$. Also $r = \frac{17}{\sqrt{10 \cdot 30}} = 0.981$ and $r^2 = 0.963$.
2. $\bar R^2 = 1 - \frac{1.1/3}{30/4} = 0.951$.
3. $R^2 = 1 - \frac{0.457}{30} = 0.985$ and $\bar R^2 = 1 - \frac{0.457/2}{30/4} = 0.970$. The second measure rises too, so it prefers the curve. With five points, this is weak evidence.
:::

::: solution exr:ols-hat-projection
1. $(X^{\mathsf T}X)^{-1}$ is symmetric, so $H^{\mathsf T} = H$. $H^2 = X(X^{\mathsf T}X)^{-1}X^{\mathsf T}X(X^{\mathsf T}X)^{-1}X^{\mathsf T} = H$, and $HX = X$ in the same way. $\operatorname{tr} H = \operatorname{tr}\big((X^{\mathsf T}X)^{-1}X^{\mathsf T}X\big) = \operatorname{tr} I_p = p$.
2. $(I - H)^{\mathsf T} = I - H$, $(I - H)^2 = I - 2H + H^2 = I - H$, and $\operatorname{tr}(I - H) = n - p$.
3. $X^{\mathsf T}\mathbf{e} = X^{\mathsf T}(I - H)\mathbf{Y} = (X - HX)^{\mathsf T}\mathbf{Y} = \mathbf{0}$. With an intercept column, the residuals add up to 0.
:::

::: solution exr:ols-covariance
1. $\operatorname{Cov}(\hat{\boldsymbol{\beta}}, \mathbf{e}) = (X^{\mathsf T}X)^{-1}X^{\mathsf T}(\sigma^2I)(I - H) = \sigma^2(X^{\mathsf T}X)^{-1}(X - HX)^{\mathsf T} = 0$.
2. For a line, $(X^{\mathsf T}X)^{-1} = \frac{1}{nS_{xx}}\begin{bmatrix} \sum x_i^2 & -\sum x_i \\ -\sum x_i & n \end{bmatrix}$, and the entry $(1, 2)$ times $\sigma^2$ is $-\frac{\bar x\sigma^2}{S_{xx}}$.
3. Exactly when $\bar x = 0$. In @fig:ols-sampling, $\bar x = 5.5 > 0$: the lines turn about a point near $x = 5.5$, so a steeper line meets the axis $x = 0$ lower.
:::

::: solution exr:ols-rss-mean
1. $\mathbf{Y}^{\mathsf T}A\mathbf{Y} = \operatorname{tr}(A\mathbf{Y}\mathbf{Y}^{\mathsf T})$ and $E\,\mathbf{Y}\mathbf{Y}^{\mathsf T} = \Sigma + \boldsymbol{\mu}\boldsymbol{\mu}^{\mathsf T}$.
2. Take $A = I - H$, $\Sigma = \sigma^2I$ and $\boldsymbol{\mu} = X\boldsymbol{\beta}$. Then $\operatorname{tr}(A\Sigma) = (n - p)\sigma^2$ and $(I - H)X\boldsymbol{\beta} = \mathbf{0}$.
3. No. The square root is strictly concave, so $E s < \sqrt{E s^2} = \sigma$ unless $s$ is constant.
:::

::: solution exr:ols-slope-interval
1. $s = \sqrt{0.367} = 0.606$ and $\operatorname{se}_1 = \frac{s}{\sqrt{S_{xx}}} = \frac{0.606}{\sqrt{10}} = 0.192$.
2. $1.7 \pm 3.182 \cdot 0.192 = 1.7 \pm 0.61$, or $[1.09, 2.31]$.
3. $t = \frac{1.7 - 2}{0.192} = -1.57$, and $|t| < 3.182$. The value 2 lies in the interval, so it is consistent with the data.
:::

::: solution exr:ols-line-hat-values
1. With the inverse of @exr:ols-covariance, $h_{ii} = \frac{\sum_j x_j^2 - 2x_i\sum_j x_j + nx_i^2}{nS_{xx}}$. Put $\sum_j x_j^2 = S_{xx} + n\bar x^2$ to get the formula.
2. $h_{ii} = 0.2 + \frac{(x_i - 2)^2}{10}$ gives $0.6, 0.3, 0.2, 0.3, 0.6$, with the sum 2.
3. $C(X)$ contains $\mathbf{1}$, so $H - \frac1n\mathbf{1}\mathbf{1}^{\mathsf T}$ is the orthogonal projection onto the part of $C(X)$ orthogonal to $\mathbf{1}$. Its diagonal entries $h_{ii} - \frac1n$ are squared lengths, so they are at least 0.
:::

::: hint exr:ols-compute
1. Expect a relative error near $10^{-6}$ from `Fit` and above 1 from `NormalEquations`, as in @ex:ols-ill-conditioned.
2. Both methods give about 14 correct digits, since $\kappa = 14.7$.
3. The two CV columns agree to rounding. In our runs, degree 3 usually has the smallest CV, not the true degree 4: on $[10, 11]$, a cubic matches $x^4$ within $0.008$, far below the noise.
:::

::: solution exr:ols-delete-one-sm
1. Multiply $A - \mathbf{x}\mathbf{x}^{\mathsf T}$ by the right side, and use that $\mathbf{x}^{\mathsf T}A^{-1}\mathbf{x}$ is a number.
2. Let $h = \mathbf{x}_i^{\mathsf T}A^{-1}\mathbf{x}_i$, and use $X^{\mathsf T}\mathbf{Y} = A\hat{\boldsymbol{\beta}}$. The product is $\hat{\boldsymbol{\beta}} - A^{-1}\mathbf{x}_iY_i + \frac{A^{-1}\mathbf{x}_i(\hat Y_i - hY_i)}{1 - h} = \hat{\boldsymbol{\beta}} - \frac{A^{-1}\mathbf{x}_i(Y_i - \hat Y_i)}{1 - h}$.
3. Multiply by $\mathbf{x}_i^{\mathsf T}$: $Y_i - \hat y_{(i)} = e_i + \frac{h_{ii}e_i}{1 - h_{ii}} = \frac{e_i}{1 - h_{ii}}$. Square, add and divide by $n$.
:::

::: solution exr:ols-inference-rotation
1. $\mathbf{W} \sim \mathcal{N}_n(Q^{\mathsf T}X\boldsymbol{\beta}, \sigma^2Q^{\mathsf T}Q) = \mathcal{N}_n(Q^{\mathsf T}X\boldsymbol{\beta}, \sigma^2I)$ by @thm:sdist-mvn-affine. Since $Q_1^{\mathsf T}X = R$ and $Q_2^{\mathsf T}X = 0$, the means are $R\boldsymbol{\beta}$ and then $n - p$ zeros.
2. $X^{\mathsf T}X = R^{\mathsf T}R$ and $X^{\mathsf T}\mathbf{Y} = R^{\mathsf T}Q_1^{\mathsf T}\mathbf{Y}$. Also $H = Q_1Q_1^{\mathsf T}$, so $I - H = Q_2Q_2^{\mathsf T}$, and $\lVert(I - H)\mathbf{Y}\rVert = \lVert Q_2^{\mathsf T}\mathbf{Y}\rVert$.
3. $\hat{\boldsymbol{\beta}}$ is a function of the first $p$ entries of $\mathbf{W}$, and $\operatorname{RSS}$ of the last $n - p$. These are independent, $\hat{\boldsymbol{\beta}}$ is normal with the covariance $\sigma^2R^{-1}R^{-\mathsf T} = \sigma^2(X^{\mathsf T}X)^{-1}$, and $\frac{\operatorname{RSS}}{\sigma^2}$ is a sum of $n - p$ squares of independent standard normal variables.
:::

::: solution exr:ols-indicator-t
1. Let $n = n_1 + n_2$. $X^{\mathsf T}X = \begin{bmatrix} n & n_2 \\ n_2 & n_2 \end{bmatrix}$ and $X^{\mathsf T}\mathbf{y} = (\sum_i y_i, \sum_{\text{group 2}} y_i)$. Solving gives the result.
2. The fitted values are the group means, so $\operatorname{RSS} = (n_1 - 1)s_1^2 + (n_2 - 1)s_2^2$, with $n - 2$ degrees of freedom.
3. The entry $(2, 2)$ of $(X^{\mathsf T}X)^{-1}$ is $\frac{n}{n_1n_2} = \frac{1}{n_1} + \frac{1}{n_2}$. In @ex:ols-indicator, $s = 1$ and $t_1 = \frac{3}{\sqrt{2/3}} = 3.67$.
:::

::: solution exr:ols-ridge-svd
1. $X^{\mathsf T}X + \lambda I = V(D^2 + \lambda I)V^{\mathsf T}$, so $\hat{\boldsymbol{\beta}}_\lambda = V(D^2 + \lambda I)^{-1}DU^{\mathsf T}\mathbf{Y}$. Also $\hat{\boldsymbol{\theta}} = D^{-1}U^{\mathsf T}\mathbf{Y}$.
2. The $\hat\theta_j$ are uncorrelated with the variances $\frac{\sigma^2}{d_j^2}$. Multiply by $\big(\frac{d_j^2}{d_j^2 + \lambda}\big)^2$ and add; $V$ keeps the total variance.
3. The mean of component $j$ is $\frac{d_j^2\theta_j}{d_j^2 + \lambda}$, so the bias is $-\frac{\lambda\theta_j}{d_j^2 + \lambda}$. At $\lambda = 0$ the variance has the derivative $-2\sigma^2\sum_j d_j^{-4} < 0$, and the squared bias has the derivative 0.
:::

::: solution exr:ols-add-column
1. Every $X_1\mathbf{b}$ equals $X_2(\mathbf{b}, 0)$, so the minimum over the larger set is not larger.
2. Let $\tilde{\mathbf{z}} = (I - H_1)\mathbf{z} \ne \mathbf{0}$. Then $C(X_2)$ is $C(X_1)$ plus the line of $\tilde{\mathbf{z}}$, orthogonal to it, and $\operatorname{RSS}_2 = \operatorname{RSS}_1 - \frac{(\mathbf{e}_1^{\mathsf T}\tilde{\mathbf{z}})^2}{\lVert\tilde{\mathbf{z}}\rVert^2}$.
3. $R^2 = 1 - \frac{\operatorname{RSS}}{\operatorname{TSS}}$ does not fall. $\bar R^2$ can fall, since the factor $\frac{n - 1}{n - p}$ grows with $p$.
:::

::: solution exr:ols-legendre
1. $\sum_i(y_i - \mu)^2$ has the derivative $-2\sum_i(y_i - \mu)$, which is 0 at $\bar y$.
2. The gradient in $\mathbf{c}$ is $-2\sum_i(\mathbf{p}_i - \mathbf{c})$, which is $\mathbf{0}$ at the mean of the points.
3. $\ell(\boldsymbol{\beta}, \sigma^2) = -\frac n2\log(2\pi\sigma^2) - \frac{\lVert\mathbf{y} - X\boldsymbol{\beta}\rVert^2}{2\sigma^2}$. For each $\sigma^2$, it is largest at $\hat{\boldsymbol{\beta}}$. Then $\hat\sigma^2 = \frac{\operatorname{RSS}}{n} = \frac{n - p}{n}s^2$, which is biased low.
:::

::: solution exr:ols-galton
1. Let $P$ be the mid-parent and $C$ the child. $\operatorname{Var} P = \frac{\sigma^2}{2}$ and $\operatorname{Cov}(C, P) = \rho\sigma^2$, so the slope is $2\rho$, and $\rho = \frac13$ gives $\frac23$.
2. $\frac{\operatorname{Cov}(C, P)}{\operatorname{Var} C} = \rho = \frac13$.
3. $\frac{\rho\sigma^2}{\sigma \cdot \sigma/\sqrt2} = \sqrt2\rho \approx 0.47$, larger than $\rho$: the mean of two parents predicts better than one.
:::

::: solution exr:ols-cook
1. By part 1 of @thm:ols-normal-inference and @thm:sdist-projection-chi-squared, $\frac{1}{\sigma^2}(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta}) \sim \chi^2(p)$. By parts 2 and 3, it is independent of $\frac{(n - p)s^2}{\sigma^2} \sim \chi^2(n - p)$. Their ratio, scaled by $\frac{n - p}{p}$, has the law $F(p, n - p)$.
2. $D_i$ is the left side of the inequality at $\mathbf{b} = \hat{\boldsymbol{\beta}}_{(i)}$, divided by $ps^2$.
3. None: the largest $D_i$ is $0.39 < 0.881$.
:::
