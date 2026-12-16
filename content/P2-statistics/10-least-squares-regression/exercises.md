---
title: Exercises
---

::: exercise exr:ols-five-points {level=1}
Sara measures the length $y$ of a plant shoot, in cm, on the days $x = 0, 1, 2, 3, 4$, and gets $y = 2, 3, 5, 6, 9$.

1. Find the least squares line.
2. Find the fitted values and the residuals. Check that the residuals add up to 0 and that $\sum_i x_i e_i = 0$.
3. Find $\operatorname{RSS}$ and $s^2$.
:::

::: exercise exr:ols-design {level=1}
Write the design matrix for each model, with two observations of each kind, and find its rank.

1. Three groups $A$, $B$, $C$, with an intercept and indicators for $B$ and $C$.
2. The same groups, with an intercept and indicators for all three groups.
3. A line through the origin, $Y_i = \beta x_i + \varepsilon_i$, with $x = 1, 2, 3, 4, 5, 6$.

Which model has no unique least squares estimate?
:::

::: exercise exr:ols-r-squared {level=1}
Use the data of @exr:ols-five-points.

1. Find $\operatorname{TSS}$ and $R^2$, and check that $R^2 = r^2$.
2. Find $\bar R^2$.
3. Sara adds the column $x^2$, and $\operatorname{RSS}$ falls to $0.457$. Find the new $R^2$ and $\bar R^2$. Does the new column help by the second measure?
:::

::: exercise exr:ols-hat-projection {level=2}
Let $X$ be $n \times p$ of rank $p$, and $H = X(X^{\mathsf T}X)^{-1}X^{\mathsf T}$.

1. Show that $H^{\mathsf T} = H$, $H^2 = H$, $HX = X$ and $\operatorname{tr} H = p$.
2. Show that $I - H$ has the same first two properties, and $\operatorname{tr}(I - H) = n - p$.
3. Show that $X^{\mathsf T}\mathbf{e} = \mathbf{0}$. What does this say when $X$ has an intercept column?
:::

::: exercise exr:ols-covariance {level=2}
Assume the model of @def:ols-linear-model.

1. Show that $\operatorname{Cov}(\hat{\boldsymbol{\beta}}, \mathbf{e}) = 0$.
2. For a line, show that $\operatorname{Cov}(\hat\beta_0, \hat\beta_1) = -\frac{\bar x \sigma^2}{S_{xx}}$.
3. When are $\hat\beta_0$ and $\hat\beta_1$ uncorrelated? Explain why with @fig:ols-sampling.
:::

::: exercise exr:ols-rss-mean {level=2}
1. Show that $E\big(\mathbf{Y}^{\mathsf T}A\mathbf{Y}\big) = \operatorname{tr}(A\Sigma) + \boldsymbol{\mu}^{\mathsf T}A\boldsymbol{\mu}$ for a fixed matrix $A$, when $\mathbf{Y}$ has the mean $\boldsymbol{\mu}$ and the covariance $\Sigma$.
2. Deduce that $E \operatorname{RSS} = (n - p)\sigma^2$, with no normality assumption.
3. Is $s$ an unbiased estimator of $\sigma$? Use Jensen's inequality.
:::

::: exercise exr:ols-slope-interval {level=2}
Use the data of @exr:ols-five-points with the normal linear model.

1. Find the standard error of $\hat\beta_1$.
2. Find a 95% confidence interval for $\beta_1$, with $t_{3, 0.025} = 3.182$.
3. Is a growth of 2 cm a day consistent with the data? Compute the $t$ statistic for $\beta_1 = 2$.
:::

::: exercise exr:ols-line-hat-values {level=2}
1. For a line with an intercept, show that $h_{ii} = \frac1n + \frac{(x_i - \bar x)^2}{S_{xx}}$.
2. Find the hat values of the design $x = 0, 1, 2, 3, 4$, and check that they add up to 2.
3. Show that $h_{ii} \ge \frac1n$ for every design with an intercept column.
:::

::: exercise exr:ols-compute {level=2 compute=true}
Use the package `examples/P2/regress`.

1. Build the design of @ex:ols-ill-conditioned with `Poly`, set $\mathbf{y} = X\mathbf{1}$, and compare the estimates of `Fit` and `NormalEquations` with the true $\mathbf{1}$.
2. Repeat with the powers of $t = \frac{x - \bar x}{s_x}$ in place of the powers of $x$, and $\mathbf{y} = X_t\mathbf{1}$ for the new design $X_t$.
3. Add normal noise with $\sigma = 0.1$ and a fixed seed, and compare `LOOCV` with `BruteLOOCV` for the degrees 1 to 6. Which degree has the smallest CV?
:::

::: exercise exr:ols-delete-one-sm {level=3}
This exercise proves @lem:ols-delete-one in a second way. Let $A = X^{\mathsf T}X$.

1. Show the Sherman-Morrison formula: if $A$ is invertible and $1 - \mathbf{x}^{\mathsf T}A^{-1}\mathbf{x} \ne 0$, then $(A - \mathbf{x}\mathbf{x}^{\mathsf T})^{-1} = A^{-1} + \frac{A^{-1}\mathbf{x}\mathbf{x}^{\mathsf T}A^{-1}}{1 - \mathbf{x}^{\mathsf T}A^{-1}\mathbf{x}}$.
2. Use $\hat{\boldsymbol{\beta}}_{(i)} = (A - \mathbf{x}_i\mathbf{x}_i^{\mathsf T})^{-1}(X^{\mathsf T}\mathbf{Y} - \mathbf{x}_iY_i)$ to get the first formula of the lemma.
3. Deduce @thm:ols-loocv-shortcut.
:::

::: exercise exr:ols-inference-rotation {level=3}
This exercise proves @thm:ols-normal-inference with a rotation. Let $X = Q_1R$, and complete $Q_1$ to an orthogonal matrix $Q = [Q_1 \ Q_2]$. Assume normal errors, and let $\mathbf{W} = Q^{\mathsf T}\mathbf{Y}$.

1. Show that the entries of $\mathbf{W}$ are independent and normal with the variance $\sigma^2$, and find their means.
2. Show that $\hat{\boldsymbol{\beta}} = R^{-1}Q_1^{\mathsf T}\mathbf{Y}$ and $\operatorname{RSS} = \lVert Q_2^{\mathsf T}\mathbf{Y}\rVert^2$.
3. Deduce parts 1 to 3 of the theorem.
:::

::: exercise exr:ols-indicator-t {level=3}
Take two groups of sizes $n_1$ and $n_2$, the intercept column and the indicator of group 2.

1. Show that $\hat\beta_0 = \bar y_1$ and $\hat\beta_1 = \bar y_2 - \bar y_1$.
2. Show that $s^2$ is the pooled variance $\frac{(n_1 - 1)s_1^2 + (n_2 - 1)s_2^2}{n_1 + n_2 - 2}$.
3. Show that $t_1$ is the two-sample $t$ statistic $\frac{\bar y_2 - \bar y_1}{s\sqrt{1/n_1 + 1/n_2}}$. Check with @ex:ols-indicator.
:::

::: exercise exr:ols-ridge-svd {level=3}
Let $X = UDV^{\mathsf T}$ be a thin SVD, with the singular values $d_1 \ge \dots \ge d_p > 0$, and let $\boldsymbol{\theta} = V^{\mathsf T}\boldsymbol{\beta}$.

1. Show that $V^{\mathsf T}\hat{\boldsymbol{\beta}}_\lambda$ has the entries $\frac{d_j^2}{d_j^2 + \lambda}\hat\theta_j$, where $\hat{\boldsymbol{\theta}} = V^{\mathsf T}\hat{\boldsymbol{\beta}}$.
2. Show that the total variance of $\hat{\boldsymbol{\beta}}_\lambda$ is $\sigma^2\sum_j \frac{d_j^2}{(d_j^2 + \lambda)^2}$, and that it decreases in $\lambda$.
3. Show that the squared bias is $\sum_j \frac{\lambda^2\theta_j^2}{(d_j^2 + \lambda)^2}$, and that the derivative of the mean squared error at $\lambda = 0$ is negative.
:::

::: exercise exr:ols-add-column {level=3}
Let $X_1$ be a design matrix, and $X_2 = [X_1 \ \mathbf{z}]$ a design matrix with one more column.

1. Show that $\operatorname{RSS}_2 \le \operatorname{RSS}_1$, from the definition of least squares.
2. Show that equality holds if and only if the residual vector of $X_1$ is orthogonal to the part of $\mathbf{z}$ that is orthogonal to $C(X_1)$.
3. Deduce that $R^2$ never falls when a column is added. Can $\bar R^2$ fall?
:::

::: exercise exr:ols-legendre {level=4 source=legendre1805}
Adrien-Marie Legendre published the method of least squares in 1805, in an appendix to a book on the orbits of comets [@legendre1805]. He noted that the arithmetic mean and the centre of gravity are special cases. In 1809 Carl Friedrich Gauss gave a probabilistic reason for the method, and said that he had used it since 1795 [@gauss1809; @stigler1981].

1. Show that the least squares estimate of $\mu$ from $y_i = \mu + \varepsilon_i$ is $\bar y$.
2. Show that the point $\mathbf{c}$ that minimizes $\sum_i \lVert\mathbf{p}_i - \mathbf{c}\rVert^2$ for points $\mathbf{p}_1, \dots, \mathbf{p}_n$ of $\mathbb{R}^3$ is their centre of gravity.
3. Show that under the normal linear model, the maximum likelihood estimator of $\boldsymbol{\beta}$ (@def:mle-mle) is the least squares estimator. Find the MLE of $\sigma^2$, and compare it with $s^2$.
:::

::: exercise exr:ols-galton {level=4 source=galton1886}
Galton found that "the height-deviate of the offspring is, on the average, two-thirds of the height-deviate of its mid-parentage" [@galton1886]. The mid-parent is the mean of the heights of the two parents. Assume that the father, the mother and the child have the same standard deviation $\sigma$, that the parents are independent, and that the child has the correlation $\rho$ with each parent.

1. Show that the slope of the regression of the child on the mid-parent is $2\rho$. Which $\rho$ gives Galton's two-thirds?
2. Find the slope of the regression of the mid-parent on the child.
3. Find the correlation of the child with the mid-parent. Is it larger than $\rho$?
:::

::: exercise exr:ols-cook {level=4 source=cook1977}
R. Dennis Cook built his measure on confidence ellipsoids for $\boldsymbol{\beta}$ [@cook1977]. Assume the normal linear model.

1. Show that $\{\mathbf{b} : (\mathbf{b} - \hat{\boldsymbol{\beta}})^{\mathsf T}X^{\mathsf T}X(\mathbf{b} - \hat{\boldsymbol{\beta}}) \le p s^2 F_{p, n-p, \alpha}\}$ is a confidence set of level $1 - \alpha$, where $P(F > F_{p, n-p, \alpha}) = \alpha$ for $F \sim F(p, n - p)$. Use @thm:ols-normal-inference.
2. Show that $\hat{\boldsymbol{\beta}}_{(i)}$ lies on the boundary of the ellipsoid of the level $1 - \alpha$ exactly when $D_i = F_{p, n-p, \alpha}$.
3. For the spring, $F_{2, 3, 0.5} = 0.881$. Which points move $\hat{\boldsymbol{\beta}}$ outside the 50% ellipsoid?
:::

## Talk about it

- A study finds that children who sleep longer get better marks. Which other columns would you put in the regression before you believe that sleep helps, and what can a regression on observed data never show?
- Ridge regression gives up unbiasedness for a smaller mean squared error. When would you accept a biased estimator, and when not?
- A colleague chooses the degree of a polynomial by cross-validation and then reports the confidence intervals of the chosen fit. Explain @pit:ols-select-then-test to them, and propose a better plan.
