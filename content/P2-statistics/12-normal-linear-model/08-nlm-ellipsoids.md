---
title: Confidence ellipsoids
---

A [[confidence-interval|confidence interval]] for each coefficient answers one question at a time. Often we want a statement about several coefficients together: which pairs $(\beta_0, \beta_1)$ agree with the data, or which lines could be the true line. Inverting the $F$ test gives a region in $\mathbb{R}^p$ for the whole vector $\boldsymbol{\beta}$. The region is an ellipsoid, and its shadows on lines give intervals that hold for all linear combinations at once.

## The ellipsoid

Write $G = (X^{\mathsf T}X)^{-1}$, as in @sec:nlm-f-test.

::: definition def:nlm-confidence-ellipsoid (Confidence ellipsoid)
In the normal linear model, the **confidence ellipsoid** for $\boldsymbol{\beta}$ at the level $1 - \alpha$ is the set
$$ E_\alpha = \big\{\mathbf{b} \in \mathbb{R}^p : (\hat{\boldsymbol{\beta}} - \mathbf{b})^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}} - \mathbf{b}) \le p\,s^2F_{p, n-p, \alpha}\big\} . $$ {#eq:nlm-ellipsoid}
For $q$ independent combinations $C\boldsymbol{\beta}$, the ellipsoid is $\{\mathbf{d} \in \mathbb{R}^q : (C\hat{\boldsymbol{\beta}} - \mathbf{d})^{\mathsf T}M^{-1}(C\hat{\boldsymbol{\beta}} - \mathbf{d}) \le q\,s^2F_{q, n-p, \alpha}\}$, with $M = CGC^{\mathsf T}$.
:::

::: lean def:nlm-confidence-ellipsoid
:::

::: proposition prop:nlm-ellipsoid (The ellipsoid has the right coverage)
In the normal linear model, $\mathbb{P}(\boldsymbol{\beta} \in E_\alpha) = 1 - \alpha$ for every $\boldsymbol{\beta}$ and $\sigma^2$. The same holds for the ellipsoid of $C\boldsymbol{\beta}$.
:::

::: proof
By @thm:ols-normal-inference, $\hat{\boldsymbol{\beta}} - \boldsymbol{\beta} \sim \mathcal{N}_p(\mathbf{0}, \sigma^2G)$. So $\frac{1}{\sigma^2}(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})^{\mathsf T}G^{-1}(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta}) = \lVert\sigma^{-1}G^{-1/2}(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})\rVert^2 \sim \chi^2(p)$, since the vector inside is standard normal. It is a function of $\hat{\boldsymbol{\beta}}$, so it is independent of $\frac{\operatorname{RSS}}{\sigma^2} \sim \chi^2(n - p)$. The ratio
$$ \frac{(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})/p}{s^2} $$
therefore has the law $F(p, n - p)$, and $\boldsymbol{\beta} \in E_\alpha$ exactly when it is at most $F_{p, n-p, \alpha}$. For $C\boldsymbol{\beta}$, use $C\hat{\boldsymbol{\beta}} - C\boldsymbol{\beta} \sim \mathcal{N}_q(\mathbf{0}, \sigma^2M)$ in the same way.
:::

::: lean prop:nlm-ellipsoid
:::

The ellipsoid is the set of the values $\mathbf{b}$ that the $F$ test of $H_0 : \boldsymbol{\beta} = \mathbf{b}$ does not reject, as in the duality of tests and confidence sets (@thm:hyt-duality). By @eq:nlm-split, it is also the set of the $\mathbf{b}$ with $\lVert\mathbf{y} - X\mathbf{b}\rVert^2 \le \operatorname{RSS}(1 + \frac{p}{n - p}F_{p, n-p, \alpha})$: the coefficient vectors whose fit is not much worse than the best one.

Its shape comes from $X^{\mathsf T}X$. Let $\mathbf{u}_1, \dots, \mathbf{u}_p$ be orthonormal eigenvectors of $X^{\mathsf T}X$ with the eigenvalues $\lambda_1, \dots, \lambda_p$ (@cor:principal-axes). The axes of $E_\alpha$ point along the $\mathbf{u}_j$, and the half-length of axis $j$ is $\sqrt{p\,s^2F_{p, n-p, \alpha}/\lambda_j}$. Small eigenvalues give long axes: the data cannot tell apart the vectors $\mathbf{b}$ that differ along $\mathbf{u}_j$.

::: example ex:nlm-spring-ellipse (The ellipse of the spring)
For the spring, $X^{\mathsf T}X = \begin{pmatrix} 5 & 15 \\ 15 & 55 \end{pmatrix}$ has the eigenvalues $0.845$ and $59.155$. With $s^2 = 0.633$ and $F_{2, 3, 0.05} = 9.552$, the bound is $2 \cdot 0.633 \cdot 9.552 = 12.10$. The half-axes are $\sqrt{12.10/0.845} = 3.78$ and $\sqrt{12.10/59.155} = 0.452$. The long axis points along $(-0.964, 0.267)$: a larger intercept with a smaller slope fits nearly as well, because all the loads are positive.
:::

## Intervals for all combinations

::: proposition prop:nlm-scheffe-shadows (Scheffé's intervals)
In the normal linear model, with the probability $1 - \alpha$, every $\mathbf{a} \in \mathbb{R}^p$ satisfies
$$ \big|\mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}} - \mathbf{a}^{\mathsf T}\boldsymbol{\beta}\big| \le \sqrt{p\,F_{p, n-p, \alpha}}\;s\sqrt{\mathbf{a}^{\mathsf T}G\mathbf{a}} . $$ {#eq:nlm-scheffe}
The interval $\{\mathbf{a}^{\mathsf T}\mathbf{b} : \mathbf{b} \in E_\alpha\}$ is the shadow of the ellipsoid on the direction $\mathbf{a}$, and it is the interval @eq:nlm-scheffe.
:::

::: proof
Let $k = p\,s^2F_{p, n-p, \alpha}$ and $\mathbf{u} = \mathbf{b} - \hat{\boldsymbol{\beta}}$. On $\mathbb{R}^p$, $\langle\mathbf{v}, \mathbf{w}\rangle = \mathbf{v}^{\mathsf T}G^{-1}\mathbf{w}$ is an inner product, because $G^{-1} = X^{\mathsf T}X$ is positive definite. In it, $\mathbf{a}^{\mathsf T}\mathbf{u} = \langle G\mathbf{a}, \mathbf{u}\rangle$ and $\langle G\mathbf{a}, G\mathbf{a}\rangle = \mathbf{a}^{\mathsf T}G\mathbf{a}$. By the inequality of Cauchy and Schwarz (@thm:cauchy-schwarz),
$$ |\mathbf{a}^{\mathsf T}\mathbf{u}| \le \sqrt{\mathbf{a}^{\mathsf T}G\mathbf{a}}\,\sqrt{\mathbf{u}^{\mathsf T}G^{-1}\mathbf{u}} , $$
with equality when $\mathbf{u}$ is a multiple of $G\mathbf{a}$. So the largest value of $\mathbf{a}^{\mathsf T}\mathbf{u}$ over $\mathbf{u}^{\mathsf T}G^{-1}\mathbf{u} \le k$ is $\sqrt{k\,\mathbf{a}^{\mathsf T}G\mathbf{a}}$, which proves the statement on the shadow. If $\boldsymbol{\beta} \in E_\alpha$, then $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ lies in every shadow, so @eq:nlm-scheffe holds for all $\mathbf{a}$. Conversely, if @eq:nlm-scheffe holds for all $\mathbf{a}$, take $\mathbf{a} = G^{-1}(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})$: then $\mathbf{a}^{\mathsf T}G\mathbf{a} = Q$ and $|\mathbf{a}^{\mathsf T}(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})| = Q$, where $Q = (\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})^{\mathsf T}G^{-1}(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})$, so $Q \le \sqrt{kQ}$ and $Q \le k$. The two events are equal, and the first has the probability $1 - \alpha$ by @prop:nlm-ellipsoid.
:::

::: lean prop:nlm-scheffe-shadows
:::

The intervals hold for all $\mathbf{a}$, including the ones chosen after looking at the data. The price is the multiplier $\sqrt{p\,F_{p, n-p, \alpha}}$ in place of $t_{n-p, \alpha/2}$. If the combinations of interest lie in a subspace of dimension $d$, such as the $k - 1$ dimensional space of [[contrast|contrasts]] of $k$ group means, the same proof gives the multiplier $\sqrt{d\,F_{d, n-p, \alpha}}$. Henry Scheffé published this method for all contrasts in the analysis of variance in 1953 [@scheffe1953], and Chapter 11 uses it as the [[scheffe-method|Scheffé method]] (@thm:anova-scheffe).

::: example ex:nlm-three-intervals (Three kinds of intervals for the spring)
For the spring, $n - p = 3$. The single 95 percent intervals use $t_{3, 0.025} = 3.182$. Intervals for the two coefficients with the Bonferroni correction use $t_{3, 0.0125} = 4.177$. Scheffé's intervals use $\sqrt{2 \cdot 9.552} = 4.371$. With the standard errors $0.835$ and $0.252$:

| Method | Multiplier | $\beta_0$ | $\beta_1$ |
| --- | --- | --- | --- |
| single $t$ | 3.182 | $[-1.36, 3.96]$ | $[0.10, 1.70]$ |
| Bonferroni | 4.177 | $[-2.19, 4.79]$ | $[-0.15, 1.95]$ |
| Scheffé | 4.371 | $[-2.35, 4.95]$ | $[-0.20, 2.00]$ |

For two fixed coefficients, the Bonferroni intervals are shorter than Scheffé's. Scheffé's intervals cover every combination $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$, and the Bonferroni intervals only the two that were chosen in advance.
:::

::: pitfall pit:nlm-separate-intervals (Separate intervals are not a joint region)
Two separate 95 percent intervals form a rectangle, and the rectangle does not have the coverage 95 percent. It can have as little as 90 percent. It is also the wrong shape. When $\hat\beta_0$ and $\hat\beta_1$ are correlated, as in @fig:nlm-ellipsoid, two corners of the rectangle hold pairs that fit the data badly. The rectangle also misses pairs near the ends of the long axis that fit well. For a joint statement, use the ellipse.
:::

::: figure fig:nlm-ellipsoid {fig=p2-nlm-ellipsoid width=1}
The 95 percent confidence ellipse for $(\beta_0, \beta_1)$ of the spring, centered at $(1.3, 0.9)$. The dashed rectangle is formed by the Scheffé intervals, the shadows of the ellipse on the two axes, and it touches the ellipse on all four sides. The dotted rectangle is formed by the Bonferroni intervals. Two of its corners lie far outside the ellipse: they are pairs of values that no line near the data supports.
:::

## The Working-Hotelling band

For a line, $p = 2$, and the combinations $\beta_0 + \beta_1x$ for all real $x$ are the values of the true line. Scheffé's intervals for these combinations form a band that holds for the whole line at once.

::: proposition prop:nlm-working-hotelling (The Working-Hotelling band)
In the normal model $Y_i = \beta_0 + \beta_1x_i + \varepsilon_i$, with $q(x) = \frac1n + \frac{(x - \bar x)^2}{S_{xx}}$, the probability that
$$ \beta_0 + \beta_1x \in \hat\beta_0 + \hat\beta_1x \pm \sqrt{2F_{2, n-2, \alpha}}\;s\sqrt{q(x)} \quad\text{for every } x \in \mathbb{R} $$
is at least $1 - \alpha$.
:::

::: proof
Take $\mathbf{a} = (1, x)$ in @prop:nlm-scheffe-shadows with $p = 2$. Then $\mathbf{a}^{\mathsf T}G\mathbf{a} = q(x)$ by @prop:ols-mean-response. The event of @prop:nlm-scheffe-shadows has the probability $1 - \alpha$, and it implies the event of the band.
:::

::: lean prop:nlm-working-hotelling
:::

The set of all lines that stay inside the band is the set of all lines with $(\beta_0, \beta_1)$ in the ellipse, as @fig:nlm-working-hotelling shows for the spring. The **Working-Hotelling band** was given by Holbrook Working and Harold Hotelling in 1929 [@working1929].

::: figure fig:nlm-working-hotelling {fig=p2-nlm-working-hotelling width=1}
The spring data, the least squares line, the pointwise 95 percent intervals for the mean response (inner band) and the 95 percent Working-Hotelling band (outer band). Both bands are narrowest at $\bar x = 3$. The thin lines are drawn from points on the boundary of the confidence ellipse, and each of them stays inside the outer band.
:::

At $x = 3$, $q = 0.2$ and the half-widths are $3.182 \cdot 0.796 \cdot \sqrt{0.2} = 1.133$ for the pointwise interval and $4.371 \cdot 0.796 \cdot \sqrt{0.2} = 1.556$ for the band. At $x = 0$ and $x = 6$, $q = 1.1$, and they are $2.656$ and $3.648$. The band is wider by the factor $\frac{4.371}{3.182} = 1.37$ at every $x$.

## Computing

The function `Ellipse` of `linmodel` draws the boundary of the ellipse for $(\beta_i, \beta_j)$. Let $S$ be the $2 \times 2$ block of $s^2G$ for these two coefficients, $L$ its Cholesky factor, and $r = \sqrt{2F_{2, n-p, \alpha}}$. The map $\mathbf{w} \mapsto L\mathbf{w}$ sends the circle of radius $r$ onto the ellipse $\mathbf{u}^{\mathsf T}S^{-1}\mathbf{u} = r^2$, because $(L\mathbf{w})^{\mathsf T}(LL^{\mathsf T})^{-1}L\mathbf{w} = \lVert\mathbf{w}\rVert^2$.

The functions `Scheffe` and `WorkingHotelling` compute @eq:nlm-scheffe and the band. A test checks that the largest value of $\beta_1$ over the points of the ellipse is the upper end of Scheffé's interval for $\beta_1$.

::: check chk:nlm-ellipsoids
1. A model has $p = 3$, $n = 23$ and $F_{3, 20, 0.05} = 3.10$. Find the Scheffé multiplier, and compare it with $t_{20, 0.025} = 2.086$.
2. Why is the confidence ellipse of @ex:nlm-spring-ellipse long and thin?
3. Is the Working-Hotelling band at a single fixed $x$ wider or narrower than the pointwise interval?
:::
