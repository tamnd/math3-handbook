---
title: Exercises
---

::: exercise exr:msel-mean-model {level=1}
A model predicts every response by the mean $\bar y$ of the $n$ training responses. Show that its training error is $\frac{n-1}{n} s^2$, where $s^2$ is the sample variance. If the responses are independent with the mean $\mu$ and the variance $\tau^2$, show that its expected test error is $\tau^2 (1 + 1/n)$.
:::

::: exercise exr:msel-df-ls {level=1}
Let $X$ be an $n \times p$ matrix of rank $p$, and let $H = X(X^{\mathsf T} X)^{-1} X^{\mathsf T}$. Show that $\operatorname{tr} H = p$, so that least squares with $p$ columns has $p$ degrees of freedom. What is the optimism of @prop:msel-smoother-optimism for $p = 3$, $n = 50$ and $\sigma^2 = 20$?
:::

::: exercise exr:msel-left-out {level=1}
Find the probability that a given row is left out of a bootstrap sample of size $n$. Evaluate it for $n = 50$, and give the expected number of the 50 training cars that a bootstrap sample of them leaves out.
:::

::: exercise exr:msel-bias-variance-random {level=2}
Prove @thm:msel-bias-variance for a random point. Let $X^0$ be independent of the training data and of $\varepsilon^0$, and let $Y^0 = f(X^0) + \varepsilon^0$. Show that the expected test error is $\sigma^2 + E\big[b(X^0)^2\big] + E\big[v(X^0)\big]$, where $b(x)$ and $v(x)$ are the bias and the variance of $\hat f(x)$. This is the average over the 201 points of @fig:msel-bias-variance when $X^0$ is uniform on them.
:::

::: exercise exr:msel-knn-weights {level=2}
Extend @prop:msel-knn-bias-variance to the weighted fit $\hat f(x_0) = \sum_{j \in N_k(x_0)} w_j y_j$ with fixed weights $w_j \ge 0$ that add up to 1. Show that its variance is $\sigma^2 \sum_j w_j^2$, and that among all such weights the variance is least for $w_j = 1/k$.
:::

::: exercise exr:msel-correlated {level=2}
Prove @prop:msel-smoother-optimism when the noise has the covariance matrix $\Sigma$ in place of $\sigma^2 I$. Show that $\omega = 2 \operatorname{tr}(S\Sigma)/n$. What does this give for repeated rows, where two rows share the same noise?
:::

::: exercise exr:msel-distinct-once {level=2}
This exercise extends @prop:msel-bootstrap-distinct.

1. Show that a given row appears exactly once in a bootstrap sample of size $n$ with the probability $(1 - 1/n)^{n-1}$, and that this tends to $1/e$.
2. Show that $(1 - 1/n)^n$ increases with $n$, so that the probability of @prop:msel-bootstrap-distinct falls toward 0.632. Use the inequality of the arithmetic and the geometric mean for the $n + 1$ numbers $1, 1 - 1/n, \dots, 1 - 1/n$.
:::

::: exercise exr:msel-gcv-ls {level=2}
Show that for least squares with $p$ columns, $\operatorname{GCV} = \frac{\operatorname{RSS}/n}{(1 - p/n)^2}$. Compare it for $p/n$ small with $C_p$ of @eq:msel-cp, with $\hat\sigma^2 = \operatorname{RSS}/n$.
:::

::: exercise exr:msel-knn-shortcut {level=2}
Let the k-nearest neighbour fit at the design point $x_i$ use $x_i$ itself and its $k - 1$ nearest other points, with no ties. Show that $S_{ii} = 1/k$, and that $(y_i - \hat y_i)/(1 - S_{ii})$ equals $y_i - m_i$, where $m_i$ is the mean of the responses at the $k - 1$ nearest other points. So the shortcut gives the leave-one-out residual of $(k-1)$-nearest neighbours, not of $k$-nearest neighbours. The test `TestLOOShortcut` checks this for $k = 5$ on 50 simulated points.
:::

::: exercise exr:msel-lean {level=2 lean=true}
Prove in Lean, with Mathlib, the identity of the proof of @thm:msel-bias-variance.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

example (y c m : ℝ) :
    (y - c) ^ 2 = (y - m) ^ 2 + 2 * (y - m) * (m - c) + (m - c) ^ 2 := by
  sorry
```
:::

::: lean exr:msel-lean
:::

::: exercise exr:msel-ridge-cv {level=2 compute=true}
For ridge regression of the 1199 training wines with the weights $\lambda = 10^{k/20}$, $k = -40, \dots, 120$, and the intercept not penalized, compute three estimates. These are the 10-fold cross-validated error with the folds of the seed 6, where each fold standardizes with its own training rows, the leave-one-out error by @alg:msel-loocv-smoother, and GCV. Which weight does each choose, with which $\operatorname{df}(\lambda)$, and what are the test errors of the three choices?
:::

::: exercise exr:msel-cars-folds {level=2 compute=true}
Repeat the 10-fold cross-validation of the polynomials of degree 1 to 12 on the 50 training cars with the fold seeds 1 to 10. Which degree does each seed choose? What does this say about the five cars per fold?
:::

::: exercise exr:msel-stein {level=3}
Let $y = \mu + \varepsilon$ with $\varepsilon \sim N(0, \sigma^2 I)$, and let $\hat y = g(y)$, where each $g_i$ is differentiable with bounded partial derivatives.

1. Prove Stein's lemma in the form $\operatorname{Cov}(\hat y_i, y_i) = \sigma^2 E\big[\partial g_i / \partial y_i\big]$, by integration by parts in $y_i$.
2. Conclude from @thm:msel-optimism that the degrees of freedom of $g$ are $E \sum_i \partial g_i / \partial y_i$.
3. Let $g_i(y) = S_\lambda(y_i)$ be soft thresholding, the lasso with $X = I$. Show that its degrees of freedom are the expected number of nonzero coefficients. Soft thresholding is not differentiable at $\pm\lambda$, but it is Lipschitz, and the lemma extends to it.
:::

::: exercise exr:msel-cp-sigma {level=3}
This exercise is about the $\hat\sigma^2$ of @thm:msel-cp-unbiased.

1. Let the largest model have $p$ columns, and let $\mathbf f$ lie in its column space. Show that $\hat\sigma^2 = \operatorname{RSS}/(n - p)$ of the largest model has the mean $\sigma^2$, so that $C_p$ of each smaller linear smoother is unbiased.
2. If $\mathbf f$ does not lie in that column space, show that $E\hat\sigma^2 > \sigma^2$. In which direction does $C_p$ then err, and does it favour smaller or larger models?
:::

::: exercise exr:msel-sherman-morrison {level=3}
Prove @thm:msel-smoother-loocv a second way. Use the Sherman-Morrison formula $(A - x x^{\mathsf T})^{-1} = A^{-1} + \frac{A^{-1} x x^{\mathsf T} A^{-1}}{1 - x^{\mathsf T} A^{-1} x}$ to write $\hat b_{-i} = A_{-i}^{-1}(X^{\mathsf T} y - y_i x_i)$ in terms of $\hat b$, and compute $y_i - x_i^{\mathsf T} \hat b_{-i}$.
:::

::: exercise exr:msel-gcv-rotation {level=3}
Let $S$ be a symmetric smoother matrix with $S = U D U^{\mathsf T}$, $U$ orthogonal. Let $F$ be the $n \times n$ unitary Fourier matrix, with the entries $F_{jk} = e^{2\pi \mathrm{i} jk/n}/\sqrt n$ for $j, k = 0, \dots, n-1$, and let $W = F U^{\mathsf T}$.

1. Show that $\tilde S = W S W^{*} = F D F^{*}$ is a circulant matrix, so that all its diagonal entries equal $\operatorname{tr}(S)/n$.
2. Let $\tilde y = W y$. Show that $\lVert \tilde y - \tilde S \tilde y \rVert = \lVert y - S y \rVert$.
3. Apply the shortcut @eq:msel-loocv-shortcut to $\tilde y$ and $\tilde S$, with $\lvert \cdot \rvert^2$ in place of the square, and show that the result is GCV [@golub1979].
:::

::: exercise exr:msel-aic {level=4 source=akaike1974}
Complete the sketch after @thm:msel-aic, as Akaike did.

1. With $\hat\theta - \theta_0 \approx (nI)^{-1} \nabla\ell(\theta_0)$, show that $-2\ell(\theta_0) + 2\ell(\hat\theta) \approx n(\hat\theta - \theta_0)^{\mathsf T} I (\hat\theta - \theta_0)$.
2. Show that $T(\hat\theta) - T(\theta_0) \approx n(\hat\theta - \theta_0)^{\mathsf T} I (\hat\theta - \theta_0)$, using that the gradient of $T$ vanishes at $\theta_0$ and its Hessian is $2nI$.
3. Use the limit law of the several-parameter form of @thm:mle-asymptotic-normal in @sec:mle-asymptotic to show that both differences tend in law to $\chi^2_p$. Conclude with the assumption on the means in @thm:msel-aic.
4. When $g$ is not in the family, show that the penalty becomes $2\operatorname{tr}(J^{-1} K)$, with $J$ the mean Hessian and $K$ the covariance of the score of one observation at the best $\theta$.
:::

::: exercise exr:msel-ambroise {level=4 source=ambroise2002}
Ambroise and McLachlan studied gene expression data with a few dozen tissues and thousands of genes, where the genes are selected for a classifier.

1. Explain, with @fig:msel-pitfall, why the error of a rule estimated after selection on all tissues can be near 0 even for labels independent of the genes.
2. They proposed two repairs: selection inside each fold of cross-validation, and the .632+ bootstrap of Efron and Tibshirani's 1997 paper [@efron1997], with selection inside each bootstrap sample. Describe both as algorithms, and say which rows each step may use.
3. Show that for data without signal and two balanced classes, the expected error rate of any rule on a held-out row is 1/2, whatever the rule did with the other rows.
:::

## Talk about it

- The test set and cross-validation both chose degree 2 for the cars, and AIC chose degree 7. Which would you report, and what would you say about the others?
- A paper reports a classifier with a cross-validated error of 3 percent from 40 patients and 20000 genes. Which questions would you ask before you believe it?
- The one standard error rule prefers a simpler model. Is that a statistical rule or a matter of taste?
