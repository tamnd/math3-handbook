---
title: When the assumptions fail
---

The normal linear model makes three assumptions about the errors: mean zero, the covariance $\sigma^2 I_n$, and the normal law. Real errors are seldom exactly normal, and their variances are often unequal. This section sorts the results of the chapter by what they need, and gives a repair for unequal variances.

## Without normality

The theorem of Gauss and Markov and the moments of @thm:ols-moments need only the first two assumptions. So without normality, $\hat{\boldsymbol{\beta}}$ is still unbiased with the covariance $\sigma^2(X^{\mathsf T}X)^{-1}$, it is still the best linear unbiased estimator, and $s^2$ is still unbiased. What fails is the exact law: $\frac{\operatorname{RSS}}{\sigma^2}$ is no longer $\chi^2(n - p)$, $\hat{\boldsymbol{\beta}}$ is no longer normal, and the $F$ statistic no longer has the law $F(q, n - p)$.

For large samples the exact law comes back as a limit. The estimator $\hat{\boldsymbol{\beta}} - \boldsymbol{\beta} = G X^{\mathsf T}\boldsymbol{\varepsilon}$ is a weighted sum of the independent errors, and a central limit theorem makes it close to normal when no single weight dominates. The weights are measured by the [[hat-value|hat values]] $h_{ii}$.

::: proposition prop:nlm-large-sample (The F test in large samples) {lean="none: needs the central limit theorem for triangular arrays in several dimensions; Mathlib does not have it"}
Let the errors be independent and identically distributed with mean 0 and a finite variance $\sigma^2$, and let the design change with $n$ so that $\max_i h_{ii} \to 0$ as $n \to \infty$, with $p$ and $C$ fixed. Then under $H_0 : C\boldsymbol{\beta} = \mathbf{0}$, the statistic $qF$ converges in law to $\chi^2(q)$, and the $F$ test of the level $\alpha$ has a rejection probability that tends to $\alpha$.
:::

We do not prove the proposition here. The proof uses the central limit theorem of Lindeberg for the weighted sums $\mathbf{a}^{\mathsf T}X^{\mathsf T}\boldsymbol{\varepsilon}$, and the law of large numbers for $s^2$. P7 Mathematical Statistics gives the proof. The condition on the hat values is needed. If one observation keeps a hat value near 1, then its error has a large weight in the estimate. The law of the estimate stays close to the law of that error, whatever $n$ is.

Since $qF(q, m)$ tends to $\chi^2(q)$ as $m \to \infty$, the $F$ points and the chi-squared points agree in large samples. The $F$ test is exact under normality and approximately right without it, so it is the safe choice in both cases.

## Unequal variances

Now let the errors be independent with mean 0 and the variances $\sigma_1^2, \dots, \sigma_n^2$, which may differ. This is called heteroscedasticity. By @eq:nlm-ols-wrong-cov with $\sigma^2V = \operatorname{diag}(\sigma_i^2)$, the covariance of $\hat{\boldsymbol{\beta}}$ is
$$ \operatorname{Cov}\hat{\boldsymbol{\beta}} = G\Big(\sum_{i=1}^n \sigma_i^2\mathbf{x}_i\mathbf{x}_i^{\mathsf T}\Big)G , \qquad G = (X^{\mathsf T}X)^{-1} . $$ {#eq:nlm-sandwich-true}
The classical estimate $s^2G$ assumes that all $\sigma_i^2$ are equal, and it can be too small or too large. If the variances were known, @thm:nlm-aitken would apply. When they are not, we can still estimate @eq:nlm-sandwich-true. The formula has the matrix $G$ on both sides of a middle part, which gives the name of the estimator below.

::: proposition prop:nlm-sandwich (The sandwich estimator)
Let the errors be independent with mean 0 and the variances $\sigma_i^2$, and let $\mathbf{e} = (I - H)\mathbf{Y}$ be the residuals.

1. $E\,e_i^2 = (1 - h_{ii})^2\sigma_i^2 + \sum_{j \ne i} h_{ij}^2\sigma_j^2$. If all $\sigma_j^2 = \sigma^2$, this is $(1 - h_{ii})\sigma^2$.
2. The **sandwich estimator** $\hat V = G\big(\sum_i e_i^2\mathbf{x}_i\mathbf{x}_i^{\mathsf T}\big)G$ of @eq:nlm-sandwich-true satisfies
$$ E\hat V = G\Big(\sum_{i=1}^n E(e_i^2)\,\mathbf{x}_i\mathbf{x}_i^{\mathsf T}\Big)G . $$
:::

::: proof
1. Since $(I - H)X = 0$, $\mathbf{e} = (I - H)\boldsymbol{\varepsilon}$, so $e_i = \sum_j(\delta_{ij} - h_{ij})\varepsilon_j$, where $\delta_{ij}$ is 1 for $i = j$ and 0 otherwise. The $\varepsilon_j$ are independent with mean 0, so $E\,e_i^2 = \sum_j(\delta_{ij} - h_{ij})^2\sigma_j^2$, which is the formula. With equal variances it is $\sigma^2(1 - 2h_{ii} + \sum_j h_{ij}^2) = \sigma^2(1 - h_{ii})$, because $\sum_j h_{ij}^2 = (H^2)_{ii} = h_{ii}$.
2. The matrix $\hat V$ is linear in the numbers $e_i^2$, with fixed matrix coefficients. Take the mean of each term.
:::

::: lean prop:nlm-sandwich
:::

When all the $h_{ij}$ are small, $E\,e_i^2$ is close to $\sigma_i^2$, and $\hat V$ is close to the truth on average. Under the conditions of @prop:nlm-large-sample with unequal but bounded variances, the intervals $\hat\beta_j \pm z_{\alpha/2}\sqrt{\hat V_{jj}}$ have the coverage close to $1 - \alpha$ for large $n$, whatever the pattern of the variances. Halbert White proved a result of this kind in 1980 and gave with it a test for unequal variances [@white1980].

::: example ex:nlm-spring-sandwich (Sandwich standard errors for the spring)
The spring residuals are $\mathbf{e} = (-0.2, -0.1, 1.0, -0.9, 0.2)$, with the hat values $0.6, 0.3, 0.2, 0.3, 0.6$. The middle matrix is $\sum_i e_i^2\mathbf{x}_i\mathbf{x}_i^{\mathsf T} = \begin{pmatrix} 1.9 & 6.5 \\ 6.5 & 23.04 \end{pmatrix}$, and
$$ \hat V = \begin{pmatrix} 0.0826 & -0.0302 \\ -0.0302 & 0.0114 \end{pmatrix} . $$
The sandwich standard errors are $0.287$ and $0.107$, against the classical $0.835$ and $0.252$. They are much smaller here because the two large residuals sit at $x = 3$ and $x = 4$, near the middle, where they move the slope little. The two end points have the hat value $0.6$, and their residuals are shrunk by the factor $1 - h_{ii} = 0.4$ on average.
:::

@fig:nlm-sandwich shows both halves of the story. Unequal variances make the classical interval wrong at every sample size, and more data do not help. The sandwich interval is right in large samples, but in small samples it is too short, as the example showed.

::: figure fig:nlm-sandwich {fig=p2-nlm-sandwich width=1}
The coverage of the nominal 95 percent $t$ interval for the slope under unequal variances, against the sample size, from 4000 simulations at each $n$ (seed 3). The design has $x_i = \frac{i - 0.5}{n}$ on $(0, 1)$, the mean $1 + 2x$, and the error standard deviation $0.1 + 2x^2$, which is largest at the right end. The classical interval stays near 89 percent for every $n$. The sandwich interval is worse for $n = 10$ and approaches 95 percent as $n$ grows.
:::

::: pitfall pit:nlm-sandwich-small-n (Sandwich standard errors are too small in small samples)
By part 1 of @prop:nlm-sandwich, residuals at points with large hat values are shrunk, so the sandwich estimator is biased downward. With $n = 10$ or 20 the bias is large, and the intervals cover less often than they claim. Programs offer corrections that divide $e_i^2$ by $1 - h_{ii}$, or multiply $\hat V$ by $\frac{n}{n - p}$; use one of them in small samples, and do not trust any version when a hat value is close to 1.
:::

::: check chk:nlm-robustness
1. Which results of this chapter hold without normal errors, and which do not?
2. A design of $n = 100$ rows has one hat value $0.9$. Does @prop:nlm-large-sample protect the $F$ test?
3. In @ex:nlm-spring-sandwich, compute $E\,e_1^2$ under equal variances.
:::
