---
title: The mean and the covariance of the estimator
---

Repeat Lan's experiment with the same loads, and the readings change, so the fitted line changes. @fig:ols-sampling shows thirty fits of one model. The lines scatter around the true line, more at the ends than in the middle. This section computes the mean and the covariance matrix of $\hat{\boldsymbol{\beta}}$, and finds an unbiased estimator of $\sigma^2$.

## Mean and covariance

We use two rules for a random vector $\mathbf{Z}$ and a fixed matrix $A$: $E(A\mathbf{Z}) = A\,E\mathbf{Z}$, and $\operatorname{Cov}(A\mathbf{Z}) = A \operatorname{Cov}(\mathbf{Z}) A^{\mathsf T}$. Both follow from the linearity of the mean, entry by entry.

::: theorem thm:ols-moments (Mean and covariance of the least squares estimator)
In the model of @def:ols-linear-model,
$$ E\hat{\boldsymbol{\beta}} = \boldsymbol{\beta} , \qquad \operatorname{Cov}\hat{\boldsymbol{\beta}} = \sigma^2 (X^{\mathsf T}X)^{-1} . $$
Moreover $E\mathbf{e} = \mathbf{0}$ and $\operatorname{Cov}\mathbf{e} = \sigma^2(I - H)$, so $\operatorname{Var} e_i = \sigma^2(1 - h_{ii})$, where $h_{ii}$ is the entry $(i, i)$ of $H$.
:::

::: proof
Let $A = (X^{\mathsf T}X)^{-1}X^{\mathsf T}$. Then $AX = I_p$, so
$$ \hat{\boldsymbol{\beta}} = A(X\boldsymbol{\beta} + \boldsymbol{\varepsilon}) = \boldsymbol{\beta} + A\boldsymbol{\varepsilon} . $$
Hence $E\hat{\boldsymbol{\beta}} = \boldsymbol{\beta} + A\,E\boldsymbol{\varepsilon} = \boldsymbol{\beta}$, and
$$ \operatorname{Cov}\hat{\boldsymbol{\beta}} = A(\sigma^2 I)A^{\mathsf T} = \sigma^2 (X^{\mathsf T}X)^{-1}X^{\mathsf T}X(X^{\mathsf T}X)^{-1} = \sigma^2(X^{\mathsf T}X)^{-1} . $$
For the residuals, $(I - H)X = 0$ gives $\mathbf{e} = (I - H)\mathbf{Y} = (I - H)\boldsymbol{\varepsilon}$. So $E\mathbf{e} = \mathbf{0}$ and $\operatorname{Cov}\mathbf{e} = \sigma^2(I - H)(I - H)^{\mathsf T} = \sigma^2(I - H)$, by @prop:ols-hat-properties.
:::

::: lean thm:ols-moments
:::

So $\hat{\boldsymbol{\beta}}$ is an unbiased estimator of $\boldsymbol{\beta}$ (@def:pest-bias). The covariance matrix depends on the design through $(X^{\mathsf T}X)^{-1}$ and on the noise through $\sigma^2$. The residuals do not have equal variances: a point with a large $h_{ii}$ has a residual with a small variance. @sec:ols-diagnostics returns to this fact.

## An unbiased estimator of the variance

The variance $\sigma^2$ is the mean of $\varepsilon_i^2$. The errors are not observed, so we use the residuals. Their squares are smaller on average, because the fit pulls the line towards the points.

::: proposition prop:ols-rss-expectation (The mean of the residual sum of squares)
In the model of @def:ols-linear-model, $E\operatorname{RSS} = (n - p)\sigma^2$. So
$$ s^2 = \frac{\operatorname{RSS}}{n - p} $$
is an unbiased estimator of $\sigma^2$.
:::

::: proof
By the proof of @thm:ols-moments, $\mathbf{e} = (I - H)\boldsymbol{\varepsilon}$. Since $I - H$ is symmetric and idempotent, $\operatorname{RSS} = \boldsymbol{\varepsilon}^{\mathsf T}(I - H)\boldsymbol{\varepsilon} = \sum_{i,j} (I - H)_{ij} \varepsilon_i \varepsilon_j$. Now $E\varepsilon_i\varepsilon_j = \sigma^2$ when $i = j$ and 0 otherwise. So
$$ E\operatorname{RSS} = \sigma^2 \sum_i (I - H)_{ii} = \sigma^2 \operatorname{tr}(I - H) = (n - p)\sigma^2 , $$
by @prop:ols-hat-properties.
:::

::: lean prop:ols-rss-expectation
:::

The divisor $n - p$ counts the dimensions left for the residuals after the fit uses $p$ of them. For $p = 1$ and $X = \mathbf{1}$, the fitted values are all $\bar Y$, and $s^2$ is the sample variance with the divisor $n - 1$. The square root $s$ estimates $\sigma$, and we call it the residual standard error. The standard error of $\hat\beta_j$ is $\operatorname{se}_j = s\sqrt{c_{jj}}$, where $c_{jj}$ is the entry $(j, j)$ of $(X^{\mathsf T}X)^{-1}$.

## Simple regression

For a line the inverse of $X^{\mathsf T}X$ has a closed form, and the formulas show how the design affects the estimates.

::: proposition prop:ols-simple-formulas (The formulas of simple regression)
Let $X$ have the rows $(1, x_i)$, with $S_{xx} = \sum_i (x_i - \bar x)^2 > 0$. Then
$$ (X^{\mathsf T}X)^{-1} = \begin{bmatrix} \frac1n + \frac{\bar x^2}{S_{xx}} & -\frac{\bar x}{S_{xx}} \\ -\frac{\bar x}{S_{xx}} & \frac{1}{S_{xx}} \end{bmatrix} , \qquad h_{ii} = \frac1n + \frac{(x_i - \bar x)^2}{S_{xx}} . $$
In particular $\operatorname{Var}\hat\beta_1 = \frac{\sigma^2}{S_{xx}}$, $\operatorname{Var}\hat\beta_0 = \sigma^2\big(\frac1n + \frac{\bar x^2}{S_{xx}}\big)$ and $\operatorname{Cov}(\hat\beta_0, \hat\beta_1) = -\frac{\sigma^2\bar x}{S_{xx}}$.
:::

::: proof
Here $X^{\mathsf T}X$ has the entries $n$, $\sum x_i = n\bar x$ and $\sum x_i^2 = S_{xx} + n\bar x^2$. Its determinant is $n(S_{xx} + n\bar x^2) - n^2\bar x^2 = nS_{xx}$, and the inverse of a $2 \times 2$ matrix gives the formula. Then $h_{ii} = (1, x_i)(X^{\mathsf T}X)^{-1}(1, x_i)^{\mathsf T} = \frac1n + \frac{\bar x^2 - 2x_i\bar x + x_i^2}{S_{xx}}$. The variances follow from @thm:ols-moments.
:::

::: lean prop:ols-simple-formulas
:::

The variance of the slope falls as $S_{xx}$ grows. To measure a slope well, spread the $x_i$ out. The intercept and the slope are negatively correlated when $\bar x > 0$: a line that is too steep must start too low to pass near the point of means. If we centre the $x_i$, so that $\bar x = 0$, the two estimates are uncorrelated.

::: example ex:ols-spring-se (Standard errors for the spring)
In @ex:ols-spring, $n = 5$, $p = 2$, $\operatorname{RSS} = 1.9$, so $s^2 = \frac{1.9}{3} = 0.6333$ and $s = 0.796$. With $S_{xx} = 10$ and $\bar x = 3$,
$$ \operatorname{se}(\hat\beta_1) = \sqrt{\frac{0.6333}{10}} = 0.252 , \qquad \operatorname{se}(\hat\beta_0) = \sqrt{0.6333\Big(\frac15 + \frac{9}{10}\Big)} = 0.835 . $$
The correlation of the two estimates is $\frac{-0.3}{\sqrt{1.1 \cdot 0.1}} = -0.905$. The hat values are $h_{ii} = 0.2 + \frac{(x_i - 3)^2}{10} = 0.6, 0.3, 0.2, 0.3, 0.6$.
:::

::: figure fig:ols-sampling {fig=p2-ols-sampling width=0.8}
Thirty data sets from the model $Y = 1 + 0.5x + \varepsilon$ with $x = 1, \dots, 10$ and $\sigma = 1$. (a) The thirty fitted lines and the true line. They cross near the point of means and spread at the ends. (b) The thirty pairs $(\hat\beta_0, \hat\beta_1)$ and the ellipse that holds such a pair with the probability $0.95$. The correlation of the two estimates is $-0.886$.
:::

::: pitfall pit:ols-moment-conditions (The formulas need the conditions on the errors)
The mean $E\hat{\boldsymbol{\beta}} = \boldsymbol{\beta}$ needs only $E\boldsymbol{\varepsilon} = \mathbf{0}$. The covariance $\sigma^2(X^{\mathsf T}X)^{-1}$ also needs equal variances and no correlation. Data collected over time are often correlated, and errors often grow with the mean. Then the estimator is still unbiased, but the standard errors of this section are wrong, and often too small.
:::

::: check chk:ols-moments
1. In the model with $X = \mathbf{1}$, what are $\hat\beta_0$, its variance and $s^2$?
2. Minh can measure a slope at 10 loads between 0 and 10 kg. Which choice of loads makes $\operatorname{Var}\hat\beta_1$ smallest?
3. Why are the fitted lines of @fig:ols-sampling closest together near $x = 5.5$?
:::
