---
title: Inference with normal errors
---

A standard error says how far an estimate tends to be from the truth. To turn it into an interval with a known coverage, we need the law of the estimator, not only its variance. When the errors are normal, the laws are exact for every $n$. This section proves them with the projection theorem of Chapter 2, and builds three kinds of intervals.

## The laws of the estimators

::: theorem thm:ols-normal-inference (Inference in the normal linear model)
Assume the model of @def:ols-linear-model with normal errors, and let $c_{jj}$ be the entry $(j, j)$ of $(X^{\mathsf T}X)^{-1}$. Then

1. $\hat{\boldsymbol{\beta}} \sim \mathcal{N}_p\big(\boldsymbol{\beta}, \sigma^2(X^{\mathsf T}X)^{-1}\big)$;
2. $\frac{(n - p)s^2}{\sigma^2} = \frac{\operatorname{RSS}}{\sigma^2} \sim \chi^2(n - p)$;
3. $\hat{\boldsymbol{\beta}}$ and $s^2$ are independent;
4. for each $j$, $T_j = \frac{\hat\beta_j - \beta_j}{s\sqrt{c_{jj}}} \sim t(n - p)$.
:::

::: proof
Let $\mathbf{Z} = \frac{\boldsymbol{\varepsilon}}{\sigma}$, a standard normal vector of $\mathbb{R}^n$.

1. The estimator $\hat{\boldsymbol{\beta}} = \boldsymbol{\beta} + A\boldsymbol{\varepsilon}$, with $A = (X^{\mathsf T}X)^{-1}X^{\mathsf T}$, is an affine image of a normal vector. By @thm:sdist-mvn-affine it is normal, with the mean and the covariance of @thm:ols-moments.
2. The hat matrix is the projection matrix onto $C(X)$, a subspace of dimension $p$, with $1 \le p < n$. By the proof of @prop:ols-rss-expectation, $\frac{\operatorname{RSS}}{\sigma^2} = \lVert (I - H)\mathbf{Z} \rVert^2$. By @thm:sdist-projection-chi-squared with $P = H$, this has the law $\chi^2(n - p)$.
3. Since $X^{\mathsf T}H = X^{\mathsf T}$, we have $A = AH$, so $\hat{\boldsymbol{\beta}} - \boldsymbol{\beta} = \sigma A H\mathbf{Z}$ is a function of $H\mathbf{Z}$. Also $s^2$ is a function of $(I - H)\mathbf{Z}$. The same theorem says that $H\mathbf{Z}$ and $(I - H)\mathbf{Z}$ are independent, so functions of them are independent.
4. By part 1, $U = \frac{\hat\beta_j - \beta_j}{\sigma\sqrt{c_{jj}}} \sim \mathcal{N}(0, 1)$. Let $V = \frac{(n - p)s^2}{\sigma^2}$. Then $T_j = \frac{U}{\sqrt{V/(n - p)}}$, with $U$ and $V$ independent by part 3, and $V \sim \chi^2(n - p)$ by part 2. This is the $t$ law of @def:sdist-t.
:::

Part 4 is the regression form of the studentized mean of a normal sample (@cor:sdist-t-normal-sample). The unknown $\sigma$ cancels, and the price is the heavier tails of $t(n - p)$ compared with the normal law. The degrees of freedom $n - p$ come from the dimension of the space of the residuals.

## Intervals and tests for a coefficient

Let $t_{k, \alpha/2}$ be the point with $P(T > t_{k, \alpha/2}) = \frac\alpha2$ for $T \sim t(k)$. Part 4 gives $P\big(|T_j| \le t_{n-p, \alpha/2}\big) = 1 - \alpha$, and solving for $\beta_j$ gives the [[confidence-interval|confidence interval]]
$$ \hat\beta_j \pm t_{n-p, \alpha/2} \, \operatorname{se}_j , \qquad \operatorname{se}_j = s\sqrt{c_{jj}} , $$ {#eq:ols-coef-interval}
which covers $\beta_j$ with the probability $1 - \alpha$.

To ask whether the regressor $j$ has any effect, given the others, we test the hypothesis $\beta_j = 0$. Under this hypothesis, $t_j = \frac{\hat\beta_j}{\operatorname{se}_j}$ is an observed value of $t(n - p)$. A value of $|t_j|$ above $t_{n-p, \alpha/2}$ is evidence against the hypothesis at the level $\alpha$. The probability $2P(T > |t_j|)$, for $T \sim t(n - p)$, measures the same evidence on a continuous scale, and regression programs print it next to $t_j$. The hypothesis is rejected at the level $\alpha$ exactly when 0 lies outside the interval @eq:ols-coef-interval. Chapters 5 and 6 treat intervals and tests in general.

::: example ex:ols-spring-interval (Is the spring linear through the origin?)
For the spring, $n - p = 3$ and $t_{3, 0.025} = 3.182$. With the standard errors of @ex:ols-spring-se, the 95% interval for the slope is $0.9 \pm 3.182 \cdot 0.252 = [0.10, 1.70]$, and for the intercept it is $1.3 \pm 3.182 \cdot 0.835 = [-1.36, 3.96]$. The interval for the intercept contains 0, so these five readings agree with Hooke's law. They are too few to measure the slope well: the interval for it is wide. The statistic for the slope is $t = \frac{0.9}{0.252} = 3.58$.
:::

## The mean response and a new response

At a new row $\mathbf{x}_0$, the model gives the mean response $\mu_0 = \mathbf{x}_0^{\mathsf T}\boldsymbol{\beta}$, and a new observation $Y_0 = \mu_0 + \varepsilon_0$. Both are estimated by $\hat y_0 = \mathbf{x}_0^{\mathsf T}\hat{\boldsymbol{\beta}}$, but the second needs a wider interval. Write $q_0 = \mathbf{x}_0^{\mathsf T}(X^{\mathsf T}X)^{-1}\mathbf{x}_0$.

::: proposition prop:ols-mean-response (An interval for the mean response)
In the model with normal errors, $\hat y_0 \sim \mathcal{N}(\mu_0, \sigma^2 q_0)$, and
$$ \frac{\hat y_0 - \mu_0}{s\sqrt{q_0}} \sim t(n - p) . $$
So $\hat y_0 \pm t_{n-p, \alpha/2} \, s\sqrt{q_0}$ covers $\mu_0$ with the probability $1 - \alpha$.
:::

::: proof
The number $\hat y_0 = \mathbf{x}_0^{\mathsf T}\hat{\boldsymbol{\beta}}$ is a linear function of a normal vector, with the mean $\mathbf{x}_0^{\mathsf T}\boldsymbol{\beta}$ and the variance $\sigma^2\mathbf{x}_0^{\mathsf T}(X^{\mathsf T}X)^{-1}\mathbf{x}_0$, by @thm:sdist-mvn-affine. It is independent of $s^2$, and the argument of part 4 of @thm:ols-normal-inference applies.
:::

::: proposition prop:ols-prediction-interval (An interval for a new response)
Let $Y_0 = \mathbf{x}_0^{\mathsf T}\boldsymbol{\beta} + \varepsilon_0$, where $\varepsilon_0 \sim \mathcal{N}(0, \sigma^2)$ is independent of $\boldsymbol{\varepsilon}$. Then
$$ \frac{Y_0 - \hat y_0}{s\sqrt{1 + q_0}} \sim t(n - p) , $$
and $\hat y_0 \pm t_{n-p, \alpha/2} \, s\sqrt{1 + q_0}$ covers $Y_0$ with the probability $1 - \alpha$.
:::

::: proof
The difference $Y_0 - \hat y_0 = \varepsilon_0 - (\hat y_0 - \mu_0)$ is a sum of two independent normal variables with mean 0, so it is normal with the variance $\sigma^2 + \sigma^2 q_0$. It is independent of $s^2$, because $\varepsilon_0$ and $\hat{\boldsymbol{\beta}}$ both are. Divide by $\sigma\sqrt{1 + q_0}$ and argue as before.
:::

The interval for a new response is called a prediction interval. Its extra term 1 is the variance of the new error. As $n$ grows, $q_0$ tends to 0, so the interval for the mean shrinks to a point, but the prediction interval stays at least as wide as $\pm t_{n-p, \alpha/2} s$. For a line, $q_0 = \frac1n + \frac{(x_0 - \bar x)^2}{S_{xx}}$, by @prop:ols-simple-formulas: both intervals are narrowest at $\bar x$.

::: example ex:ols-anscombe-bands (Bands for Anscombe's first data set)
The first data set of Anscombe has $n = 11$, $\bar x = 9$, $S_{xx} = 110$, the line $\hat y = 3.0001 + 0.5001x$ and $s = 1.2366$. At $x_0 = 10$, $\hat y_0 = 8.001$ and $q_0 = \frac{1}{11} + \frac{1}{110} = 0.1$. With $t_{9, 0.025} = 2.262$, the 95% interval for the mean response is $8.001 \pm 2.262 \cdot 1.2366\sqrt{0.1} = 8.001 \pm 0.885$, and the prediction interval is $8.001 \pm 2.262 \cdot 1.2366\sqrt{1.1} = 8.001 \pm 2.934$. The slope has the standard error $0.118$ and the interval $[0.233, 0.767]$.
:::

@fig:ols-bands draws the two intervals for every $x_0$. The inner band is about the line, and the outer band is about the points.

::: figure fig:ols-bands {fig=p2-ols-bands width=1}
Anscombe's first data set with the least squares line, the 95% band for the mean response (inner) and the 95% band for a new response (outer). Both bands are narrowest at $\bar x = 9$. All eleven points lie inside the outer band.
:::

::: pitfall pit:ols-extrapolation (Intervals do not protect against a wrong model)
The intervals assume that the model holds at $\mathbf{x}_0$. Far outside the range of the data, the true mean may not be a line at all, and no formula can show this. The formula for $q_0$ widens the bands as $x_0$ moves away from $\bar x$, but this measures only the noise in $\hat{\boldsymbol{\beta}}$, not the error of the model.
:::

::: pitfall pit:ols-normality (Prediction intervals need normal errors)
For large $n$, the central limit theorem makes $\hat{\boldsymbol{\beta}}$ close to normal even when the errors are not, and the intervals @eq:ols-coef-interval stay close to right. The prediction interval has no such protection, since it contains the single error $\varepsilon_0$. With skewed errors, its two tails have the wrong probabilities for every $n$.
:::

::: check chk:ols-inference
1. A regression with $n = 25$ and $p = 3$ gives $\hat\beta_2 = 1.8$ and $\operatorname{se}_2 = 0.6$. Find $t_2$ and the number of degrees of freedom.
2. Why is the prediction interval always wider than the interval for the mean response?
3. In @thm:ols-normal-inference, which part needs $p < n$?
:::
