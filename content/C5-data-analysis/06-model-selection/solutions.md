---
title: Solutions
---

## Check yourself

::: answer chk:msel-opening
1. Larger. The mean is the fit of degree 0, and its columns are among the columns of the line, so the line has at most its training error.
2. The least squares fit of degree 11 is also a polynomial of degree at most 12. The fit of degree 12 minimizes the RSS over a set that contains it.
3. No. On the 332 test cars with at most 200 horsepower, degree 2 has the test error 19.6 and degree 12 has 1786. The curve of degree 12 also swings between the training cars.
:::

::: answer chk:msel-bias-variance
1. The bias is $-f(x_0)$ and the variance is 0.
2. $\sigma^2 p / n$, since the variance at $x_i$ is $\sigma^2 \lVert s(x_i) \rVert^2$. Here $s(x_i)$ is row $i$ of the hat matrix $H$, and $\sum_i \lVert s(x_i) \rVert^2 = \operatorname{tr}(H^{\mathsf T} H) = \operatorname{tr} H = p$.
3. For $k = n$ the set $N_n(x_0)$ holds all rows, so the fit is $\bar y$ at every point, which is least squares on the constant column.
:::

::: answer chk:msel-optimism
1. The training error is 0, $S = I$ has the trace $n$, and the optimism is $2\sigma^2$: the in-sample error is $E(y^0_i - y_i)^2 = 2\sigma^2$.
2. The set of nonzero coefficients depends on $y$, so the lasso is not $Sy$ with a fixed $S$. Thus @prop:msel-smoother-optimism does not apply. @exr:msel-stein shows that for $X = I$ the count is still right in the mean.
3. Not for that reason only. One unit of $\operatorname{tr} S$ adds $2\hat\sigma^2/n = 0.00069$ to $C_p$, and the noise of $C_p$ between two similar models is larger than 0.001.
:::

::: answer chk:msel-criteria
1. For AIC, $-2\ell$ must fall by more than 2. For BIC, by more than $\log 100 = 4.61$.
2. Every other term of @eq:msel-gauss-loglik is the same for all models on the same rows. So a model wins by its RSS only through $n \log \operatorname{RSS}$, and a ratio of RSS values matters, not their difference.
3. No. The densities of $\log \text{mpg}$ and of mpg differ by the Jacobian $1/\text{mpg}$, so the two log-likelihoods are on different scales. Add $2\sum_i \log y_i$ to the AIC of the model for $\log \text{mpg}$ before comparing.
:::

::: answer chk:msel-cv
1. $9 \cdot 100 = 900$ rows.
2. $\operatorname{tr}(H)/n = p/n$.
3. The means and scales use the measurements of every row in the standardization. If the held-out rows take part, the fit of a fold depends on them, a mild form of @pit:msel-select-outside.
:::

::: answer chk:msel-pitfalls
1. The 120 held-out wines of the first fold.
2. Inside each fold, the selected features are noise for the held-out rows, whatever $m$ is. The labels of the held-out rows are independent of everything the rule saw.
3. Each outer fold runs $10 \cdot 20 = 200$ fits and one refit, so $5 \cdot 201 = 1005$ fits. The choice of the final model on all rows needs 201 more.
:::

::: answer chk:msel-bootstrap
1. About $50(1 - 0.364) = 31.8$ distinct cars.
2. In the plain estimate, a row in the sample is its own nearest neighbour, so its loss is 0, and about 63 percent of the rows score 0. In $\widehat{\operatorname{Err}}^{(1)}$ every row is predicted from samples that miss it, so it never predicts itself.
3. No. The training error is 0, so $\widehat{\operatorname{Err}}^{(.632)} = 0.632\,\widehat{\operatorname{Err}}^{(1)}$, while an honest estimate for this fit is near $\widehat{\operatorname{Err}}^{(1)}$ or larger. The .632 estimator is too small when the fit overfits strongly.
:::

## Exercises

::: solution exr:msel-mean-model
The training error is $\frac1n\sum_i (y_i - \bar y)^2 = \frac{n-1}{n} s^2$. For a new $Y^0$ independent of the data, $Y^0 - \bar y$ has the mean 0 and the variance $\tau^2 + \tau^2/n$. So the expected test error is $\tau^2(1 + 1/n)$, and the expected training error is $\tau^2 (n-1)/n$.
:::

::: solution exr:msel-df-ls
$\operatorname{tr} H = \operatorname{tr}\big((X^{\mathsf T} X)^{-1} X^{\mathsf T} X\big) = \operatorname{tr} I_p = p$, by $\operatorname{tr}(AB) = \operatorname{tr}(BA)$. The optimism is $2 \cdot 20 \cdot 3 / 50 = 2.4$.
:::

::: solution exr:msel-left-out
Each of the $n$ draws misses the row with the probability $1 - 1/n$, so the row is left out with the probability $(1 - 1/n)^n$. For $n = 50$ this is 0.364, and a sample leaves out about $50 \cdot 0.364 = 18.2$ cars.
:::

::: solution exr:msel-bias-variance-random
Condition on $X^0 = x$. Then @thm:msel-bias-variance applies with $x_0 = x$, since $X^0$ is independent of the training data and of $\varepsilon^0$. The conditional error is $\sigma^2 + b(x)^2 + v(x)$. Take the mean over $X^0$. With $X^0$ uniform on the 201 points, the mean is the average over the points.
:::

::: solution exr:msel-knn-weights
The fit is linear with $s_j = w_j$ on $N_k(x_0)$, so its variance is $\sigma^2 \sum_j w_j^2$ by @eq:msel-smoother-bv. By the Cauchy-Schwarz inequality, $1 = (\sum_j w_j)^2 \le k \sum_j w_j^2$, with equality exactly when all $w_j$ are equal. So the least variance is $\sigma^2/k$.
:::

::: solution exr:msel-correlated
Now $\operatorname{Cov}(\hat y_i, y_i) = \sum_j S_{ij} \Sigma_{ji} = (S\Sigma)_{ii}$. The proof of @thm:msel-optimism used only $E\varepsilon_i = 0$ and the independence of $y^0$ from $y$, and it holds with $\operatorname{Var}\varepsilon_i = \Sigma_{ii}$ in place of $\sigma^2$. So $\omega = 2\operatorname{tr}(S\Sigma)/n$. If two rows share their noise, $\Sigma_{ij} = \sigma^2$ for that pair, and the optimism grows by $2\sigma^2 (S_{ij} + S_{ji})/n$. A fit that predicts one row from its twin looks better on the training data than it is.
:::

::: solution exr:msel-distinct-once
1. The number of draws that take the row has the binomial law with $n$ trials and the probability $1/n$. So it is 1 with the probability $n \cdot \frac1n (1 - 1/n)^{n-1} = (1 - 1/n)^{n-1}$. This is $(1 - 1/n)^n / (1 - 1/n) \to e^{-1}$.
2. The geometric mean of the $n + 1$ numbers is $(1 - 1/n)^{n/(n+1)}$, and their arithmetic mean is $\frac{1 + n - 1}{n + 1} = \frac{n}{n+1} = 1 - \frac{1}{n+1}$. So $(1 - 1/n)^{n/(n+1)} \le 1 - 1/(n+1)$, and raising to the power $n + 1$ gives $(1 - 1/n)^n \le (1 - 1/(n+1))^{n+1}$.
:::

::: solution exr:msel-gcv-ls
For least squares $S = H$ and $\operatorname{tr} H = p$, so $\operatorname{GCV} = \frac{\operatorname{RSS}/n}{(1 - p/n)^2}$. For small $p/n$, $(1 - p/n)^{-2} \approx 1 + 2p/n$, and $\operatorname{GCV} \approx \frac{\operatorname{RSS}}{n} + \frac{2p}{n} \cdot \frac{\operatorname{RSS}}{n}$. This is $C_p$ with $\hat\sigma^2 = \operatorname{RSS}/n$.
:::

::: solution exr:msel-knn-shortcut
The row $x_i$ is one of the $k$ points in $N_k(x_i)$, with the weight $1/k$, so $S_{ii} = 1/k$. Then $\hat y_i = y_i/k + \frac{k-1}{k} m_i$, and
$$ \frac{y_i - \hat y_i}{1 - 1/k} = \frac{\frac{k-1}{k}(y_i - m_i)}{\frac{k-1}{k}} = y_i - m_i . $$
The leave-one-out fit of $k$-nearest neighbours at $x_i$ uses the $k$ nearest other points, so it differs.
:::

::: solution exr:msel-lean
The identity is a polynomial identity in three real variables, so `ring` proves it. The proof passed with the Mathlib of the handbook.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

example (y c m : ℝ) :
    (y - c) ^ 2 = (y - m) ^ 2 + 2 * (y - m) * (m - c) + (m - c) ^ 2 := by
  ring
```
:::

::: solution exr:msel-ridge-cv
The test `TestRidgeCV` computes the three curves. 10-fold cross-validation chooses $\lambda = 39.8$, with $\operatorname{df}(\lambda) = 10.12$ and the error 0.4225. Leave-one-out chooses $\lambda = 44.7$, with $\operatorname{df}(\lambda) = 10.03$ and the error 0.4215. GCV chooses $\lambda = 35.5$, with $\operatorname{df}(\lambda) = 10.20$ and the error 0.4199, the same weight as $C_p$ in @sec:msel-optimism. All three choices have the test error 0.433. Leave-one-out and GCV use the scaling of all 1199 wines, which uses only the measurements, and the 10-fold choice is the same under both scalings. With 1199 rows the three estimates are close, and they choose almost the same fit.
:::

::: solution exr:msel-cars-folds
The seeds 1 to 6 and 8 to 10 choose degree 2. The seed 7 chooses degree 1. With five cars per fold, a single car with a large residual can move a fold error enough to change the choice between two close degrees. The test `TestCarsCV` checks the ten choices.
:::

::: solution exr:msel-stein
1. Write $\varphi$ for the normal density with the variance $\sigma^2$. For fixed other coordinates, $\operatorname{Cov}(g_i, y_i) = E[g_i(y)(y_i - \mu_i)]$, and $(y_i - \mu_i)\varphi(y_i - \mu_i) = -\sigma^2 \varphi'(y_i - \mu_i)$. Integration by parts in $y_i$ moves the derivative to $g_i$; the boundary terms vanish because $g_i$ grows at most linearly. So $\operatorname{Cov}(g_i, y_i) = \sigma^2 E[\partial g_i/\partial y_i]$.
2. By @thm:msel-optimism, $\omega = \frac{2}{n}\sum_i \operatorname{Cov}(\hat y_i, y_i) = \frac{2\sigma^2}{n} E\sum_i \partial g_i/\partial y_i$. Compare with $2\sigma^2 \operatorname{df}/n$.
3. The derivative of $S_\lambda(t)$ is 1 for $\lvert t \rvert > \lambda$ and 0 for $\lvert t \rvert < \lambda$. So $\sum_i \partial g_i/\partial y_i$ is the number of nonzero coefficients, except on a set of probability 0.
:::

::: solution exr:msel-cp-sigma
1. If $\mathbf f = X\beta$, then $y - Hy = (I - H)\varepsilon$, and $E\lVert (I - H)\varepsilon \rVert^2 = \sigma^2 \operatorname{tr}(I - H) = \sigma^2(n - p)$. The theorem then applies to every smoother, since it needs only $E\hat\sigma^2 = \sigma^2$.
2. Now $y - Hy = (I - H)\mathbf f + (I - H)\varepsilon$, and $E\operatorname{RSS} = \lVert (I - H)\mathbf f \rVert^2 + \sigma^2(n - p) > \sigma^2 (n-p)$. So $E\hat\sigma^2 > \sigma^2$, and $C_p$ overestimates the in-sample error by $2(E\hat\sigma^2 - \sigma^2)\operatorname{tr}(S)/n$. The excess grows with $\operatorname{tr} S$, so $C_p$ favours smaller models.
:::

::: solution exr:msel-sherman-morrison
Put $h = S_{ii} = x_i^{\mathsf T} A^{-1} x_i$ and $u = A^{-1} x_i$. The formula gives $A_{-i}^{-1} = A^{-1} + u u^{\mathsf T}/(1 - h)$. So
$$ \hat b_{-i} = \Big(A^{-1} + \frac{u u^{\mathsf T}}{1 - h}\Big)(X^{\mathsf T} y - y_i x_i) = \hat b - y_i u + \frac{u\,(\hat y_i - h y_i)}{1 - h} , $$
using $u^{\mathsf T} X^{\mathsf T} y = x_i^{\mathsf T} \hat b = \hat y_i$ and $u^{\mathsf T} x_i = h$. Then $x_i^{\mathsf T} \hat b_{-i} = \hat y_i - h y_i + \frac{h(\hat y_i - h y_i)}{1 - h} = \frac{\hat y_i - h y_i}{1 - h}$. Hence $y_i - x_i^{\mathsf T}\hat b_{-i} = \frac{y_i - h y_i - \hat y_i + h y_i}{1 - h} = \frac{y_i - \hat y_i}{1 - h}$.
:::

::: solution exr:msel-gcv-rotation
1. $\tilde S = W S W^{*} = F U^{\mathsf T} U D U^{\mathsf T} U F^{*} = F D F^{*}$. The entry $(j, l)$ of $F D F^{*}$ is $\frac1n \sum_k d_k e^{2\pi \mathrm{i} k(j - l)/n}$, which depends only on $j - l$ modulo $n$. So $\tilde S$ is circulant, and its diagonal entries all equal $\frac1n \sum_k d_k = \operatorname{tr}(S)/n$.
2. $\tilde y - \tilde S\tilde y = W(y - Sy)$, and $W$ is unitary.
3. The shortcut with $\tilde S_{ii} = \operatorname{tr}(S)/n$ gives $\frac1n\sum_i \lvert \tilde y_i - (\tilde S\tilde y)_i \rvert^2 / (1 - \operatorname{tr}(S)/n)^2 = \frac{\lVert y - Sy \rVert^2/n}{(1 - \operatorname{tr}(S)/n)^2}$ by part 2. This is GCV. The rotation spreads the influence of each row evenly, so no row has an unusually large $S_{ii}$.
:::

::: solution exr:msel-aic
1. Expand $\ell$ about $\hat\theta$, where $\nabla\ell(\hat\theta) = 0$: $\ell(\theta_0) \approx \ell(\hat\theta) - \frac12 (\hat\theta - \theta_0)^{\mathsf T} J_n (\hat\theta - \theta_0)$, with $J_n = -\nabla^2 \ell \approx nI$ by the law of large numbers.
2. $T(\theta) = -2n E\log f_\theta(Z)$ has the gradient 0 at $\theta_0$, since $\theta_0$ minimizes $D(g \,\|\, f_\theta)$, and the Hessian $2nI$. A second-order expansion gives the claim.
3. By the several-parameter form of @thm:mle-asymptotic-normal in @sec:mle-asymptotic, $\sqrt n(\hat\theta - \theta_0)$ tends in law to $N(0, I^{-1})$, so $n(\hat\theta - \theta_0)^{\mathsf T} I (\hat\theta - \theta_0)$ tends to $\chi^2_p$, with the mean $p$. By parts 1 and 2 the differences $2\ell(\hat\theta) - 2\ell(\theta_0)$ and $T(\hat\theta) - T(\theta_0)$ differ from this form by terms that tend to 0 in probability, so they have the same limit law. By the assumption of @thm:msel-aic their means converge to $p$, so $E[-2\ell(\hat\theta)] = T(\theta_0) - p + o(1)$ and $E\,T(\hat\theta) = T(\theta_0) + p + o(1)$. Subtract.
4. Now $\sqrt n(\hat\theta - \theta^*)$ tends to $N(0, J^{-1} K J^{-1})$, and each quadratic form with the matrix $J$ has the limit mean $\operatorname{tr}(J \cdot J^{-1} K J^{-1}) = \operatorname{tr}(J^{-1} K)$. In a correct model $K = J = I$ and the penalty is $2p$ again.
:::

::: solution exr:msel-ambroise
1. With thousands of noise genes and few tissues, some genes separate the two classes of the given tissues by chance. Selection on all tissues finds them, and they also separate the held-out tissues, because those tissues took part in the selection. @fig:msel-pitfall shows the error falling to 0.010 with 100 of 1000 features.
2. Inside the folds: for each fold, select the genes and fit the rule on the other tissues, and count the errors on the fold. Bootstrap: for each sample, select the genes and fit the rule on the sample only, and measure it on the tissues that the sample misses; then combine with the training error by the .632+ weights of Efron and Tibshirani [@efron1997]. In both, the held-out tissues are used only to count errors.
3. The held-out label is independent of the genes and of all other rows, so it is independent of the prediction $\hat c$. Then $P(\text{error}) = P(\hat c = 0)P(\text{label} = 1) + P(\hat c = 1)P(\text{label} = 0) = \frac12$.
:::
