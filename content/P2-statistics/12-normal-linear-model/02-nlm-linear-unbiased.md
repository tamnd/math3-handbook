---
title: Linear unbiased estimators
---

Least squares is one way to estimate $\boldsymbol{\beta}$. There are many others: a line through the two end points, a line through two group means, a median of slopes. To say that least squares is best, we must first fix the class of rivals and the measure of quality. The class of this section is the linear unbiased estimators, and the measure is the variance.

## The class

In this section and the next one, only the first two conditions of @def:nlm-normal-linear-model are used: $E\boldsymbol{\varepsilon} = \mathbf{0}$ and $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 I_n$. The errors need not be normal. We estimate one linear function $\theta = \mathbf{a}^{\mathsf T}\boldsymbol{\beta}$, such as one coefficient, a difference of two coefficients, or the mean response $\mathbf{x}_0^{\mathsf T}\boldsymbol{\beta}$ at a new row.

::: definition def:nlm-linear-unbiased (Linear unbiased estimator)
An estimator of $\theta = \mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ is linear if it has the form $\mathbf{c}^{\mathsf T}\mathbf{Y}$ for a fixed vector $\mathbf{c} \in \mathbb{R}^n$. It is a **linear unbiased estimator** if in addition $E\,\mathbf{c}^{\mathsf T}\mathbf{Y} = \mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ for every $\boldsymbol{\beta} \in \mathbb{R}^p$.
:::

::: lean def:nlm-linear-unbiased
:::

The mean is $E\,\mathbf{c}^{\mathsf T}\mathbf{Y} = \mathbf{c}^{\mathsf T}X\boldsymbol{\beta}$. It equals $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ for every $\boldsymbol{\beta}$ exactly when the two linear functions agree, that is,
$$ X^{\mathsf T}\mathbf{c} = \mathbf{a} . $$ {#eq:nlm-unbiased}
The variance is $\operatorname{Var}\mathbf{c}^{\mathsf T}\mathbf{Y} = \mathbf{c}^{\mathsf T}(\sigma^2 I_n)\mathbf{c} = \sigma^2\lVert \mathbf{c} \rVert^2$. So the comparison of linear unbiased estimators is a problem of geometry: among the vectors $\mathbf{c}$ that satisfy @eq:nlm-unbiased, find the shortest one.

::: definition def:nlm-blue (Best linear unbiased estimator)
A linear unbiased estimator $\mathbf{c}_*^{\mathsf T}\mathbf{Y}$ of $\theta$ is the **best linear unbiased estimator** if $\operatorname{Var}\mathbf{c}_*^{\mathsf T}\mathbf{Y} \le \operatorname{Var}\mathbf{c}^{\mathsf T}\mathbf{Y}$ for every linear unbiased estimator $\mathbf{c}^{\mathsf T}\mathbf{Y}$ of $\theta$ and every value of $\boldsymbol{\beta}$ and $\sigma^2$.
:::

::: lean def:nlm-blue
:::

The short name is BLUE. Since all the estimators in the class are unbiased, the smallest variance is also the smallest [[mean-squared-error|mean squared error]] in the class.

::: example ex:nlm-weighted-means (Weighted means of five readings)
Take $X = \mathbf{1}$, so that the $Y_i$ have the common mean $\mu$, and $\theta = \mu$. Condition @eq:nlm-unbiased says $\sum_i c_i = 1$: every weighted mean with weights that add to 1 is unbiased. Write $\mathbf{c} = \frac{1}{n}\mathbf{1} + \mathbf{d}$, where $\sum_i d_i = 0$. The vectors $\mathbf{1}$ and $\mathbf{d}$ are orthogonal, so
$$ \operatorname{Var}\mathbf{c}^{\mathsf T}\mathbf{Y} = \sigma^2\Big(\frac{1}{n} + \lVert \mathbf{d} \rVert^2\Big) . $$
With $n = 5$, the mean of all five readings has the variance $0.2\sigma^2$, the mean of three readings has $\frac{1}{3}\sigma^2$, the mean of two has $0.5\sigma^2$, and one reading has $\sigma^2$. The equal weights are best, and every other choice pays the extra amount $\sigma^2\lVert\mathbf{d}\rVert^2$.
:::

The same picture holds for every linear model, and @sec:nlm-gauss-markov proves it. The best vector $\mathbf{c}$ lies in the column space of $X$, and every other unbiased $\mathbf{c}$ adds an orthogonal part that only raises the variance.

::: example ex:nlm-slopes (Three estimators of the slope of the spring)
For the spring, with $x_i = i$ for $i = 1, \dots, 5$, here are three linear unbiased estimators of the slope $\beta_1$. The line through the end points gives $\frac{Y_5 - Y_1}{4}$, with $\mathbf{c} = \frac{1}{4}(-1, 0, 0, 0, 1)$ and the variance $\frac{2}{16}\sigma^2 = 0.125\sigma^2$. The line through the mean of the first two and the mean of the last two points gives $\frac{(Y_4 + Y_5) - (Y_1 + Y_2)}{6}$, with the variance $\frac{4}{36}\sigma^2 = 0.111\sigma^2$. Least squares gives $\frac{\sigma^2}{S_{xx}} = 0.1\sigma^2$. Each $\mathbf{c}$ satisfies $\sum_i c_i = 0$ and $\sum_i c_i x_i = 1$, which is @eq:nlm-unbiased for $\mathbf{a} = (0, 1)$.
:::

## Estimable functions

When $X$ has rank $p$, every linear function $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ has a linear unbiased estimator, for instance $\mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}}$. Some designs are written with more coefficients than the data can separate. For this subsection only, let $X$ have rank $r < p$.

::: definition def:nlm-estimable (Estimable function)
A linear function $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ is an **estimable function** if it has at least one linear unbiased estimator.
:::

::: lean def:nlm-estimable
:::

::: proposition prop:nlm-estimable (Which functions are estimable)
Let $X$ be an $n \times p$ matrix of any rank.

1. The function $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ is estimable if and only if $\mathbf{a}$ lies in the [[row-space|row space]] of $X$.
2. If $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ is estimable, then $\mathbf{a}^{\mathsf T}\mathbf{b}$ takes the same value for every solution $\mathbf{b}$ of the [[normal-equations|normal equations]] $X^{\mathsf T}X\mathbf{b} = X^{\mathsf T}\mathbf{y}$.
:::

::: proof
1. By @eq:nlm-unbiased, an unbiased $\mathbf{c}$ exists if and only if $\mathbf{a} = X^{\mathsf T}\mathbf{c}$ for some $\mathbf{c}$, that is, if $\mathbf{a}$ is a combination of the rows of $X$.
2. Write $\mathbf{a} = X^{\mathsf T}\mathbf{c}$. Then $\mathbf{a}^{\mathsf T}\mathbf{b} = \mathbf{c}^{\mathsf T}X\mathbf{b}$. Every solution $\mathbf{b}$ of the normal equations gives the same vector $X\mathbf{b}$, the orthogonal projection of $\mathbf{y}$ onto the column space (@prop:lsq-projection). So $\mathbf{a}^{\mathsf T}\mathbf{b}$ does not depend on the choice of $\mathbf{b}$.
:::

::: lean prop:nlm-estimable
:::

::: example ex:nlm-two-groups (Two groups with too many coefficients)
Two groups of observations are written as $Y_{ij} = \mu + \alpha_i + \varepsilon_{ij}$, for $i = 1, 2$. The rows of $X$ are $(1, 1, 0)$ for group 1 and $(1, 0, 1)$ for group 2, so $p = 3$ and $r = 2$. The group means $\mu + \alpha_1$ and $\mu + \alpha_2$ are estimable, and so is their difference $\alpha_1 - \alpha_2$, with $\mathbf{a} = (0, 1, -1) = (1, 1, 0) - (1, 0, 1)$. The function $\mu$ is not: $s(1, 1, 0) + t(1, 0, 1) = (1, 0, 0)$ forces $s = t = 0$ and then $s + t = 1$, a contradiction. The data say nothing about $\mu$ that they do not also say about $\alpha_1$ and $\alpha_2$.
:::

::: pitfall pit:nlm-not-estimable (Software output for coefficients that are not estimable)
A program that meets a design of rank $r < p$ makes it full rank in its own way. One program drops the last indicator column, another adds the constraint $\sum_i \alpha_i = 0$. The reported "estimate of $\alpha_1$" then changes from one program to the next. Only estimable functions, such as differences of group means, have the same estimate under every choice. Read a coefficient only after you know which constraint the program used.
:::

From now on, $X$ has rank $p$ again, unless a statement says otherwise.

::: check chk:nlm-linear-unbiased
1. Is $\frac{Y_1 + 2Y_2 + Y_3}{4}$ a linear unbiased estimator of $\mu$ when $X = \mathbf{1}$ and $n = 3$? Find its variance.
2. In @ex:nlm-slopes, check that $\mathbf{c} = \frac{1}{6}(-1, -1, 0, 1, 1)$ satisfies @eq:nlm-unbiased.
3. In @ex:nlm-two-groups, is $2\mu + \alpha_1 + \alpha_2$ estimable?
:::
