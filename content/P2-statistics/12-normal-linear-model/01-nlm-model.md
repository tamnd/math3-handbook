---
title: The normal linear model
---

Chapter 10 used normal errors only at the end, to find the laws of $t$ statistics. This chapter puts the normal law into the model from the start. The model then has a density, so we can write its likelihood, and every estimator and test of the chapter has an exact law for every sample size.

## The model

::: definition def:nlm-normal-linear-model (Normal linear model)
Let $X$ be a known $n \times p$ matrix of rank $p$, with $p < n$. The **normal linear model** says that
$$ \mathbf{Y} = X\boldsymbol{\beta} + \boldsymbol{\varepsilon} , \qquad \boldsymbol{\varepsilon} \sim \mathcal{N}_n(\mathbf{0}, \sigma^2 I_n) , $$
with the unknown parameters $\boldsymbol{\beta} \in \mathbb{R}^p$ and $\sigma^2 > 0$. Equivalently, $\mathbf{Y} \sim \mathcal{N}_n(X\boldsymbol{\beta}, \sigma^2 I_n)$.
:::

::: lean def:nlm-normal-linear-model
:::

This is the [[linear-regression-model|linear regression model]] of @def:ols-linear-model with normal errors. The [[design-matrix|design matrix]] $X$ is fixed. When the regressors are random, as in a survey, we work conditionally on their observed values, and all the statements of the chapter hold given $X$.

The model says three things about the errors: they have mean $\mathbf{0}$, the covariance $\sigma^2 I_n$, and a normal law. Only the first two are needed for the theorem of Gauss and Markov in @sec:nlm-gauss-markov. The normal law is needed for the exact laws of @sec:nlm-cochran and @sec:nlm-f-test. @sec:nlm-robustness asks what is left when the third or the second condition fails.

The density of $\mathbf{Y}$ at $\mathbf{y}$ is
$$ f(\mathbf{y}; \boldsymbol{\beta}, \sigma^2) = (2\pi\sigma^2)^{-n/2} \exp\Big( -\frac{\lVert \mathbf{y} - X\boldsymbol{\beta} \rVert^2}{2\sigma^2} \Big) , $$
since the coordinates are independent with the variance $\sigma^2$. The exponent contains the sum of squares of least squares. This is the link between the normal law and least squares that Gauss used in 1809 [@gauss1809].

## Maximum likelihood

Let $\hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf{y}$ be the [[least-squares-estimator|least squares estimate]] and $\operatorname{RSS} = \lVert \mathbf{y} - X\hat{\boldsymbol{\beta}} \rVert^2$. The residual vector $\mathbf{y} - X\hat{\boldsymbol{\beta}}$ is orthogonal to the columns of $X$ (@thm:normal-equations). So for every $\mathbf{b} \in \mathbb{R}^p$, the theorem of Pythagoras gives
$$ \lVert \mathbf{y} - X\mathbf{b} \rVert^2 = \operatorname{RSS} + (\hat{\boldsymbol{\beta}} - \mathbf{b})^{\mathsf T} X^{\mathsf T}X (\hat{\boldsymbol{\beta}} - \mathbf{b}) . $$ {#eq:nlm-split}
The second term is a [[quadratic-form|quadratic form]] in $\hat{\boldsymbol{\beta}} - \mathbf{b}$ with the [[positive-definite|positive definite]] matrix $X^{\mathsf T}X$. It is zero only at $\mathbf{b} = \hat{\boldsymbol{\beta}}$. This identity is used again in @sec:nlm-ellipsoids, where its level sets become ellipsoids.

::: proposition prop:nlm-mle (Maximum likelihood in the normal linear model)
In the model of @def:nlm-normal-linear-model, assume $\operatorname{RSS} > 0$. The [[maximum-likelihood-estimator|maximum likelihood estimators]] are
$$ \hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf{y} , \qquad \hat{\sigma}^2 = \frac{\operatorname{RSS}}{n} , $$
and the maximum of the log likelihood is $-\frac{n}{2}\big(\ln(2\pi\hat{\sigma}^2) + 1\big)$.
:::

::: proof
The log likelihood is $\ell(\mathbf{b}, s) = -\frac{n}{2}\ln(2\pi s) - \frac{1}{2s}\lVert \mathbf{y} - X\mathbf{b} \rVert^2$ for $s > 0$. For each fixed $s$, @eq:nlm-split shows that $\ell$ is largest at $\mathbf{b} = \hat{\boldsymbol{\beta}}$, which does not depend on $s$. So we maximize the profile $\ell(\hat{\boldsymbol{\beta}}, s) = -\frac{n}{2}\ln(2\pi s) - \frac{\operatorname{RSS}}{2s}$, as in @def:mle-profile. Its derivative $-\frac{n}{2s} + \frac{\operatorname{RSS}}{2s^2}$ is positive for $s < \frac{\operatorname{RSS}}{n}$ and negative after. So the maximum is at $s = \frac{\operatorname{RSS}}{n}$, and the value there is $-\frac{n}{2}\ln(2\pi\hat{\sigma}^2) - \frac{n}{2}$.
:::

::: lean prop:nlm-mle
:::

The estimator of $\boldsymbol{\beta}$ is the same as in Chapter 10: under normal errors, least squares is maximum likelihood. The estimator of $\sigma^2$ is not $s^2 = \frac{\operatorname{RSS}}{n - p}$ but $\hat{\sigma}^2 = \frac{\operatorname{RSS}}{n}$. By @prop:ols-rss-expectation, $E\operatorname{RSS} = (n - p)\sigma^2$, so
$$ E\hat{\sigma}^2 = \frac{n - p}{n}\sigma^2 . $$
The bias is $-\frac{p}{n}\sigma^2$. The fit uses $p$ directions of $\mathbb{R}^n$ to follow the data, and the residuals live in the other $n - p$ directions, so they are smaller than the errors.

::: example ex:nlm-spring-mle (The spring by maximum likelihood)
For the spring of @ex:ols-spring, with the loads $x = 1, \dots, 5$ and the lengths $y = 2, 3, 5, 4, 6$, least squares gives $\hat{\boldsymbol{\beta}} = (1.3, 0.9)$ and $\operatorname{RSS} = 1.9$. So $\hat{\sigma}^2 = \frac{1.9}{5} = 0.38$, while $s^2 = \frac{1.9}{3} = 0.633$. The maximum of the log likelihood is $-2.5\,(\ln(2\pi \cdot 0.38) + 1) = -4.676$. With five points and two coefficients, the maximum likelihood estimate of $\sigma^2$ is $40$ percent smaller than the unbiased one.
:::

## Sufficiency

Expand the exponent of the density with @eq:nlm-split at $\mathbf{b} = \boldsymbol{\beta}$:
$$ f(\mathbf{y}; \boldsymbol{\beta}, \sigma^2) = (2\pi\sigma^2)^{-n/2} \exp\Big( -\frac{\operatorname{RSS} + (\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})}{2\sigma^2} \Big) . $$
The data enter only through $\hat{\boldsymbol{\beta}}$ and $\operatorname{RSS}$. By the factorization theorem (@thm:pest-factorization), the pair $(\hat{\boldsymbol{\beta}}, \operatorname{RSS})$ is sufficient for $(\boldsymbol{\beta}, \sigma^2)$. The density is also an exponential family of full rank in the statistics $X^{\mathsf T}\mathbf{y}$ and $\lVert \mathbf{y} \rVert^2$ (@def:pest-exponential-family), so the pair is complete. @sec:nlm-gauss-markov uses this to compare least squares with all unbiased estimators, not only the linear ones.

@thm:ols-normal-inference gave the laws of these two statistics: $\hat{\boldsymbol{\beta}} \sim \mathcal{N}_p(\boldsymbol{\beta}, \sigma^2(X^{\mathsf T}X)^{-1})$ and $\frac{\operatorname{RSS}}{\sigma^2} \sim \chi^2(n - p)$, independent. The proof used one projection. The $F$ test needs several projections at once, and @sec:nlm-cochran gives the general tool.

::: pitfall pit:nlm-mle-variance (The maximum likelihood variance is too small when p/n is large)
The bias factor $\frac{n - p}{n}$ is close to 1 only when $p$ is small against $n$. A model with $n = 20$ observations and $p = 10$ coefficients has $E\hat{\sigma}^2 = \frac{\sigma^2}{2}$. Every interval built from $\hat{\sigma}^2$ is then too short. Use $s^2$ for intervals and tests. The bias of $\hat{\sigma}^2$ does not vanish when $p$ grows with $n$ at a fixed ratio.
:::

::: check chk:nlm-model
1. A normal linear model has $n = 12$, $p = 4$ and $\operatorname{RSS} = 24$. Find $\hat{\sigma}^2$ and $s^2$.
2. Why does the maximum likelihood estimate of $\boldsymbol{\beta}$ not depend on $\sigma^2$?
3. In @eq:nlm-split, why is the cross term $2(\mathbf{y} - X\hat{\boldsymbol{\beta}})^{\mathsf T}X(\hat{\boldsymbol{\beta}} - \mathbf{b})$ zero?
:::
