---
title: Bias and variance
---

At a fixed point, the test error splits into three parts: noise that no fit can remove, the squared bias of the fit and its variance. This section proves the split and computes the parts on simulated data where we know the truth.

## The decomposition at a point

Let $Y = f(x) + \varepsilon$, where $f$ is the true regression function and the noise $\varepsilon$ has the mean 0 and the variance $\sigma^2$. The fitted value $\hat f(x_0)$ at a fixed point $x_0$ is random, because the training data are.

::: theorem thm:msel-bias-variance (Bias-variance decomposition)
Let $Y^0 = f(x_0) + \varepsilon^0$ be a new response at $x_0$, where $\varepsilon^0$ has the mean 0 and the variance $\sigma^2$ and is independent of the training data, and let $E \hat f(x_0)^2 < \infty$. Then
$$ E\big(Y^0 - \hat f(x_0)\big)^2 = \sigma^2 + \big(f(x_0) - E \hat f(x_0)\big)^2 + \operatorname{Var} \hat f(x_0) . $$ {#eq:msel-bias-variance}
:::

::: proof
Put $c = \hat f(x_0)$ and $m = f(x_0)$. For all real numbers,
$$ (y - c)^2 = (y - m)^2 + 2(y - m)(m - c) + (m - c)^2 . $$
With $y = Y^0$ we have $y - m = \varepsilon^0$. The mean of $(y - m)^2$ is $\sigma^2$. The factor $m - c$ depends only on the training data, so it is independent of $\varepsilon^0$, and the mean of the middle term is $2\,E\varepsilon^0\,E(m - c) = 0$. The mean of the last term is the mean squared error of $c$ as an estimator of $m$. By @thm:pest-bias-variance it is $\operatorname{Var} c + (m - E c)^2$.
:::

::: lean thm:msel-bias-variance
:::

The three terms behave differently. The noise $\sigma^2$ does not depend on the fit. The squared bias $\big(f(x_0) - E\hat f(x_0)\big)^2$ measures how far the mean fit is from the truth, and it usually falls as the model grows. The variance measures how much the fit moves from one training set to another, and it usually rises as the model grows. The **bias-variance decomposition** @eq:msel-bias-variance, averaged over the points $x_0$, says that the expected test error is least where the sum of the last two terms is least.

## Linear smoothers

Many fits are linear in the responses. Let the design $x_1, \dots, x_n$ be fixed, and let $y_i = f(x_i) + \varepsilon_i$ with independent noise. A fit is a linear smoother if $\hat f(x_0) = s(x_0)^{\mathsf T} y$ for a vector $s(x_0)$ that depends on the design and on $x_0$ but not on $y$. Then, with $\mathbf f = (f(x_1), \dots, f(x_n))$,
$$ E \hat f(x_0) = s(x_0)^{\mathsf T} \mathbf f , \qquad \operatorname{Var} \hat f(x_0) = \sigma^2 \lVert s(x_0) \rVert^2 . $$ {#eq:msel-smoother-bv}
Least squares on a basis is a linear smoother. If $X$ has the rows $b(x_i)^{\mathsf T}$ and rank $p$, then $s(x_0)^{\mathsf T} = b(x_0)^{\mathsf T} (X^{\mathsf T} X)^{-1} X^{\mathsf T}$. Ridge regression replaces $X^{\mathsf T} X$ by $X^{\mathsf T} X + \lambda I$. So @eq:msel-smoother-bv gives both terms in closed form, with no simulation.

## Simulated data with a known truth

Take $f(x) = e^x \cos 4x$ and $\sigma = 0.5$. The 50 design points are $x_i = 2u_i - 1$, where $u_1, \dots, u_{50}$ are uniform numbers from SplitMix64 with the seed 2. We average the squared bias and the variance over the 201 equally spaced points of $[-1, 1]$. @fig:msel-bias-variance shows the result for the polynomials of degree 0 to 12.

::: figure fig:msel-bias-variance {fig=c5-msel-bias-variance width=1}
Simulated data with $f(x) = e^x \cos 4x$ and $\sigma = 0.5$, 50 points from the seed 2. Left: one simulated response (seed 3), the truth (dashed) and the fit of degree 5. Right: the squared bias, the variance and their sum for the degrees 0 to 12, averaged over 201 points of $[-1, 1]$, on a logarithmic scale. The sum is least at degree 5.
:::

At degree 0 the squared bias is 1.02 and the variance is 0.005. At degree 5 the squared bias is 0.0019 and the variance 0.038, and their sum 0.040 is the least. At degree 12 the variance is 0.399. Over the 50 design points the mean variance of degree $d$ is exactly $\sigma^2 (d + 1)/50$, as the second question of the check below shows. For $d \ge 1$ the grid gives more, because it reaches the ends of $[-1, 1]$, where the points are sparse and the polynomials swing.

Ridge regression on the powers $1, x, \dots, x^{12}$, with the constant not penalized, makes the same trade with a continuous weight. At $\lambda = 0$ it is the fit of degree 12. Over $\lambda = 10^{k/4}$ for $k = -40, \dots, 12$ the sum is least at $\lambda = 0.01$, with the squared bias 0.0053 and the variance 0.051, a sum of 0.057. At $\lambda = 1$ the squared bias is 0.17 and the variance 0.022.

## Nearest neighbours

The k-nearest neighbour regression with $k \le n$ predicts at $x_0$ the mean of the responses at the $k$ design points nearest to $x_0$. Call their set $N_k(x_0)$, and break ties by the order of the rows. The size $k$ plays the part of the degree, with the order reversed: a small $k$ gives a flexible fit.

::: proposition prop:msel-knn-bias-variance (Bias and variance of nearest neighbours)
For a fixed design and independent noise with the variance $\sigma^2$, the k-nearest neighbour fit at $x_0$ has
$$ E\hat f(x_0) - f(x_0) = \frac{1}{k} \sum_{j \in N_k(x_0)} f(x_j) - f(x_0) , \qquad \operatorname{Var} \hat f(x_0) = \frac{\sigma^2}{k} . $$
:::

::: proof
The set $N_k(x_0)$ depends only on the design, so the fit is a linear smoother with $s_j(x_0) = 1/k$ for $j \in N_k(x_0)$ and $s_j(x_0) = 0$ otherwise. Then @eq:msel-smoother-bv gives the mean, and the variance is $\sigma^2 \cdot k \cdot (1/k)^2 = \sigma^2/k$.
:::

::: lean prop:msel-knn-bias-variance
:::

The variance falls as $1/k$ whatever the truth is. The bias is small while the $k$ neighbours stay close to $x_0$, and it grows as they reach parts of the curve where $f$ differs. @fig:msel-knn shows the two terms on the simulated data.

::: figure fig:msel-knn {fig=c5-msel-knn width=0.85}
The squared bias, the variance $0.25/k$ and their sum for k-nearest neighbour regression on the simulated data of @fig:msel-bias-variance, averaged over 201 points of $[-1, 1]$, against $k$ from 1 to 50. The sum is least at $k = 9$, 0.049.
:::

At $k = 1$ the sum is 0.26, almost all variance. It is least at $k = 9$, 0.049, slightly above the 0.040 of degree 5. At $k = 50$ every prediction is the mean of all the responses, the fit of degree 0, with the squared bias 1.02.

::: check chk:msel-bias-variance
1. A fit ignores the data and always predicts 0. What are its bias and variance at $x_0$?
2. Least squares with the $p$ columns of a fixed design has $\sum_i \lVert s(x_i) \rVert^2 = p$. What is the mean variance over the design points?
3. Why does the k-nearest neighbour fit at $k = n$ agree with the polynomial of degree 0?
:::
