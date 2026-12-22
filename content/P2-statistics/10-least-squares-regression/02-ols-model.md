---
title: The linear model
---

One line with one input is too small for most data. The weight of a fish depends on its length and on its age; the price of a flat depends on its area, its floor and its district. Matrices handle all these cases at once. The model of this section contains the line, polynomials, groups and their combinations, and the rest of the chapter treats them with one set of formulas.

## The model in matrix form

::: definition def:ols-linear-model (Linear regression model)
Let $X$ be a known $n \times p$ matrix of rank $p$, with $p < n$. The **linear regression model** says that the random vector $\mathbf{Y}$ of $\mathbb{R}^n$ satisfies
$$ \mathbf{Y} = X\boldsymbol{\beta} + \boldsymbol{\varepsilon} , \qquad E\boldsymbol{\varepsilon} = \mathbf{0} , \qquad \operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 I_n , $$
where $\boldsymbol{\beta} \in \mathbb{R}^p$ and $\sigma^2 > 0$ are unknown parameters. The model has normal errors when in addition $\boldsymbol{\varepsilon} \sim \mathcal{N}_n(\mathbf{0}, \sigma^2 I_n)$.
:::

::: lean def:ols-linear-model
:::

The condition $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 I_n$ is the matrix form of "equal variances and no correlation" (see [[covariance-matrix|covariance matrix]]). Row $i$ of the model reads $Y_i = \mathbf{x}_i^{\mathsf T}\boldsymbol{\beta} + \varepsilon_i$, where $\mathbf{x}_i^{\mathsf T}$ is row $i$ of $X$. So the mean of $Y_i$ is a linear combination of the numbers in row $i$, with the same weights $\beta_1, \dots, \beta_p$ for every row.

::: definition def:ols-design-matrix (Design matrix)
The matrix $X$ of @def:ols-linear-model is the **design matrix**. Its columns are the regressors, and its rows $\mathbf{x}_1^{\mathsf T}, \dots, \mathbf{x}_n^{\mathsf T}$ describe the $n$ observations. A column of ones is the intercept column, and its coefficient is the intercept.
:::

::: lean def:ols-design-matrix
:::

For the simple model of @sec:ols-line, $p = 2$, and the design matrix has the rows $(1, x_i)$. The condition $\operatorname{rank} X = p$ then says that the $x_i$ are not all equal. In general it says that no column is a combination of the others. Without it, two different vectors $\boldsymbol{\beta}$ give the same mean $X\boldsymbol{\beta}$, and the data cannot tell them apart.

The word linear refers to the parameters, not to the regressors. The columns of $X$ may be any known functions of the inputs: $x^2$, $\ln x$, $\sin x$, or a product of two inputs. The model is linear because the mean is linear in $\boldsymbol{\beta}$.

## Polynomial terms

A curve that bends once can often be fitted by a parabola. The design matrix gets a third column: the rows are $(1, x_i, x_i^2)$, and the model is $Y_i = \beta_0 + \beta_1 x_i + \beta_2 x_i^2 + \varepsilon_i$.

::: example ex:ols-anscombe-two (A curve that a line misses)
The second of the four data sets of Anscombe [@anscombe1973] has $x = 4, 5, \dots, 14$ in some order, and $y$ values on a smooth arch. The least squares line is $y = 3.00 + 0.500x$. Its errors are positive in the middle and negative at both ends. The least squares parabola is
$$ y = -5.9957 + 2.7808x - 0.12671x^2 , $$
and its errors are all smaller than $0.003$ in size. The data lie on a parabola, rounded to two decimals.
:::

@fig:ols-residual-plot shows how to find such a curve. Plot the errors of the fit against $x$, a residual plot. If the model is right, the errors scatter around 0 with no pattern. An arch in the plot says that the mean is not a line, and a squared term removes the arch.

::: figure fig:ols-residual-plot {fig=p2-ols-residual-plot width=0.8}
Anscombe's second data set. (a) The data with the least squares line and the least squares parabola. (b) The errors of the line form an arch. (c) The errors of the parabola are all near 0.
:::

## Indicator columns and interactions

A regressor can mark a group. An **indicator regressor** is a column with the entry 1 for the observations in a group and 0 for the others. Its coefficient is the difference between the mean of the group and the mean of the others, with the other regressors held fixed.

::: example ex:ols-indicator (Two groups as a regression)
Ana grows six seedlings: three without fertilizer, with heights 4, 5 and 6 cm, and three with fertilizer, with heights 7, 8 and 9 cm. Let $d_i = 1$ for a seedling with fertilizer and $d_i = 0$ otherwise, and fit $Y_i = \beta_0 + \beta_1 d_i + \varepsilon_i$. With $n_1 = 3$ fertilized plants out of $n = 6$,
$$ X^{\mathsf T}X = \begin{bmatrix} 6 & 3 \\ 3 & 3 \end{bmatrix} , \qquad X^{\mathsf T}\mathbf{y} = \begin{bmatrix} 39 \\ 24 \end{bmatrix} , $$
and the normal equations give $\hat\beta_0 = 5$ and $\hat\beta_1 = 3$. The intercept is the mean of the plants without fertilizer, and the slope is the difference of the two means. A regression with one indicator compares two groups.
:::

With more groups, use one indicator for each group except one, the reference group. Each coefficient is then the difference between a group and the reference group. Chapter 11 develops this view of the analysis of variance.

An interaction lets the effect of one regressor depend on another. For the inputs $x$ and $d$, the model
$$ Y_i = \beta_0 + \beta_1 x_i + \beta_2 d_i + \beta_3 x_i d_i + \varepsilon_i $$
has the column $x_i d_i$. In the group $d = 0$ the line is $\beta_0 + \beta_1 x$, and in the group $d = 1$ it is $(\beta_0 + \beta_2) + (\beta_1 + \beta_3)x$. So $\beta_3$ is the difference of the two slopes. Fitting this model gives the same lines as fitting each group by itself, but with one estimate of $\sigma^2$ from both groups.

::: example ex:ols-interaction (Two lines with different slopes)
Kenji measures the growth of a plant at the temperatures $x = 15, 20, 25$ °C in two kinds of soil, one plant at each temperature in each soil. The design matrix has six rows. The three rows for the soil with $d = 0$ are $(1, x, 0, 0)$, and the three rows for $d = 1$ are $(1, x, 1, x)$. It has rank 4, because the first two columns and the last two columns each give a line through three distinct points.
:::

::: pitfall pit:ols-dummy-trap (One indicator too many)
With an intercept and $k$ groups, do not use $k$ indicators. Every row has exactly one indicator equal to 1, so the $k$ indicator columns add up to the intercept column. Then $X$ has rank less than $p$, and the coefficients are not determined. Use $k - 1$ indicators, or drop the intercept.
:::

::: check chk:ols-model
1. Write the design matrix for the model $Y_i = \beta_0 + \beta_1 x_i + \beta_2 x_i^2 + \varepsilon_i$ with $x = -1, 0, 1, 2$. What is its rank?
2. In @ex:ols-indicator, what are the fitted values of the six plants?
3. Is the model $Y_i = \beta_0 e^{\beta_1 x_i} + \varepsilon_i$ a linear regression model? Is $Y_i = \beta_0 + \beta_1 e^{x_i} + \varepsilon_i$?
:::
