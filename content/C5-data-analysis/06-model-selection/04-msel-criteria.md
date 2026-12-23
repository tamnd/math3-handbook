---
title: AIC and BIC
---

Cp needs a linear smoother and the squared loss. For a model fitted by maximum likelihood, the log-likelihood takes the place of the training error, and the number of parameters takes the place of the trace. Two penalties give two criteria with different aims.

## Two criteria

Let a model with $p$ free parameters have the maximum likelihood estimate $\hat\theta$ on $n$ observations, and let $\ell(\hat\theta)$ be the log-likelihood at it.

::: definition def:msel-aic (AIC)
The **Akaike information criterion** of the model is
$$ \operatorname{AIC} = -2\ell(\hat\theta) + 2p . $$
:::

::: lean def:msel-aic
:::

::: definition def:msel-bic (BIC)
The **Bayesian information criterion** of the model is
$$ \operatorname{BIC} = -2\ell(\hat\theta) + p \log n . $$
:::

::: lean def:msel-bic
:::

Among several models, each criterion chooses the model with the least value. For $n \ge 8$ we have $\log n > 2$, so BIC punishes each parameter harder than AIC and chooses smaller models.

For the normal linear model with $q$ coefficients and an unknown variance, $p = q + 1$, and at the maximum
$$ -2\ell(\hat\theta) = n \log \frac{2\pi \operatorname{RSS}}{n} + n . $$ {#eq:msel-gauss-loglik}
If $\sigma^2$ were known, $-2\ell$ would be $\operatorname{RSS}/\sigma^2$ plus a constant, and AIC would be $n/\sigma^2$ times $C_p$ plus a constant. So AIC and Cp are the same correction in two settings.

## What AIC estimates

Let the data $Y_1, \dots, Y_n$ be independent with the density $g$, and let the model be the family $f_\theta$. A good model makes the Kullback-Leibler divergence $D(g \,\|\, f_{\hat\theta})$ of @def:mle-kl small. Up to a term that does not depend on the model, $2n D(g \,\|\, f_{\hat\theta})$ equals
$$ T(\hat\theta) = -2 n \, E_{Z}\big[\log f_{\hat\theta}(Z)\big] , $$
where $Z$ is a new draw from $g$, independent of the data. The value $-2\ell(\hat\theta)$ estimates $T(\hat\theta)$ with the same data that chose $\hat\theta$, so it is too small, as the training error was.

::: theorem thm:msel-aic (AIC estimates the expected divergence) {lean="none: Mathlib has no asymptotic normality of maximum likelihood estimators and no convergence in law of the likelihood ratio, which the expansion of AIC needs"}
Let $g = f_{\theta_0}$ for an interior point $\theta_0$ of a $p$-dimensional parameter set, and let the conditions of the several-parameter form of @thm:mle-asymptotic-normal in @sec:mle-asymptotic hold. Assume also that $2\ell(\hat\theta) - 2\ell(\theta_0)$ and $T(\hat\theta) - T(\theta_0)$ have finite means, and that these means converge to the means of their limit laws. Then
$$ E\,T(\hat\theta) - E\big[-2\ell(\hat\theta)\big] \to 2p \qquad (n \to \infty) . $$
:::

We give a sketch, and @exr:msel-aic asks for the details. Let $I$ be the Fisher information of one observation (@def:mle-fisher-information). A Taylor expansion of $\ell$ about $\hat\theta$ gives $-2\ell(\theta_0) \approx -2\ell(\hat\theta) + n(\hat\theta - \theta_0)^{\mathsf T} I (\hat\theta - \theta_0)$. A Taylor expansion of $T$ about $\theta_0$, where $T$ is least, gives $T(\hat\theta) \approx T(\theta_0) + n(\hat\theta - \theta_0)^{\mathsf T} I (\hat\theta - \theta_0)$. By the several-parameter form of @thm:mle-asymptotic-normal the quadratic form tends in law to $\chi^2_p$, with the mean $p$, so both differences have this limit law. And $E[-2\ell(\theta_0)] = T(\theta_0)$. By the assumption on the means each difference contributes $p$, and the two give $2p$.

Convergence in law does not control means, so the assumption is necessary. For Bernoulli data, $\hat\theta = 0$ has the probability $(1 - \theta_0)^n > 0$, and then $T(\hat\theta)$ and its mean are infinite.

## What BIC approximates

In a Bayesian view each model $M$ has a prior $\pi$ on its parameters, and the marginal likelihood $m(y) = \int L(\theta)\pi(\theta)\,d\theta$ measures how well the model predicted the data. The Laplace approximation of the integral about $\hat\theta$ gives
$$ -2 \log m(y) = -2\ell(\hat\theta) + p \log n + O(1) . $$
So BIC is minus twice the log marginal likelihood up to a bounded term, and with equal prior weights the model with the least BIC has about the largest posterior probability.

::: theorem thm:msel-bic-consistent (BIC finds the true model) {lean="none: Mathlib has no asymptotics of the likelihood ratio of nested models, the Wilks theorem on which the limits for BIC and AIC rest"}
Let $M_1 \subset M_2 \subset \cdots \subset M_K$ be nested models with $p_1 < \cdots < p_K$ parameters, each satisfying the conditions of the several-parameter form of @thm:mle-asymptotic-normal. Let the data be independent draws from a law in $M_{d}$ but not in $M_{d-1}$. Then the probability that BIC chooses $M_d$ tends to 1 as $n \to \infty$. If $d < K$, the probability that AIC chooses a model larger than $M_d$ tends to a positive limit.
:::

Hastie, Tibshirani and Friedman state the BIC half [@hastie2009]. For a smaller model, $-2\ell$ grows by a multiple of $n$, and both penalties are too small to offset that. For a larger model, $-2\ell$ falls by a term with the limit law $\chi^2$, which is bounded in probability, while the extra penalty of BIC grows like $\log n$. The extra penalty of AIC stays fixed. For one extra parameter AIC prefers the larger model when $\chi^2_1 > 2$, which has the probability 0.157.

AIC and BIC answer different questions. BIC looks for the true model in the list. AIC looks for the model that predicts best, and a slightly too large model often predicts well.

## Both criteria on the cars

We fit the polynomials of degree $d = 1, \dots, 10$ to all 392 cars, with $p = d + 2$ parameters: the $d + 1$ coefficients and the variance.

::: algorithm alg:msel-criteria (AIC and BIC of polynomial fits)
Input: the data $(x_i, y_i)$, $i = 1, \dots, n$, and the largest degree $D$.
1. for $d = 1, \dots, D$:
2. | fit the polynomial of degree $d$ by least squares, and compute its RSS
3. | $m \leftarrow n \log(2\pi \operatorname{RSS}/n) + n$ and $p \leftarrow d + 2$
4. | $\operatorname{AIC}_d \leftarrow m + 2p$ and $\operatorname{BIC}_d \leftarrow m + p \log n$
5. return the degrees with the least $\operatorname{AIC}_d$ and the least $\operatorname{BIC}_d$
:::

The function `Criteria` of `examples/C5/selection/selection.go` does lines 3 and 4. @fig:msel-criteria shows the result.

::: figure fig:msel-criteria {fig=c5-msel-criteria width=0.85}
AIC and BIC of the polynomial fits of degree 1 to 10 to all 392 cars. Both fall steeply from degree 1 to degree 2. BIC is least at degree 2 and then rises. AIC has a flat valley and is least at degree 7.
:::

The RSS falls from 9385.9 at degree 1 to 7442.0 at degree 2, then slowly to 7086.6 at degree 7. BIC is least at degree 2, 2290.2. AIC is least at degree 7, 2265.2, against 2274.4 at degree 2. So the drop of RSS by 4.8 percent from degree 2 to degree 7 is worth five more parameters for AIC but not for BIC. The test set of @sec:msel-opening also chose degree 2, but it measured fits on 50 cars, where the variance of a large model costs much more.

::: check chk:msel-criteria
1. Two nested normal linear models on $n = 100$ rows differ by one coefficient. By how much must $-2\ell$ fall for AIC to prefer the larger one? For BIC?
2. Why does @eq:msel-gauss-loglik make the criteria depend on the RSS only through $\log \operatorname{RSS}$?
3. Can the AIC of a model on the cars be compared with the AIC of a model for $\log \text{mpg}$?
:::
