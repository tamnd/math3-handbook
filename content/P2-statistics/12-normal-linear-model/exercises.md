---
title: Exercises
---

::: exercise exr:nlm-blue-mean {level=1}
Three instruments measure the same length $\mu$. The readings are $10.2$, $9.8$ and $10.6$, with the error variances $\sigma^2$, $\sigma^2$ and $4\sigma^2$, and the errors are independent.

1. Write the model in the form of @sec:nlm-gls, with $X = \mathbf{1}$ and a diagonal $V$.
2. Find the weights of the best linear unbiased estimator of $\mu$, and its value.
3. Compare its variance with the variance of the plain mean of the three readings.
:::

::: exercise exr:nlm-one-coefficient {level=1}
A regression with $n = 24$ observations and $p = 4$ coefficients gives $\hat\beta_3 = 1.5$ with the standard error $0.6$, and $\operatorname{RSS} = 40$.

1. Find the $F$ statistic of $H_0 : \beta_3 = 0$ and its degrees of freedom.
2. Compare it with $F_{1, 20, 0.05} = 4.351$. Is $H_0$ rejected at the level $0.05$?
3. Find $\operatorname{RSS}_0$ of the model without the third column.
:::

::: exercise exr:nlm-cochran-df {level=1}
A one-way layout has five groups with 4, 4, 6, 6 and 10 observations.

1. Give $n$ and the ranks of the three pieces of @ex:nlm-one-way-cochran.
2. Give the degrees of freedom of the $F$ test of equal group means.
3. Show that the two pieces after the first have ranks that add to $n - 1$, and say why.
:::

::: exercise exr:nlm-mle-bias {level=2}
In the normal linear model, let $m = n - p$ and consider the estimators $\frac{\operatorname{RSS}}{c}$ of $\sigma^2$ for $c > 0$.

1. Use $\frac{\operatorname{RSS}}{\sigma^2} \sim \chi^2(m)$ to show that the mean squared error is $\sigma^4\big(\frac{2m}{c^2} + (\frac{m}{c} - 1)^2\big)$.
2. Show that $c = m + 2$ gives the smallest mean squared error.
3. For $n = 10$ and $p = 3$, compare $c = 7$, $c = 9$ and $c = 10$. Which one is the maximum likelihood estimator?
:::

::: exercise exr:nlm-projection-form {level=2}
Let $\mathbf{Z}$ be standard normal in $\mathbb{R}^3$, $J$ the $3 \times 3$ matrix of ones, $A = I - \frac13J$ and $B = \frac13J$.

1. Show that $A$ and $B$ are symmetric with $A^2 = A$ and $B^2 = B$, and find their ranks.
2. Find the laws of $\mathbf{Z}^{\mathsf T}A\mathbf{Z}$ and $\mathbf{Z}^{\mathsf T}B\mathbf{Z}$, and show that they are independent.
3. Write the two forms in terms of $\bar Z$ and the $Z_i - \bar Z$.
:::

::: exercise exr:nlm-noncentral-direct {level=2}
Let $\mathbf{Y} \sim \mathcal{N}_r(\boldsymbol{\mu}, I_r)$, without the generating function of @prop:nlm-noncentral-mean.

1. Show that $E\,Y_i^2 = 1 + \mu_i^2$, and deduce $E\lVert\mathbf{Y}\rVert^2 = r + \lVert\boldsymbol{\mu}\rVert^2$.
2. Write $Y_i^2 = \mu_i^2 + 2\mu_iZ_i + Z_i^2$ with $Z_i$ standard normal, and show that $\operatorname{Var}Y_i^2 = 2 + 4\mu_i^2$.
3. Deduce the variance of $\chi^2(r, \lambda)$.
:::

::: exercise exr:nlm-two-rss {level=2}
A model with $n = 40$ and $p = 6$ has $\operatorname{RSS} = 120$. Without three of its columns, $\operatorname{RSS}_0 = 150$.

1. Find $F$ and its degrees of freedom.
2. Is the reduced model rejected at the level $0.05$, where $F_{3, 34, 0.05} = 2.883$?
3. Express $F$ through $R^2$ and $R_0^2$ of the two models, when both contain the intercept.
:::

::: exercise exr:nlm-wh-anscombe {level=2}
The first data set of Anscombe has $n = 11$, $\bar x = 9$, $S_{xx} = 110$, the line $\hat y = 3.0001 + 0.5001x$ and $s = 1.2366$ (@ex:ols-anscombe-bands). Use $F_{2, 9, 0.05} = 4.2565$ and $t_{9, 0.025} = 2.2622$.

1. Find the multiplier of the Working-Hotelling band.
2. Find the half-widths of the band and of the pointwise interval at $x = 9$ and at $x = 14$.
3. Why are the half-widths at $x = 4$ and $x = 14$ equal?
:::

::: exercise exr:nlm-m-positive {level=2}
Let $G$ be a $p \times p$ positive definite matrix and $C$ a $q \times p$ matrix of rank $q$. Show that $M = CGC^{\mathsf T}$ is positive definite. Where does the proof use the rank of $C$?
:::

::: exercise exr:nlm-ellipsoid-order {level=3}
Let $\Sigma_1$ and $\Sigma_2$ be positive definite $p \times p$ matrices with $\Sigma_2 - \Sigma_1$ positive semidefinite, and $E_i = \{\mathbf{u} : \mathbf{u}^{\mathsf T}\Sigma_i^{-1}\mathbf{u} \le k\}$ for some $k > 0$.

1. Use the proof of @prop:nlm-scheffe-shadows to show that $\mathbf{u} \in E_i$ if and only if $|\mathbf{a}^{\mathsf T}\mathbf{u}| \le \sqrt{k\,\mathbf{a}^{\mathsf T}\Sigma_i\mathbf{a}}$ for every $\mathbf{a}$.
2. Deduce that $E_1 \subseteq E_2$.
3. Apply this to the estimators of @ex:nlm-endpoint, and explain the two points of contact in @fig:nlm-gauss-markov.
:::

::: exercise exr:nlm-restricted {level=3}
Let $\tilde{\boldsymbol{\beta}} = \hat{\boldsymbol{\beta}} - GC^{\mathsf T}M^{-1}C\hat{\boldsymbol{\beta}}$ be the restricted estimator of the proof of @thm:nlm-f-test.

1. Derive $\tilde{\boldsymbol{\beta}}$ again with a Lagrange multiplier for the constraint $C\mathbf{b} = \mathbf{0}$.
2. Show that $\operatorname{Cov}\tilde{\boldsymbol{\beta}} = \sigma^2(G - GC^{\mathsf T}M^{-1}CG)$.
3. Show that under $H_0$, $\tilde{\boldsymbol{\beta}}$ is unbiased and its covariance is at most that of $\hat{\boldsymbol{\beta}}$ in the order of positive semidefinite matrices. Why does this not contradict @thm:nlm-gauss-markov?
:::

::: exercise exr:nlm-three-tests {level=3}
In the setting of @thm:nlm-f-test, let $\rho = \frac{\operatorname{RSS}_0}{\operatorname{RSS}}$. Three large-sample statistics are the Wald statistic $W = n(\rho - 1)$, the likelihood ratio statistic $\mathrm{LR} = n\log\rho$ and the score statistic $\mathrm{LM} = n(1 - \frac1\rho)$.

1. Show that $W \ge \mathrm{LR} \ge \mathrm{LM}$.
2. Show that each of them is an increasing function of $F$.
3. Explain why the three tests give the same decisions when each uses its exact critical value, and different decisions when each uses $\chi^2_{q, \alpha}$.
:::

::: exercise exr:nlm-independence-converse {level=3}
Let $\mathbf{Z}$ be standard normal in $\mathbb{R}^n$, and let $A$ and $B$ be projection matrices such that $\mathbf{Z}^{\mathsf T}A\mathbf{Z}$ and $\mathbf{Z}^{\mathsf T}B\mathbf{Z}$ are independent.

1. Show that $\operatorname{Var}\mathbf{Z}^{\mathsf T}S\mathbf{Z} = 2\operatorname{tr}S^2$ for every symmetric $S$.
2. Apply this to $S = A + B$, and deduce $\operatorname{tr}(AB) = 0$.
3. Show that $\operatorname{tr}(AB) = \operatorname{tr}\big((BA)^{\mathsf T}BA\big)$, and conclude that $AB = 0$.
:::

::: exercise exr:nlm-cochran-1934 {level=4 source=cochran1934}
Read the first part of Cochran's paper of 1934 [@cochran1934]. State his theorem on quadratic forms in the notation of @thm:nlm-cochran. Which conditions does he assume, and how does his proof differ from the proof by direct sums of this chapter? Then find his application to the analysis of covariance, and say which split of $\mathbb{R}^n$ it uses.
:::

::: exercise exr:nlm-aitken-1936 {level=4 source=aitken1936}
Read Aitken's paper of 1936 [@aitken1936]. Find his estimator for correlated observations and write it in the form @eq:nlm-gls. Then follow his proof that it has the smallest variance, and compare it with the whitening proof of @thm:nlm-aitken.
:::

::: exercise exr:nlm-plackett-1950 {level=4 source=plackett1950}
Plackett's paper of 1950 gives theorems on least squares [@plackett1950], among them a way to update the estimate when one observation is added. Let $A = X^{\mathsf T}X$ and add a row $\mathbf{x}$ with the response $y$.

1. Show that $(A + \mathbf{x}\mathbf{x}^{\mathsf T})^{-1} = A^{-1} - \frac{A^{-1}\mathbf{x}\mathbf{x}^{\mathsf T}A^{-1}}{1 + \mathbf{x}^{\mathsf T}A^{-1}\mathbf{x}}$.
2. Show that the new estimate is $\hat{\boldsymbol{\beta}} + \mathbf{k}(y - \mathbf{x}^{\mathsf T}\hat{\boldsymbol{\beta}})$ with $\mathbf{k} = \frac{A^{-1}\mathbf{x}}{1 + \mathbf{x}^{\mathsf T}A^{-1}\mathbf{x}}$.
3. Compare your formulas with those of the paper.
:::

::: exercise exr:nlm-compute {level=2 compute=true}
Use the packages `examples/P2/linmodel` and `examples/P2/dist`.

1. Build the design of three groups of 5 with `OneWay`. Simulate 4000 values of $F$ with equal group means and $\sigma = 1$ with `SimulateF`, and compute their distance `KS` from $F(2, 12)$. Compare it with $\frac{1.36}{\sqrt{4000}}$.
2. Simulate again with the group means $0$, $1.5$ and $3$ and $\sigma = 2$. Find the share of the values above $F_{2, 12, 0.05}$, and compare it with `FPower(0.05, 2, 12, 5.625)`.
3. Find the smallest common group size that gives the power $0.9$ for these means.
:::

## Talk about it

- Least squares is the best linear unbiased estimator. Why do many statisticians still prefer a biased or a nonlinear estimator for some data?
- A study reports a significant overall $F$ test, and then picks the largest difference of group means for its headline. Which intervals of @sec:nlm-ellipsoids should the authors use, and why?
- An economist always reports sandwich standard errors, even with 15 observations. What would you say to them?
