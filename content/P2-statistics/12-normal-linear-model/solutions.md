---
title: Solutions
---

## Check yourself

::: answer chk:nlm-model
1. $\hat{\sigma}^2 = \frac{24}{12} = 2$ and $s^2 = \frac{24}{8} = 3$.
2. By @eq:nlm-split, for each fixed $\sigma^2$ the likelihood is largest where $\lVert\mathbf{y} - X\mathbf{b}\rVert^2$ is smallest, and this point does not involve $\sigma^2$.
3. The residual $\mathbf{y} - X\hat{\boldsymbol{\beta}}$ is orthogonal to the column space of $X$, and $X(\hat{\boldsymbol{\beta}} - \mathbf{b})$ lies in it.
:::

::: answer chk:nlm-linear-unbiased
1. Yes, the weights $\frac14, \frac12, \frac14$ add to 1. The variance is $\sigma^2(\frac1{16} + \frac14 + \frac1{16}) = 0.375\sigma^2$, against $\frac13\sigma^2$ for the mean.
2. $\sum_i c_i = \frac{-1 - 1 + 1 + 1}{6} = 0$ and $\sum_i c_ix_i = \frac{-1 - 2 + 4 + 5}{6} = 1$.
3. Yes: $(2, 1, 1) = (1, 1, 0) + (1, 0, 1)$ is in the row space. It is the sum of the two group means.
:::

::: answer chk:nlm-gauss-markov
1. With $\mathbf{a} = (1, 3)$, the end-point estimator gives $\sigma^2(1.325 - 2.25 + 1.125) = 0.2\sigma^2$ and least squares gives $\sigma^2(1.1 - 1.8 + 0.9) = 0.2\sigma^2$. Both equal $\operatorname{Var}\bar Y$.
2. Unbiasedness: the ridge estimator has the mean $(X^{\mathsf T}X + \lambda I)^{-1}X^{\mathsf T}X\boldsymbol{\beta} \ne \boldsymbol{\beta}$.
3. The formula $\operatorname{Var}\mathbf{c}^{\mathsf T}\mathbf{Y} = \sigma^2\lVert\mathbf{c}\rVert^2$ needs it. With another covariance, the variance is measured by another quadratic form, and the orthogonal split no longer gives the smallest value.
:::

::: answer chk:nlm-gls
1. The weights are proportional to $1, \frac14, \frac14$, so they are $\frac23, \frac16, \frac16$.
2. $\operatorname{Cov}V^{-1/2}\boldsymbol{\varepsilon} = V^{-1/2}(\sigma^2V)V^{-1/2} = \sigma^2 I_n$.
3. The weighted slope, with $0.247\sigma^2$ against $0.3\sigma^2$. The ordinary slope has a variance $1.22$ times larger.
:::

::: answer chk:nlm-quadratic-forms
1. No. The matrix $\begin{pmatrix} 1 & 0.5 \\ 0.5 & 1 \end{pmatrix}$ has the eigenvalues $1.5$ and $0.5$, not 0 and 1.
2. The mean is $4 + 6 = 10$ and the variance is $8 + 24 = 32$.
3. $\bar Z = \mathbf{b}^{\mathsf T}\mathbf{Z}$ with $\mathbf{b} = \frac1n\mathbf{1}$, and $\sum_i(Z_i - \bar Z)^2 = \mathbf{Z}^{\mathsf T}A\mathbf{Z}$ with $A = I - \frac1n\mathbf{1}\mathbf{1}^{\mathsf T}$. Since $A\mathbf{b} = \mathbf{0}$, the proposition applies.
:::

::: answer chk:nlm-cochran
1. $\chi^2(1)$, $\chi^2(4)$ and $\chi^2(15)$, independent.
2. They can add to $I_5$, for example $\operatorname{diag}(1, 1, 0, 0, 0)$, $\operatorname{diag}(0, 0, 1, \frac12, 0)$ and $\operatorname{diag}(0, 0, 0, \frac12, 1)$. They cannot all be projections, since by the converse the ranks would then add to 5, not 6.
3. $1$, $3$ and $20$.
:::

::: answer chk:nlm-f-test
1. $F = \frac{12/2}{50/25} = 3$, with the degrees of freedom 2 and 25.
2. $\operatorname{RSS}_0$ is a minimum over the smaller set of vectors $\mathbf{b}$ with $C\mathbf{b} = \mathbf{0}$.
3. $\lambda = \frac{1}{\sigma^2}\sum_i n_i(\mu_i - \bar\mu)^2$ is linear in the group sizes when the means are fixed.
:::

::: answer chk:nlm-ellipsoids
1. $\sqrt{3 \cdot 3.10} = 3.05$, about $1.46$ times $t_{20, 0.025}$.
2. $X^{\mathsf T}X$ has the small eigenvalue $0.845$, because the loads are all positive and the columns $\mathbf{1}$ and $\mathbf{x}$ point in similar directions.
3. Wider. The band uses $\sqrt{2F_{2, n-2, \alpha}}$, which is larger than $t_{n-2, \alpha/2}$, to cover all $x$ at once.
:::

::: answer chk:nlm-robustness
1. Without normality: the unbiasedness of $\hat{\boldsymbol{\beta}}$ and $s^2$, the covariance $\sigma^2(X^{\mathsf T}X)^{-1}$ and the theorems of Gauss, Markov and Aitken. The exact $t$, chi-squared and $F$ laws, and so the exact levels and coverages, need normality.
2. No. The largest hat value does not tend to 0, so the law of $F$ depends on the law of the error at that point.
3. $(1 - 0.6)\sigma^2 = 0.4\sigma^2$.
:::

## Exercises

::: solution exr:nlm-blue-mean
1. $\mathbf{Y} = \mathbf{1}\mu + \boldsymbol{\varepsilon}$ with $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2\operatorname{diag}(1, 1, 4)$.
2. The weights are proportional to $1, 1, \frac14$, so they are $\frac49, \frac49, \frac19$, and the estimate is $\frac{4 \cdot 10.2 + 4 \cdot 9.8 + 10.6}{9} = 10.067$.
3. The variance is $\sigma^2(\frac{16}{81} + \frac{16}{81} + \frac{4}{81}) = \frac{4}{9}\sigma^2 = 0.444\sigma^2$. The plain mean has $\frac{1 + 1 + 4}{9}\sigma^2 = 0.667\sigma^2$.
:::

::: solution exr:nlm-one-coefficient
1. $T = \frac{1.5}{0.6} = 2.5$, so $F = 6.25$, with the degrees of freedom 1 and 20.
2. $6.25 > 4.351$, so $H_0$ is rejected. The $p$-value is $0.021$.
3. $s^2 = \frac{40}{20} = 2$, and part 1 of @thm:nlm-f-test gives $\operatorname{RSS}_0 - \operatorname{RSS} = qFs^2 = 12.5$, so $\operatorname{RSS}_0 = 52.5$.
:::

::: solution exr:nlm-cochran-df
1. $n = 30$, and the ranks are 1, 4 and 25.
2. 4 and 25.
3. $4 + 25 = 29 = n - 1$. The two pieces split the subspace orthogonal to $\mathbf{1}$, which has dimension $n - 1$; the total of the two sums of squares is $\sum_{i,j}(Y_{ij} - \bar Y)^2$.
:::

::: solution exr:nlm-mle-bias
1. $E\frac{\operatorname{RSS}}{c} = \frac{m\sigma^2}{c}$ and $\operatorname{Var}\frac{\operatorname{RSS}}{c} = \frac{2m\sigma^4}{c^2}$. The mean squared error is the variance plus the squared bias (@thm:pest-bias-variance).
2. With $u = \frac1c$, minimize $2mu^2 + (mu - 1)^2$. The derivative $4mu + 2m(mu - 1)$ vanishes at $u = \frac{1}{m + 2}$.
3. $m = 7$. The values are $\frac27\sigma^4 = 0.286\sigma^4$ for $c = 7$, $0.222\sigma^4$ for $c = 9$ and $0.230\sigma^4$ for $c = 10$. The maximum likelihood estimator has $c = n = 10$, and it beats the unbiased $s^2$.
:::

::: solution exr:nlm-projection-form
1. $J^2 = 3J$, so $A^2 = I - \frac23J + \frac19J^2 = A$ and $B^2 = \frac19J^2 = B$. The ranks equal the traces, 2 and 1.
2. $\chi^2(2)$ and $\chi^2(1)$ by @thm:nlm-idempotent-chi-squared. $AB = \frac13J - \frac19J^2 = 0$, so they are independent by @prop:nlm-craig.
3. $\mathbf{Z}^{\mathsf T}B\mathbf{Z} = \frac13(Z_1 + Z_2 + Z_3)^2 = 3\bar Z^2$ and $\mathbf{Z}^{\mathsf T}A\mathbf{Z} = \sum_i Z_i^2 - 3\bar Z^2 = \sum_i(Z_i - \bar Z)^2$.
:::

::: solution exr:nlm-noncentral-direct
1. $E\,Y_i^2 = \operatorname{Var}Y_i + (EY_i)^2 = 1 + \mu_i^2$. Add over $i$.
2. $\operatorname{Var}(2\mu_iZ_i + Z_i^2) = 4\mu_i^2 + 2 + 4\mu_i\operatorname{Cov}(Z_i, Z_i^2)$, and $\operatorname{Cov}(Z_i, Z_i^2) = EZ_i^3 = 0$.
3. The $Y_i^2$ are independent, so the variance is $\sum_i(2 + 4\mu_i^2) = 2r + 4\lambda$.
:::

::: solution exr:nlm-two-rss
1. $F = \frac{30/3}{120/34} = 2.833$, with the degrees of freedom 3 and 34.
2. No: $2.833 < 2.883$. The $p$-value is $0.053$.
3. $\operatorname{RSS} = \operatorname{TSS}(1 - R^2)$ and $\operatorname{RSS}_0 = \operatorname{TSS}(1 - R_0^2)$, so $F = \frac{(R^2 - R_0^2)/q}{(1 - R^2)/(n - p)}$.
:::

::: solution exr:nlm-wh-anscombe
1. $\sqrt{2 \cdot 4.2565} = 2.918$.
2. At $x = 9$, $q = \frac1{11}$, and the half-widths are $2.918 \cdot 1.2366 \cdot 0.3015 = 1.088$ for the band and $0.843$ for the pointwise interval. At $x = 14$, $q = \frac1{11} + \frac{25}{110} = 0.318$, and they are $2.035$ and $1.578$.
3. $q(x)$ depends on $(x - \bar x)^2$, and both points are 5 away from $\bar x = 9$.
:::

::: solution exr:nlm-m-positive
$M$ is symmetric, and $\mathbf{u}^{\mathsf T}M\mathbf{u} = (C^{\mathsf T}\mathbf{u})^{\mathsf T}G(C^{\mathsf T}\mathbf{u}) \ge 0$, with equality only if $C^{\mathsf T}\mathbf{u} = \mathbf{0}$. The $q$ rows of $C$ are independent because $C$ has rank $q$, so $C^{\mathsf T}\mathbf{u} = \mathbf{0}$ forces $\mathbf{u} = \mathbf{0}$. Without the rank condition, $M$ is only positive semidefinite.
:::

::: solution exr:nlm-ellipsoid-order
1. In the inner product $\mathbf{v}^{\mathsf T}\Sigma_i^{-1}\mathbf{w}$, Cauchy-Schwarz gives $|\mathbf{a}^{\mathsf T}\mathbf{u}| \le \sqrt{\mathbf{a}^{\mathsf T}\Sigma_i\mathbf{a}}\sqrt{\mathbf{u}^{\mathsf T}\Sigma_i^{-1}\mathbf{u}}$, so $\mathbf{u} \in E_i$ implies the bound. Conversely, take $\mathbf{a} = \Sigma_i^{-1}\mathbf{u}$ and $Q = \mathbf{u}^{\mathsf T}\Sigma_i^{-1}\mathbf{u}$: the bound reads $Q \le \sqrt{kQ}$, so $Q \le k$.
2. If $\mathbf{u} \in E_1$, then $|\mathbf{a}^{\mathsf T}\mathbf{u}| \le \sqrt{k\,\mathbf{a}^{\mathsf T}\Sigma_1\mathbf{a}} \le \sqrt{k\,\mathbf{a}^{\mathsf T}\Sigma_2\mathbf{a}}$ for every $\mathbf{a}$, so $\mathbf{u} \in E_2$.
3. Take $\Sigma_1 = \operatorname{Cov}\hat{\boldsymbol{\beta}}$ and $\Sigma_2 = \operatorname{Cov}\tilde{\boldsymbol{\beta}}$. For $\mathbf{a} = (1, 3)$, $\Sigma_2\mathbf{a} = \Sigma_1\mathbf{a}$, so both ellipses have the same two tangent lines with the normal $\mathbf{a}$, and the same points of contact $\pm\frac{\sqrt k\,\Sigma_1\mathbf{a}}{\sqrt{\mathbf{a}^{\mathsf T}\Sigma_1\mathbf{a}}}$.
:::

::: solution exr:nlm-restricted
1. Set the gradient of $\lVert\mathbf{y} - X\mathbf{b}\rVert^2 + 2\boldsymbol{\mu}^{\mathsf T}C\mathbf{b}$ to zero: $X^{\mathsf T}X\mathbf{b} = X^{\mathsf T}\mathbf{y} - C^{\mathsf T}\boldsymbol{\mu}$, so $\mathbf{b} = \hat{\boldsymbol{\beta}} - GC^{\mathsf T}\boldsymbol{\mu}$. The constraint gives $M\boldsymbol{\mu} = C\hat{\boldsymbol{\beta}}$.
2. $\tilde{\boldsymbol{\beta}} = K\hat{\boldsymbol{\beta}}$ with $K = I - GC^{\mathsf T}M^{-1}C$, so $\operatorname{Cov}\tilde{\boldsymbol{\beta}} = \sigma^2KGK^{\mathsf T}$. Expand and use $CGC^{\mathsf T} = M$: two of the cross terms cancel the last term, and $\sigma^2(G - GC^{\mathsf T}M^{-1}CG)$ is left.
3. $E\tilde{\boldsymbol{\beta}} = K\boldsymbol{\beta} = \boldsymbol{\beta} - GC^{\mathsf T}M^{-1}C\boldsymbol{\beta} = \boldsymbol{\beta}$ when $C\boldsymbol{\beta} = \mathbf{0}$, and the difference of the covariances is $\sigma^2GC^{\mathsf T}M^{-1}CG$, which is positive semidefinite. The theorem compares estimators that are unbiased for every $\boldsymbol{\beta}$, and $\tilde{\boldsymbol{\beta}}$ is unbiased only under $H_0$. In the reduced model, it is the least squares estimator.
:::

::: solution exr:nlm-three-tests
1. For $x > 0$, $x - 1 \ge \log x \ge 1 - \frac1x$. Apply this with $x = \rho$ and multiply by $n$.
2. $\rho = 1 + \frac{qF}{n - p}$ is increasing in $F$, and each statistic is increasing in $\rho$.
3. Each test rejects when $F$ is above a constant, and the exact level fixes the constant to be $F_{q, n-p, \alpha}$. With the common point $\chi^2_{q, \alpha}$, the inequalities of part 1 make $W$ reject most often and $\mathrm{LM}$ least often.
:::

::: solution exr:nlm-independence-converse
1. By @eq:nlm-weighted-sum, the variance is $2\sum_j\lambda_j^2 = 2\operatorname{tr}S^2$.
2. Independence gives $\operatorname{Var}(Q_A + Q_B) = 2\operatorname{tr}A^2 + 2\operatorname{tr}B^2$. Part 1 gives $2\operatorname{tr}(A + B)^2 = 2\operatorname{tr}A^2 + 2\operatorname{tr}B^2 + 4\operatorname{tr}(AB)$. So $\operatorname{tr}(AB) = 0$.
3. $\operatorname{tr}((BA)^{\mathsf T}BA) = \operatorname{tr}(AB^2A) = \operatorname{tr}(ABA) = \operatorname{tr}(A^2B) = \operatorname{tr}(AB)$. The left side is the sum of the squares of the entries of $BA$, so $BA = 0$ and $AB = (BA)^{\mathsf T} = 0$.
:::

::: hint exr:nlm-cochran-1934
Look for the condition on the ranks of the forms that add to the total sum of squares, and compare it with the condition $\sum_i r_i = n$ of @thm:nlm-cochran. For the analysis of covariance, find which forms he adds and how many degrees of freedom each one has.
:::

::: hint exr:nlm-aitken-1936
Find the matrix that weights the residuals in his sum of squares; it plays the part of $V^{-1}$. His proof compares the variance of any unbiased linear combination with that of his estimator, as in part 1 of @thm:nlm-gauss-markov.
:::

::: hint exr:nlm-plackett-1950
For part 1, multiply the right side by $A + \mathbf{x}\mathbf{x}^{\mathsf T}$ and simplify. For part 2, write the new estimate as $(A + \mathbf{x}\mathbf{x}^{\mathsf T})^{-1}(X^{\mathsf T}\mathbf{y} + \mathbf{x}y)$ and use part 1; the vector $\mathbf{k}$ collects the terms.
:::

::: solution exr:nlm-compute
1. The bound is $\frac{1.36}{\sqrt{4000}} = 0.0215$, and the distance should be below it in about 95 percent of the seeds. The test `TestSimulatedFUnderNull` runs the same check with $\sigma = 2$ and the seed 12.
2. Here $\lambda = 5.625$, and the share above $F_{2, 12, 0.05} = 3.885$ should be within about $0.02$ of $0.449$.
3. With $n$ per group, $\lambda = 1.125n$ and the degrees of freedom are 2 and $3n - 3$. The power is $0.891$ for $n = 12$ and $0.917$ for $n = 13$, so 13 per group are needed.
:::
