---
title: The optimism of the training error
---

The training error is too small because each fitted value has seen its own response. This section measures by how much, and turns the answer into a correction: Mallows's Cp.

## In-sample error and optimism

Keep the design $x_1, \dots, x_n$ fixed, and let $y_i = f(x_i) + \varepsilon_i$, where the $\varepsilon_i$ are uncorrelated with the mean 0 and the variance $\sigma^2$. Let $y^0$ be a second response vector at the same points, independent of $y$ and with the same law. The fit uses $y$ and gives the fitted values $\hat y_i = \hat f(x_i)$.

::: definition def:msel-optimism (Optimism)
The in-sample error of the fit is
$$ \operatorname{Err}_{\text{in}} = \frac{1}{n} \sum_{i=1}^n E\big[(y^0_i - \hat y_i)^2 \mid y\big] . $$
The **optimism of the training error** is $\operatorname{op} = \operatorname{Err}_{\text{in}} - \overline{\operatorname{err}}$, and its mean $\omega = E\,\operatorname{op}$ over $y$ is the expected optimism.
:::

::: lean def:msel-optimism
:::

The in-sample error asks for new responses at the old points, not for new points. It is the right target for a fixed design, and a good guide for the choice of a model in general.

::: theorem thm:msel-optimism (The optimism is a covariance)
If each $\hat y_i$ has a finite second moment, then
$$ \omega = \frac{2}{n} \sum_{i=1}^n \operatorname{Cov}(\hat y_i, y_i) . $$ {#eq:msel-optimism}
:::

::: proof
Put $f_i = f(x_i)$. Since $y^0_i - f_i$ has the mean 0 and is independent of $\hat y_i$,
$$ E(y^0_i - \hat y_i)^2 = E(y^0_i - f_i)^2 + E(f_i - \hat y_i)^2 = \sigma^2 + E(f_i - \hat y_i)^2 . $$
For the old response, $y_i - \hat y_i = \varepsilon_i + (f_i - \hat y_i)$, so
$$ E(y_i - \hat y_i)^2 = \sigma^2 + E(f_i - \hat y_i)^2 - 2 E(\varepsilon_i \hat y_i) . $$
As $E\varepsilon_i = 0$, $E(\varepsilon_i \hat y_i) = \operatorname{Cov}(\varepsilon_i, \hat y_i) = \operatorname{Cov}(y_i, \hat y_i)$. Subtract the second equation from the first, add over $i$ and divide by $n$.
:::

::: lean thm:msel-optimism
:::

The harder a fit follows $y_i$, the larger the covariance of $\hat y_i$ with $y_i$, and the larger the optimism. A fit that ignores $y$ has $\omega = 0$.

## Linear smoothers and degrees of freedom

For a linear smoother at the design points, $\hat y = S y$, where the $n \times n$ matrix $S$ depends on the design but not on $y$. The hat matrix of least squares is one, and the matrix $H_\lambda$ of ridge regression is another.

::: proposition prop:msel-smoother-optimism (Optimism of a linear smoother)
If $\hat y = S y$ with a fixed matrix $S$, then $\omega = 2\sigma^2 \operatorname{tr}(S)/n$.
:::

::: proof
The covariance of $y$ is $\sigma^2 I$, so $\operatorname{Cov}(\hat y_i, y_i) = \sum_j S_{ij} \operatorname{Cov}(y_j, y_i) = \sigma^2 S_{ii}$. Add over $i$ and use @thm:msel-optimism.
:::

::: lean prop:msel-smoother-optimism
:::

So the trace of $S$ counts how many parameters a linear fit spends. For least squares with $p$ columns it is $p$. For ridge regression it is the effective degrees of freedom of @def:rgl-effective-df. @eq:msel-optimism extends the count to any fit, as $\operatorname{df} = \sum_i \operatorname{Cov}(\hat y_i, y_i)/\sigma^2$.

## Mallows's Cp

::: definition def:msel-cp (Mallows's Cp)
Let $\hat y = Sy$ be a linear smoother, and let $\hat\sigma^2$ estimate $\sigma^2$. **Mallows's Cp** is
$$ C_p = \overline{\operatorname{err}} + \frac{2\hat\sigma^2}{n} \operatorname{tr} S . $$ {#eq:msel-cp}
:::

::: lean def:msel-cp
:::

Mallows wrote the criterion as $\operatorname{RSS}/\hat\sigma^2 - n + 2p$ with $p = \operatorname{tr} S$. This equals $n/\hat\sigma^2$ times the Cp above, minus $n$, so both forms choose the same model.

::: theorem thm:msel-cp-unbiased (Cp is unbiased)
If $\hat y = Sy$ with a fixed matrix $S$ and $E\hat\sigma^2 = \sigma^2$, then $E\,C_p = E\,\operatorname{Err}_{\text{in}}$.
:::

::: proof
By the definition of the optimism, $E\,\operatorname{Err}_{\text{in}} = E\,\overline{\operatorname{err}} + \omega$. By @prop:msel-smoother-optimism, $\omega = 2\sigma^2 \operatorname{tr}(S)/n = E\big[2\hat\sigma^2 \operatorname{tr}(S)/n\big]$, since $\operatorname{tr} S$ is a fixed number.
:::

::: lean thm:msel-cp-unbiased
:::

The theorem asks only for the mean of $\hat\sigma^2$. In a linear model that holds for the largest model under study, $\hat\sigma^2 = \operatorname{RSS}/(n - p)$ of that model has the mean $\sigma^2$, and we use it for all the smaller models.

We check the theorem on the simulated design of @sec:msel-bias-variance with the polynomial of degree 5 and the known $\sigma^2 = 0.25$. From the seed 5 we draw 2000 pairs of response vectors $y$ and $y^0$. Over the pairs, the mean of $C_p$ is 0.279 and the mean error on $y^0$ is 0.281. The standard error of the mean difference is 0.0017, so the two agree within the simulation error. The test `TestCpSimulation` checks this.

## Ridge regression of the wines

Chapter 4 fitted ridge regression to the 1199 training wines, [[standardized-data|standardized]] as in @def:dmx-standardized of Chapter 1, and measured it on the 400 test wines. The intercept $\bar y$ is a fitted parameter too, so the trace of the smoother is $1 + \operatorname{df}(\lambda)$. With $\hat\sigma^2 = 0.416$ from least squares with the eleven measurements, @fig:msel-optimism follows the three errors along the weights $\lambda = 10^{k/20}$, $k = -40, \dots, 120$.

::: figure fig:msel-optimism {fig=c5-msel-optimism width=0.85}
Ridge regression of the 1199 training wines: the training error, the test error on the 400 test wines and Mallows's Cp against the effective degrees of freedom. The training error falls all the way to least squares. Cp stays close to the test error and is least at $\operatorname{df} = 10.2$.
:::

At $\lambda = 10^6$ the fit is almost $\bar y$: the training error is 0.656 and the test error 0.634. At $\lambda = 10^{-2}$ the fit is almost least squares, with the test error 0.436, which is 0.024 above the training error. This gap is extra-sample, because the test wines are new points. The value $2\hat\sigma^2 \cdot 12/1199 = 0.008$ is the in-sample optimism, for new responses at the same rows, so the two numbers measure different things.

Cp is least at $\lambda = 35.5$ with $\operatorname{df} = 10.2$. There it is 0.420, the training error is 0.412 and the test error 0.433. This is the choice of @sec:rgl-choose. The count of the intercept adds the constant $2\hat\sigma^2/n$ to Cp, so it does not move the least point. The least test error on the path, 0.430 at $\operatorname{df} = 8.07$, is out of reach of any honest rule, because it uses the test set.

::: check chk:msel-optimism
1. A fit sets $\hat y = y$. What are its training error, its trace and its optimism?
2. Why does @thm:msel-cp-unbiased fail for the lasso with the number of nonzero coefficients in place of $\operatorname{tr} S$, at least for the proof given here?
3. Cp of two models differs by 0.001 with $n = 1199$ and $\hat\sigma^2 = 0.416$. Would you prefer the model with the smaller Cp?
:::
