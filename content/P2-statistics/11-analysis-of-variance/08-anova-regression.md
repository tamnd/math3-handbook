---
title: ANOVA as regression
---

The one-way model is a [[linear-regression-model|linear model]] of Chapter 10. This view explains the $F$ test as a comparison of two models, and it handles designs that the formulas of the earlier sections cannot.

## Indicator columns

Stack the $N$ responses in $\mathbf{Y}$. For each group $i$ let $\mathbf{x}_i$ be the [[indicator-regressor|indicator column]] with 1 at the units of group $i$ and 0 elsewhere. The model $\mathbb{E}\mathbf{Y} = \sum_i \mu_i\mathbf{x}_i$ has the [[design-matrix|design matrix]] $X = [\mathbf{x}_1 \cdots \mathbf{x}_k]$ of rank $k$. The columns are orthogonal with $\mathbf{x}_i^{\mathsf T}\mathbf{x}_i = n_i$, so $X^{\mathsf T}X$ is diagonal and the [[least-squares-estimator|least squares estimate]] of $\mu_i$ is $\overline{Y}_{i\cdot}$. The [[fitted-value|fitted values]] are the group means, the residual sum of squares is $\operatorname{SSW}$, and $s^2 = \frac{\operatorname{SSW}}{N - k}$ is the estimate of @prop:ols-rss-expectation.

Software often uses the intercept and $k - 1$ indicators, with one group as the baseline. The column space is the same, so the fit is the same, but each coefficient is then a difference from the baseline group.

::: example ex:anova-lan-coding (Lan's data with a baseline)
Take A as the baseline: the columns are $\mathbf{1}$ and the indicators of B, C and D. The least squares coefficients are $21$, $4$, $1$ and $5$: the mean of A and the differences of B, C and D from it. Each has the standard error $\sqrt{3 \cdot \frac25} = 1.10$, and the $t$ statistics are 3.65, 0.91 and 4.56 on 16 degrees of freedom. These are three of the six pairs of @ex:anova-lan-pairs, without a correction.
:::

## Nested models

::: proposition prop:anova-nested-models (The F test of nested models)
Let $\mathbf{Y} \sim \mathcal{N}(\boldsymbol\mu, \sigma^2 I_N)$, and let $V_0 \subset V_1$ be subspaces of $\mathbb{R}^N$ of dimensions $p_0 < p_1 < N$. Let $\operatorname{RSS}_0$ and $\operatorname{RSS}_1$ be the residual sums of squares of the least squares fits in $V_0$ and $V_1$. If $\boldsymbol\mu \in V_0$, then
$$ F = \frac{(\operatorname{RSS}_0 - \operatorname{RSS}_1)/(p_1 - p_0)}{\operatorname{RSS}_1/(N - p_1)} \sim F(p_1 - p_0, N - p_1) . $$
:::

::: proof
Let $P_0$ and $P_1$ be the orthogonal projections onto $V_0$ and $V_1$, the [[hat-matrix|hat matrices]] of the two fits. Since $V_0 \subset V_1$, $P_1 - P_0$ is the orthogonal projection onto $L = V_1 \cap V_0^{\perp}$, of dimension $p_1 - p_0$. By Pythagoras,
$$ \operatorname{RSS}_0 = \lVert(I - P_0)\mathbf{Y}\rVert^2 = \lVert(P_1 - P_0)\mathbf{Y}\rVert^2 + \lVert(I - P_1)\mathbf{Y}\rVert^2 = \lVert(P_1 - P_0)\mathbf{Y}\rVert^2 + \operatorname{RSS}_1 . $$
Let $\mathbf{Z} = \frac{\mathbf{Y} - \boldsymbol\mu}{\sigma}$. As $\boldsymbol\mu \in V_0 \subset V_1$, both projections send $\boldsymbol\mu$ to 0, so $\operatorname{RSS}_0 - \operatorname{RSS}_1 = \sigma^2\lVert(P_1 - P_0)\mathbf{Z}\rVert^2$ and $\operatorname{RSS}_1 = \sigma^2\lVert(I - P_1)\mathbf{Z}\rVert^2$. The spaces $L$ and $V_1^{\perp}$ are orthogonal. By @thm:sdist-projection-chi-squared the two squared lengths are independent $\chi^2(p_1 - p_0)$ and $\chi^2(N - p_1)$, and $F$ has the law of @def:sdist-f.
:::

::: lean prop:anova-nested-models
:::

For the one-way model, $V_1$ is the span of the indicators and $V_0$ is the line of $\mathbf{1}$, which is the model of $H_0$. Then $\operatorname{RSS}_1 = \operatorname{SSW}$, $\operatorname{RSS}_0 = \operatorname{SST}$, and the statistic is the $F$ of @thm:anova-f-null. The share $\frac{\operatorname{SSB}}{\operatorname{SST}}$ is the $R^2$ of @prop:ols-r2-decomposition: for Lan's data, $\frac{85}{133} = 0.64$.

::: example ex:anova-minh-nested (The interaction as a model comparison)
For Minh's $2 \times 3$ design, the cell-means model has six indicator columns and $\operatorname{RSS}_1 = 12$ with $12 - 6 = 6$ degrees of freedom. The additive model $\mu + \alpha_i + \beta_j$ has a design matrix of rank $1 + 1 + 2 = 4$ and $\operatorname{RSS}_0 = 26$. Then
$$ F = \frac{(26 - 12)/2}{12/6} = 3.5 , $$
the interaction $F$ of @ex:anova-minh. The Go tests check both residual sums of squares against a regression fit.
:::

This comparison does not need a balanced design. For unequal cell sizes, the test of a factor compares the model with it and the model without it. The answer can depend on which other terms are in both models, as @pit:anova-unbalanced warns.

## The bridge to Chapter 12

Every test of this chapter compares two nested linear models with normal errors. Chapter 12 states this for any linear hypothesis $C\boldsymbol\beta = 0$. It finds the law of $F$ when the hypothesis is false, a noncentral $F$ law, and it proves the theorem of Cochran that splits a sum of squares into independent parts. Then the power curves of @fig:anova-power have a formula.

::: check chk:anova-regression
1. A one-way design has $k = 5$ groups and $N = 30$ units. Give $p_0$, $p_1$ and the degrees of freedom of $F$.
2. With an intercept and $k - 1$ indicators, what does the coefficient of group 2 estimate?
3. Two nested models give $\operatorname{RSS}_0 = 50$ and $\operatorname{RSS}_1 = 40$ with $p_1 - p_0 = 2$ and $N - p_1 = 20$. Find $F$.
:::
