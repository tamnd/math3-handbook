---
title: Diagnostics
---

The formulas of the last two sections hold when the model is right. The data can say when it is wrong, but only if we look. This section starts with four data sets that give the same numbers and different pictures, and then builds tools that find the points that a fit depends on.

## Four data sets with one line

Anscombe constructed four data sets of eleven points each [@anscombe1973]. In all four, the mean of $x$ is 9, the mean of $y$ is $7.50$, the correlation is $0.816$, the least squares line is $y = 3.00 + 0.500x$, and $R^2 = 0.67$, to two decimals. @fig:ols-anscombe shows that the four sets have nothing else in common.

::: figure fig:ols-anscombe {fig=p2-ols-anscombe width=1}
Anscombe's four data sets with their common least squares line $y = 3.00 + 0.500x$. (a) A cloud around a line. (b) A smooth curve. (c) A line with one point far from it, ringed. (d) Ten points at one value of $x$ and one point far to the right, ringed.
:::

Set 1 suits the model. Set 2 needs a squared term, as @ex:ols-anscombe-two showed. In set 3, ten points lie exactly on a line of smaller slope, and one point pulls the fit up. In set 4, the slope is decided by one point: without it, the ten values of $x$ are equal, and no slope can be estimated. The summary numbers cannot tell these cases apart. A plot of the data, and a plot of the residuals against the fitted values or against each regressor, should come before any interval.

## Hat values

The fitted value $\hat Y_i = \sum_j h_{ij}Y_j$ is a weighted sum of all the responses. The weight of $Y_i$ in its own fitted value measures how much the point $i$ pulls the fit towards itself.

::: definition def:ols-hat-value (Hat value)
The **hat value** of observation $i$ is the diagonal entry $h_{ii}$ of the hat matrix $H$.
:::

<!-- mhb:allow W002 the standard name of h_ii in regression -->
Many books and programs call $h_{ii}$ the leverage of the point. Since $h_{ii} = \frac{\partial \hat Y_i}{\partial Y_i}$, a change of 1 in $Y_i$ moves the fitted value by $h_{ii}$. The hat value depends on $X$ alone and not on the responses.

::: proposition prop:ols-hat-value-bounds (Bounds for the hat values)
Let $X$ be an $n \times p$ matrix of rank $p$ with an intercept column. Then
$$ \frac1n \le h_{ii} \le 1 \quad \text{for each } i , \qquad \sum_{i=1}^n h_{ii} = p . $$
:::

::: proof
The sum is $\operatorname{tr} H = p$, by @prop:ols-hat-properties. Since $H$ is symmetric and idempotent, $h_{ii} = (H^2)_{ii} = \sum_j h_{ij}^2 \ge h_{ii}^2$, so $0 \le h_{ii} \le 1$. The same argument shows that every symmetric idempotent matrix has a nonnegative diagonal. Let $H_1 = \frac1n\mathbf{1}\mathbf{1}^{\mathsf T}$, the projection matrix onto the line of $\mathbf{1}$. Since $\mathbf{1} \in C(X)$, we have $H\mathbf{1} = \mathbf{1}$, so $HH_1 = H_1$, and by symmetry $H_1H = H_1$. Then $(H - H_1)^2 = H - H_1 - H_1 + H_1 = H - H_1$, and $H - H_1$ is symmetric. Its diagonal is nonnegative, so $h_{ii} \ge (H_1)_{ii} = \frac1n$.
:::

The mean of the hat values is $\frac pn$. A common rule of thumb flags a point with $h_{ii} > \frac{2p}{n}$. For a line, $h_{ii} = \frac1n + \frac{(x_i - \bar x)^2}{S_{xx}}$ by @prop:ols-simple-formulas, so a large hat value means an $x_i$ far from the others. In Anscombe's set 4, ten hat values are $0.1$ and the point at $x = 19$ has $h_{ii} = 1$: the line passes through it, whatever its $y$ value.

A large hat value is a warning, not a fault. @fig:ols-hat-value adds one point with $h = 0.68$ to Anscombe's first set, at two heights. On the line, the point confirms the fit and makes the slope more precise. Off the line, the point turns the fit towards itself.

::: figure fig:ols-hat-value {fig=p2-ols-hat-value width=1}
Anscombe's first data set with a twelfth point at $x = 24$, which has the hat value $0.68$. The dashed line is the fit without it, the solid line the fit with it. (a) The point lies on the dashed line, and the two fits agree. (b) The point lies below it, and the fit turns to $y = 6.26 + 0.109x$.
:::

## Standardized residuals

By @thm:ols-moments, $\operatorname{Var} e_i = \sigma^2(1 - h_{ii})$. The residuals of points with large hat values are small because the fit follows those points. To compare residuals on one scale, divide each by its estimated standard deviation. The **standardized residual** of observation $i$ is
$$ r_i = \frac{e_i}{s\sqrt{1 - h_{ii}}} . $$
Under the model, most $r_i$ lie between $-2$ and $2$. In Anscombe's set 3, the point $(13, 12.74)$ has $h_{ii} = 0.236$ and $r_i = 3.00$.

## Cook's distance

A point matters when the fit changes much without it. Let $\hat{\boldsymbol{\beta}}_{(i)}$ be the least squares estimate from the data without observation $i$.

::: definition def:ols-cooks-distance (Cook's distance)
The **Cook's distance** of observation $i$ is
$$ D_i = \frac{\lVert X\hat{\boldsymbol{\beta}} - X\hat{\boldsymbol{\beta}}_{(i)} \rVert^2}{p s^2} . $$
:::

It measures how far all the fitted values move when the point is deleted, in units of $s^2$. R. Dennis Cook proposed it in 1977 as a measure of the contribution of each point to the estimate [@cook1977]. The definition needs $n$ fits. The next lemma reduces them to one.

::: lemma lem:ols-delete-one (Deleting one observation)
Assume that $X$ without row $i$ still has rank $p$. Then $h_{ii} < 1$,
$$ \hat{\boldsymbol{\beta}} - \hat{\boldsymbol{\beta}}_{(i)} = \frac{(X^{\mathsf T}X)^{-1}\mathbf{x}_i e_i}{1 - h_{ii}} , \qquad Y_i - \mathbf{x}_i^{\mathsf T}\hat{\boldsymbol{\beta}}_{(i)} = \frac{e_i}{1 - h_{ii}} . $$
:::

::: proof
Let $\hat y_{(i)} = \mathbf{x}_i^{\mathsf T}\hat{\boldsymbol{\beta}}_{(i)}$, and let $\mathbf{y}^*$ be the data vector with $Y_i$ replaced by $\hat y_{(i)}$. The sum of squares of $\mathbf{y}^*$ is $\sum_{j \ne i}(Y_j - \mathbf{x}_j^{\mathsf T}\mathbf{b})^2 + (\hat y_{(i)} - \mathbf{x}_i^{\mathsf T}\mathbf{b})^2$. At $\mathbf{b} = \hat{\boldsymbol{\beta}}_{(i)}$ the first sum is at its minimum and the last term is 0. So $\hat{\boldsymbol{\beta}}_{(i)}$ is the least squares estimate for $\mathbf{y}^*$, and
$$ \hat{\boldsymbol{\beta}} - \hat{\boldsymbol{\beta}}_{(i)} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}(\mathbf{Y} - \mathbf{y}^*) = (X^{\mathsf T}X)^{-1}\mathbf{x}_i(Y_i - \hat y_{(i)}) . $$
Multiply by $\mathbf{x}_i^{\mathsf T}$ to get $\hat Y_i - \hat y_{(i)} = h_{ii}(Y_i - \hat y_{(i)})$. Then $Y_i - \hat y_{(i)} = e_i + (\hat Y_i - \hat y_{(i)}) = e_i + h_{ii}(Y_i - \hat y_{(i)})$, so $(1 - h_{ii})(Y_i - \hat y_{(i)}) = e_i$. If $h_{ii} = 1$, then $h_{ij} = 0$ for $j \ne i$ by the proof of @prop:ols-hat-value-bounds, and $H\mathbf{u} = \mathbf{u}$ for the unit vector $\mathbf{u}$ of row $i$. So $\mathbf{u} \in C(X)$, and the columns of $X$ without row $i$ are dependent, against the assumption. Hence $h_{ii} < 1$, and we can divide.
:::

Put the first formula into the definition. Since $\mathbf{x}_i^{\mathsf T}(X^{\mathsf T}X)^{-1}X^{\mathsf T}X(X^{\mathsf T}X)^{-1}\mathbf{x}_i = h_{ii}$,
$$ D_i = \frac{e_i^2 h_{ii}}{p s^2 (1 - h_{ii})^2} = \frac{r_i^2}{p} \cdot \frac{h_{ii}}{1 - h_{ii}} . $$ {#eq:ols-cook-formula}
A point has a large Cook's distance when it has a large standardized residual, a large hat value, or a moderate amount of both. A common rule of thumb calls $D_i > 1$ large.

::: example ex:ols-spring-diagnostics (Diagnostics for the spring)
For the spring, $s = 0.796$ and the hat values are $0.6, 0.3, 0.2, 0.3, 0.6$. The standardized residuals are $-0.40, -0.15, 1.41, -1.35, 0.40$, and @eq:ols-cook-formula gives the Cook's distances $0.12, 0.005, 0.25, 0.39, 0.12$. The third point has the largest residual, but the fourth has the larger distance, because its hat value is larger. No point stands out.
:::

@fig:ols-cooks compares Anscombe's sets 1 and 3. In set 1, the largest distance is $0.49$. In set 3, the point $(13, 12.74)$ has $D = 1.39$, and all the others are below $0.31$. In set 4, the point at $x = 19$ has $h_{ii} = 1$, and its distance is not defined: the line without it does not exist.

::: figure fig:ols-cooks {fig=p2-ols-cooks width=1}
Cook's distances of Anscombe's sets 1 and 3, against the number of the point in the data. (a) No point stands out. (b) Point 3, at $(13, 12.74)$, has $D = 1.39$.
:::

## The decomposition of R squared

Let $\operatorname{TSS} = \sum_i (Y_i - \bar Y)^2$, the total sum of squares, and $\operatorname{ESS} = \sum_i (\hat Y_i - \bar Y)^2$, the sum of squares explained by the fit.

::: proposition prop:ols-r2-decomposition (The decomposition of the sums of squares)
If $X$ has an intercept column, then $\operatorname{TSS} = \operatorname{ESS} + \operatorname{RSS}$. So
$$ R^2 = \frac{\operatorname{ESS}}{\operatorname{TSS}} = 1 - \frac{\operatorname{RSS}}{\operatorname{TSS}} $$
lies in $[0, 1]$. For a line, $R^2 = r^2$, the square of the correlation of $x$ and $y$.
:::

::: proof
Write $\mathbf{Y} - \bar Y\mathbf{1} = (\hat{\mathbf{Y}} - \bar Y\mathbf{1}) + \mathbf{e}$. The first vector lies in $C(X)$, since $\mathbf{1}$ does, and $\mathbf{e}$ is orthogonal to $C(X)$ by @prop:ols-hat-properties. Pythagoras gives the identity. For a line, $\hat Y_i - \bar Y = \hat\beta_1(x_i - \bar x)$, so $\operatorname{ESS} = \hat\beta_1^2 S_{xx} = \frac{S_{xy}^2}{S_{xx}}$, and $\frac{\operatorname{ESS}}{\operatorname{TSS}} = \frac{S_{xy}^2}{S_{xx}S_{yy}} = r^2$.
:::

For the spring, $\operatorname{TSS} = 10$ and $\operatorname{RSS} = 1.9$, so $R^2 = 0.81 = 0.9^2$: the fit explains 81% of the variation of the stretches.

::: pitfall pit:ols-r-squared (A high R squared proves nothing about the model)
All four of Anscombe's sets have $R^2 = 0.67$, and only one suits the model. A curve fitted by a line can have $R^2 = 0.99$ and residuals with a clear arch. Also, $R^2$ never falls when a column is added (@exr:ols-add-column), so a larger model always looks better by this measure. @sec:ols-model-choice gives better ways to compare models.
:::

::: check chk:ols-diagnostics
1. A design with $n = 30$ rows and $p = 3$ columns has one hat value $0.45$. Is it large by the rule of thumb?
2. A point has $r_i = 2$ and $h_{ii} = 0.5$ in a model with $p = 2$. Find $D_i$.
3. Why is $R^2$ the same for the regression of $y$ on $x$ and for the regression of $x$ on $y$?
:::
