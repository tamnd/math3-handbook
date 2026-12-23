---
title: The F test of a linear hypothesis
---

Every question of the opening of the chapter has the same form: some linear combinations of the coefficients are zero. This section writes such questions as one hypothesis, finds the exact law of the $F$ statistic with Cochran's theorem, and shows that the $F$ test is the likelihood ratio test.

## Linear hypotheses

::: definition def:nlm-linear-hypothesis (General linear hypothesis)
In the normal linear model, let $C$ be a known $q \times p$ matrix of rank $q$, with $1 \le q \le p$. The hypothesis $H_0 : C\boldsymbol{\beta} = \mathbf{0}$ is a **general linear hypothesis** with $q$ constraints.
:::

::: lean def:nlm-linear-hypothesis
:::

Three cases cover most uses. The hypothesis $\beta_j = 0$ has $q = 1$ and $C = \mathbf{e}_j^{\mathsf T}$. The hypothesis that all coefficients except the intercept are zero has $q = p - 1$. The hypothesis that $k$ group means are equal, $\mu_1 = \mu_2 = \dots = \mu_k$, has $q = k - 1$ constraints $\mu_1 - \mu_i = 0$. A hypothesis $C\boldsymbol{\beta} = \mathbf{d}$ with $\mathbf{d} \ne \mathbf{0}$ reduces to this form: choose $\boldsymbol{\beta}_0$ with $C\boldsymbol{\beta}_0 = \mathbf{d}$ and replace $\mathbf{Y}$ by $\mathbf{Y} - X\boldsymbol{\beta}_0$.

Under $H_0$, the mean $X\boldsymbol{\beta}$ lies in the subspace $L_0 = \{X\mathbf{b} : C\mathbf{b} = \mathbf{0}\}$ of the column space $L$ of $X$. The null space of $C$ has dimension $p - q$, and $X$ is one to one, so $\dim L_0 = p - q$. The reduced model is again a linear model, with a design matrix whose $p - q$ columns span $L_0$. Let $\operatorname{RSS}_0$ be its residual sum of squares, the smallest value of $\lVert\mathbf{y} - X\mathbf{b}\rVert^2$ over the vectors $\mathbf{b}$ with $C\mathbf{b} = \mathbf{0}$.

## The theorem

Write $G = (X^{\mathsf T}X)^{-1}$ and $M = CGC^{\mathsf T}$, a $q \times q$ positive definite matrix (@exr:nlm-m-positive).

::: theorem thm:nlm-f-test (The F test of a linear hypothesis)
In the normal linear model, let $H_0 : C\boldsymbol{\beta} = \mathbf{0}$ be a general linear hypothesis with $q$ constraints.

1. $\operatorname{RSS}_0 - \operatorname{RSS} = (C\hat{\boldsymbol{\beta}})^{\mathsf T}M^{-1}(C\hat{\boldsymbol{\beta}})$.
2. The statistic
$$ F = \frac{(\operatorname{RSS}_0 - \operatorname{RSS})/q}{\operatorname{RSS}/(n - p)} $$ {#eq:nlm-f}
has the law $F(q, n - p, \lambda)$, with the noncentrality $\lambda = \frac{1}{\sigma^2}(C\boldsymbol{\beta})^{\mathsf T}M^{-1}(C\boldsymbol{\beta})$.
3. Under $H_0$, $\lambda = 0$ and $F \sim F(q, n - p)$. The test that rejects $H_0$ when $F > F_{q, n-p, \alpha}$ has the level $\alpha$, and its power is $\mathbb{P}(F(q, n - p, \lambda) > F_{q, n-p, \alpha})$.
:::

::: proof
1. By @eq:nlm-split, $\lVert\mathbf{y} - X\mathbf{b}\rVert^2 = \operatorname{RSS} + (\hat{\boldsymbol{\beta}} - \mathbf{b})^{\mathsf T}G^{-1}(\hat{\boldsymbol{\beta}} - \mathbf{b})$, so we minimize the last term over $C\mathbf{b} = \mathbf{0}$. Let $\tilde{\boldsymbol{\beta}} = \hat{\boldsymbol{\beta}} - GC^{\mathsf T}M^{-1}C\hat{\boldsymbol{\beta}}$. Then $C\tilde{\boldsymbol{\beta}} = C\hat{\boldsymbol{\beta}} - MM^{-1}C\hat{\boldsymbol{\beta}} = \mathbf{0}$. For any $\mathbf{b}$ with $C\mathbf{b} = \mathbf{0}$, write $\hat{\boldsymbol{\beta}} - \mathbf{b} = (\hat{\boldsymbol{\beta}} - \tilde{\boldsymbol{\beta}}) + (\tilde{\boldsymbol{\beta}} - \mathbf{b})$. The cross term is
$$ (\tilde{\boldsymbol{\beta}} - \mathbf{b})^{\mathsf T}G^{-1}GC^{\mathsf T}M^{-1}C\hat{\boldsymbol{\beta}} = \big(C(\tilde{\boldsymbol{\beta}} - \mathbf{b})\big)^{\mathsf T}M^{-1}C\hat{\boldsymbol{\beta}} = 0 , $$
so the minimum is at $\mathbf{b} = \tilde{\boldsymbol{\beta}}$, and its value is $(\hat{\boldsymbol{\beta}} - \tilde{\boldsymbol{\beta}})^{\mathsf T}G^{-1}(\hat{\boldsymbol{\beta}} - \tilde{\boldsymbol{\beta}}) = (C\hat{\boldsymbol{\beta}})^{\mathsf T}M^{-1}CGG^{-1}GC^{\mathsf T}M^{-1}C\hat{\boldsymbol{\beta}} = (C\hat{\boldsymbol{\beta}})^{\mathsf T}M^{-1}C\hat{\boldsymbol{\beta}}$.
2. Let $P_0$ and $H$ be the projection matrices onto $L_0$ and $L$. Then $\operatorname{RSS} = \mathbf{Y}^{\mathsf T}(I - H)\mathbf{Y}$ and $\operatorname{RSS}_0 - \operatorname{RSS} = \mathbf{Y}^{\mathsf T}(H - P_0)\mathbf{Y}$. The split @eq:nlm-three-pieces has the ranks $p - q$, $q$ and $n - p$, which add to $n$. By @eq:nlm-cochran-noncentral the two forms divided by $\sigma^2$ are independent, $\frac{\operatorname{RSS}}{\sigma^2}$ has the law $\chi^2(n - p)$ because $(I - H)X\boldsymbol{\beta} = \mathbf{0}$, and $\frac{\operatorname{RSS}_0 - \operatorname{RSS}}{\sigma^2} \sim \chi^2(q, \lambda)$ with $\lambda = \frac{1}{\sigma^2}\lVert(H - P_0)X\boldsymbol{\beta}\rVert^2$. By @def:nlm-noncentral-chi-squared, $F \sim F(q, n - p, \lambda)$. Finally, $\lVert(H - P_0)X\boldsymbol{\beta}\rVert^2 = \lVert X\boldsymbol{\beta} - P_0X\boldsymbol{\beta}\rVert^2$ is the value of part 1 for the data $\mathbf{y} = X\boldsymbol{\beta}$, which have $\hat{\boldsymbol{\beta}} = \boldsymbol{\beta}$ and $\operatorname{RSS} = 0$. So it equals $(C\boldsymbol{\beta})^{\mathsf T}M^{-1}C\boldsymbol{\beta}$.
3. Under $H_0$, $C\boldsymbol{\beta} = \mathbf{0}$, so $\lambda = 0$. The rest follows from part 2.
:::

::: lean thm:nlm-f-test
:::

Part 1 computes the test from one fit: the numerator measures how far $C\hat{\boldsymbol{\beta}}$ is from $\mathbf{0}$, in the metric of its own covariance $\sigma^2 M$. This form is the Wald statistic. Part 2 gives the same number as a difference of two fits. In the picture of @fig:nlm-opening, the numerator is the squared leg $\lVert\hat{\mathbf{y}} - \hat{\mathbf{y}}_0\rVert^2$ and the denominator comes from the squared residual $\lVert\mathbf{y} - \hat{\mathbf{y}}\rVert^2$.

## Three special cases

::: corollary cor:nlm-t-test (One coefficient)
For $H_0 : \beta_j = 0$, the statistic @eq:nlm-f equals $T_j^2$, where $T_j = \frac{\hat\beta_j}{\operatorname{se}_j}$ is the $t$ statistic of @thm:ols-normal-inference. The $F$ test of $H_0$ and the two-sided $t$ test of $H_0$ reject for the same data.
:::

::: proof
With $C = \mathbf{e}_j^{\mathsf T}$, $M = c_{jj}$, the entry $(j, j)$ of $G$. Part 1 of @thm:nlm-f-test gives $\operatorname{RSS}_0 - \operatorname{RSS} = \frac{\hat\beta_j^2}{c_{jj}}$, so $F = \frac{\hat\beta_j^2}{s^2c_{jj}} = T_j^2$. Since $F_{1, n-p, \alpha} = t_{n-p, \alpha/2}^2$ (@prop:sdist-t-squared-f), the rejection regions agree.
:::

::: lean cor:nlm-t-test
:::

::: corollary cor:nlm-anova-f (The overall F test and the one-way layout)
1. If the first column of $X$ is $\mathbf{1}$, the test of $\beta_2 = \dots = \beta_p = 0$ has $\operatorname{RSS}_0 = \operatorname{TSS}$ and
$$ F = \frac{(\operatorname{TSS} - \operatorname{RSS})/(p - 1)}{\operatorname{RSS}/(n - p)} = \frac{R^2/(p - 1)}{(1 - R^2)/(n - p)} \sim F(p - 1, n - p) \text{ under } H_0 . $$
2. In the one-way layout of @ex:nlm-one-way-cochran, the test of equal group means uses
$$ F = \frac{\sum_i n_i(\bar{Y}_i - \bar{Y})^2/(k - 1)}{\sum_{i,j}(Y_{ij} - \bar{Y}_i)^2/(n - k)} \sim F(k - 1, n - k, \lambda) , \qquad \lambda = \frac{1}{\sigma^2}\sum_i n_i(\mu_i - \bar\mu)^2 . $$
:::

::: proof
1. The reduced model has the single column $\mathbf{1}$, its fit is $\bar y\mathbf{1}$, and its residual sum of squares is $\operatorname{TSS}$. Divide the numerator and the denominator by $\operatorname{TSS}$ and use $R^2 = 1 - \frac{\operatorname{RSS}}{\operatorname{TSS}}$.
2. The reduced model is $L_0 = \operatorname{span}\{\mathbf{1}\}$ and the full model is the span of the group indicators, so $p = k$ and $q = k - 1$. The sums of squares and the noncentrality are those of @ex:nlm-one-way-cochran.
:::

::: lean cor:nlm-anova-f
:::

Part 2 is the [[f-test|F test]] of the analysis of variance in Chapter 11 (@thm:anova-f-null), now with its law under every alternative. @fig:nlm-cochran shows its three pieces.

::: example ex:nlm-hooke (Does the spring obey Hooke's law?)
Hooke's law says that the extension is proportional to the load, so the line passes through the origin: $H_0 : \beta_0 = 0$. The full fit of @ex:nlm-spring-mle has $\operatorname{RSS} = 1.9$. The reduced model $y = \beta_1 x$ has the estimate $\frac{\sum x_iy_i}{\sum x_i^2} = \frac{69}{55}$ and $\operatorname{RSS}_0 = \sum y_i^2 - \frac{69^2}{55} = 90 - 86.564 = 3.436$. With $q = 1$ and $n - p = 3$,
$$ F = \frac{3.436 - 1.9}{1.9/3} = 2.426 , $$
and $\sqrt{2.426} = 1.558 = \frac{1.3}{0.835}$ is the $t$ statistic of the intercept, as @cor:nlm-t-test says. The $p$-value is $\mathbb{P}(F(1, 3) > 2.426) = 0.217$, and $F_{1, 3, 0.05} = 10.13$. The data agree with Hooke's law. The overall test of $\beta_1 = 0$ gives $F = \frac{(10 - 1.9)/1}{1.9/3} = 12.79$, with the $p$-value $0.037$.
:::

## Power

Part 2 of @thm:nlm-f-test gives the power of the test before any data are taken, from the design and a guess of $\boldsymbol{\beta}$ and $\sigma$. The function `FPower` of `linmodel` computes $\mathbb{P}(F(q, m, \lambda) > F_{q, m, \alpha})$ by the Poisson series of @prop:nlm-noncentral-mean.

::: example ex:nlm-power (Planning a comparison of three groups)
A study will compare three treatments with 5 subjects each. The planners expect the group means $0$, $1.5$ and $3$, and an error standard deviation $\sigma = 2$. By @cor:nlm-anova-f, $\lambda = \frac{5(1.5^2 + 0^2 + 1.5^2)}{4} = 5.625$, and the test at the level $0.05$ rejects when $F > F_{2, 12, 0.05} = 3.885$. The power is $\mathbb{P}(F(2, 12, 5.625) > 3.885) = 0.449$. With 10 subjects per group, $\lambda = 11.25$ and the power is $0.817$. With 20, $\lambda = 22.5$ and the power is $0.990$.
:::

A test with the power $0.449$ misses a real difference more often than it finds it. @fig:nlm-f-power shows why: the noncentral law is shifted to the right, but most of it is still below the critical value.

::: figure fig:nlm-f-power {fig=p2-nlm-f-power width=1}
The density of $F(2, 12)$ and of $F(2, 12, 5.625)$ for the design of @ex:nlm-power. The shaded region $F > 3.885$ has the probability $0.05$ under the first law and $0.449$ under the second.
:::

## The F test is the likelihood ratio test

::: proposition prop:nlm-f-lrt (The F test is the likelihood ratio test)
In the normal linear model, the [[likelihood-ratio-test|likelihood ratio]] $\Lambda$ of $H_0 : C\boldsymbol{\beta} = \mathbf{0}$ (@def:hyt-lrt) satisfies
$$ \Lambda = \Big(\frac{\operatorname{RSS}}{\operatorname{RSS}_0}\Big)^{n/2} , \qquad F = \frac{n - p}{q}\big(\Lambda^{-2/n} - 1\big) . $$
So $F$ is a decreasing function of $\Lambda$, and the $F$ test of the level $\alpha$ is the likelihood ratio test of the level $\alpha$.
:::

::: proof
By @prop:nlm-mle, the largest log likelihood of the full model is $-\frac n2(\ln(2\pi\frac{\operatorname{RSS}}{n}) + 1)$. The reduced model is a normal linear model with the design of $L_0$, so its largest log likelihood is the same expression with $\operatorname{RSS}_0$. The difference gives $\ln\Lambda = -\frac n2\ln\frac{\operatorname{RSS}_0}{\operatorname{RSS}}$. Then $\Lambda^{-2/n} = \frac{\operatorname{RSS}_0}{\operatorname{RSS}}$, and $F = \frac{n - p}{q}(\frac{\operatorname{RSS}_0}{\operatorname{RSS}} - 1)$ by @eq:nlm-f.
:::

::: lean prop:nlm-f-lrt
:::

Chapter 6 used [[wilks-theorem|Wilks's theorem]] to give the likelihood ratio test an approximate chi-squared law. In the normal linear model the law is exact. For large $n$, $-2\ln\Lambda = n\ln(1 + \frac{qF}{n - p})$ is close to $qF$, and $qF(q, n - p)$ is close to $\chi^2(q)$, so the two answers agree.

## Computing

The function `FTest` of `linmodel` fits both models with @alg:ols-qr and computes @eq:nlm-f, with the $p$-value from the incomplete beta function.

The function `WaldF` computes the same statistic from one fit by part 1 of the theorem, with a Cholesky factor of $M$ in place of $M^{-1}$. The tests check that the two agree, that $F = T_0^2$ for the spring, and that 4000 simulated values of $F$ under $H_0$ follow $F(2, 12)$ within the Kolmogorov-Smirnov bound.

::: check chk:nlm-f-test
1. A model with $n = 30$ and $p = 5$ has $\operatorname{RSS} = 50$, and the model without the last two columns has $\operatorname{RSS}_0 = 62$. Find $F$ and its degrees of freedom.
2. Why is $\operatorname{RSS}_0 \ge \operatorname{RSS}$ always?
3. In @ex:nlm-power, why does doubling the group sizes double $\lambda$?
:::
