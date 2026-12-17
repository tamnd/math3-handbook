---
title: Summary
---

- The normal linear model is $\mathbf{Y} \sim \mathcal{N}_n(X\boldsymbol{\beta}, \sigma^2 I_n)$. Its maximum likelihood estimates are $\hat{\boldsymbol{\beta}}$ of least squares and $\hat{\sigma}^2 = \frac{\operatorname{RSS}}{n}$, which is biased downward (@def:nlm-normal-linear-model, @prop:nlm-mle, @pit:nlm-mle-variance).
- A linear estimator $\mathbf{c}^{\mathsf T}\mathbf{Y}$ is unbiased for $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ when $X^{\mathsf T}\mathbf{c} = \mathbf{a}$. A linear function is estimable when $\mathbf{a}$ is in the row space of $X$ (@def:nlm-linear-unbiased, @eq:nlm-unbiased, @prop:nlm-estimable).
- Gauss-Markov: with uncorrelated errors of equal variance, $\mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}}$ has the smallest variance among the linear unbiased estimators, and $\operatorname{Cov}\tilde{\boldsymbol{\beta}} - \operatorname{Cov}\hat{\boldsymbol{\beta}}$ is positive semidefinite. The claim says nothing about biased or nonlinear estimators (@thm:nlm-gauss-markov, @pit:nlm-best-in-class).
- With $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2V$, generalized least squares $(X^{\mathsf T}V^{-1}X)^{-1}X^{\mathsf T}V^{-1}\mathbf{Y}$ is best. It is least squares on the data whitened by $V^{-1/2}$, and weighted least squares when $V$ is diagonal (@def:nlm-gls, @thm:nlm-aitken, @alg:nlm-gls).
- For standard normal $\mathbf{Z}$ and symmetric $A$, $\mathbf{Z}^{\mathsf T}A\mathbf{Z}$ is chi-squared exactly when $A^2 = A$, with $\operatorname{rank}A$ degrees of freedom. Two such forms are independent when $AB = 0$ (@thm:nlm-idempotent-chi-squared, @prop:nlm-craig).
- Cochran: if $I_n = \sum_i A_i$ with symmetric $A_i$ and $\sum_i\operatorname{rank}A_i = n$, the forms $\mathbf{Z}^{\mathsf T}A_i\mathbf{Z}$ are independent chi-squared variables (@thm:nlm-cochran, @eq:nlm-three-pieces).
- Away from the null hypothesis the forms are noncentral, with the mean $r + \lambda$ for $\chi^2(r, \lambda)$; the power of a test grows with $\lambda$ (@def:nlm-noncentral-chi-squared, @prop:nlm-noncentral-mean).
- The $F$ statistic of $H_0 : C\boldsymbol{\beta} = \mathbf{0}$ is $\frac{(\operatorname{RSS}_0 - \operatorname{RSS})/q}{\operatorname{RSS}/(n - p)}$. It has the law $F(q, n - p, \lambda)$, it is the likelihood ratio test, and the $t$ test and the one-way analysis of variance are special cases (@thm:nlm-f-test, @prop:nlm-f-lrt, @cor:nlm-t-test, @cor:nlm-anova-f).
- The confidence ellipsoid for $\boldsymbol{\beta}$ comes from the same $F$ law. Its shadows on all directions give Scheffé intervals, and on the regression line the Working-Hotelling band (@prop:nlm-ellipsoid, @prop:nlm-scheffe-shadows, @prop:nlm-working-hotelling).
- Without normality the estimates keep their means and covariances, and the $F$ test is right in large samples when the hat values are small. With unequal variances, the sandwich estimator gives consistent standard errors, but it is too small in small samples (@prop:nlm-large-sample, @prop:nlm-sandwich, @pit:nlm-sandwich-small-n).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\hat{\sigma}^2$ | the maximum likelihood estimator $\operatorname{RSS}/n$ of the error variance | @sec:nlm-model |
| $\hat{\boldsymbol{\beta}}_{\mathrm{GLS}}$ | the generalized least squares estimator | @sec:nlm-gls |
| $s_V^2$ | the unbiased estimator of $\sigma^2$ from the generalized least squares residuals | @sec:nlm-gls |
| $\operatorname{RSS}_0$ | the residual sum of squares of the reduced model | @sec:nlm-f-test |
| $P_0$ | the hat matrix of the reduced model | @sec:nlm-f-test |
| $\hat V$ | the sandwich estimator of the covariance of the least squares estimator | @sec:nlm-robustness |
