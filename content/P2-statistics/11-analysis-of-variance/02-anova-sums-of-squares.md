---
title: Sums of squares and the F test
---

The deviation of a response from the grand mean has two parts: the deviation of its group mean from the grand mean, and the deviation of the response from its group mean. @fig:anova-opening marks the two parts for one plot. Squaring and adding over all units gives three sums of squares, and they add up.

## The decomposition

::: definition def:anova-sums-of-squares (Sums of squares)
For the data of a one-way layout, the total, between-group and within-group sums of squares are
$$ \operatorname{SST} = \sum_{i,j} (Y_{ij} - \overline{Y}_{\cdot\cdot})^2 , \qquad \operatorname{SSB} = \sum_i n_i (\overline{Y}_{i\cdot} - \overline{Y}_{\cdot\cdot})^2 , \qquad \operatorname{SSW} = \sum_{i,j} (Y_{ij} - \overline{Y}_{i\cdot})^2 . $$
:::

::: lean def:anova-sums-of-squares
:::

$\operatorname{SSB}$ is the **between-group sum of squares**: it is large when the group means are far apart. $\operatorname{SSW}$ is the **within-group sum of squares**: it measures the scatter inside the groups, and $\frac{\operatorname{SSW}}{N - k}$ pools the $k$ sample variances, with the weights $n_i - 1$.

::: theorem thm:anova-decomposition (The decomposition of the sums of squares)
For any numbers $y_{ij}$, $\operatorname{SST} = \operatorname{SSB} + \operatorname{SSW}$.
:::

::: proof
Write $y_{ij} - \overline{y}_{\cdot\cdot} = (\overline{y}_{i\cdot} - \overline{y}_{\cdot\cdot}) + (y_{ij} - \overline{y}_{i\cdot})$ and square:
$$ \operatorname{SST} = \sum_{i,j}(\overline{y}_{i\cdot} - \overline{y}_{\cdot\cdot})^2 + \sum_{i,j}(y_{ij} - \overline{y}_{i\cdot})^2 + 2\sum_i (\overline{y}_{i\cdot} - \overline{y}_{\cdot\cdot}) \sum_j (y_{ij} - \overline{y}_{i\cdot}) . $$
The first sum is $\operatorname{SSB}$, since its term does not depend on $j$. The second is $\operatorname{SSW}$. In the last term the inner sum is $n_i\overline{y}_{i\cdot} - n_i\overline{y}_{i\cdot} = 0$ for each $i$.
:::

::: lean thm:anova-decomposition
:::

@fig:anova-decomposition shows the split for each of Lan's twenty plots. The squares of the lower parts add to $\operatorname{SSB} = 85$, and the squares of the upper parts add to $\operatorname{SSW} = 48$.

::: figure fig:anova-decomposition {fig=p2-anova-decomposition width=1}
The deviation $y_{ij} - \overline{y}_{\cdot\cdot}$ of each of Lan's twenty plots, drawn as a bar from the grand mean. The bar splits into the part $\overline{y}_{i\cdot} - \overline{y}_{\cdot\cdot}$ between the groups (from 0 to the dot) and the part $y_{ij} - \overline{y}_{i\cdot}$ within the group (from the dot to the end of the bar). The first part is the same for the five plots of a group.
:::

The identity has a geometric meaning. Put the $N$ responses into a vector $\mathbf{y}$ of $\mathbb{R}^N$. Let $\mathbf{m}$ be the vector that repeats each group mean $\overline{y}_{i\cdot}$ at the places of group $i$, and $\overline{y}_{\cdot\cdot}\mathbf{1}$ the vector of the grand mean. Then $\mathbf{y} - \overline{y}_{\cdot\cdot}\mathbf{1} = (\mathbf{m} - \overline{y}_{\cdot\cdot}\mathbf{1}) + (\mathbf{y} - \mathbf{m})$, the two parts are orthogonal, and the theorem is the theorem of Pythagoras (@fig:anova-geometry).

::: figure fig:anova-geometry {fig=p2-anova-geometry width=0.7}
The centred data vector $\mathbf{y} - \overline{y}_{\cdot\cdot}\mathbf{1}$, its projection $\mathbf{m} - \overline{y}_{\cdot\cdot}\mathbf{1}$ onto the treatment space, drawn as a plane, and the residual $\mathbf{y} - \mathbf{m}$, at a right angle. The squared lengths are $\operatorname{SST}$, $\operatorname{SSB}$ and $\operatorname{SSW}$.
:::

## The ANOVA table and the F test

::: definition def:anova-mean-square (Mean squares and the F statistic)
The **mean square** between groups is $\operatorname{MSB} = \frac{\operatorname{SSB}}{k - 1}$, and the mean square within groups is $\operatorname{MSW} = \frac{\operatorname{SSW}}{N - k}$. The $F$ statistic is $F = \frac{\operatorname{MSB}}{\operatorname{MSW}}$.
:::

::: lean def:anova-mean-square
:::

Each mean square is a sum of squares divided by its degrees of freedom. There are $k$ group means, tied by one linear relation to the grand mean, so $\operatorname{SSB}$ has $k - 1$ degrees of freedom. Each group of $n_i$ deviations adds to 0, so $\operatorname{SSW}$ has $\sum_i (n_i - 1) = N - k$. The degrees of freedom add up as the sums do: $(k - 1) + (N - k) = N - 1$. The **ANOVA table** lists, for each source of variation, the sum of squares, the degrees of freedom, the mean square and the $F$ statistic.

::: theorem thm:anova-f-null (The law of the F statistic)
Assume the model of @def:anova-one-way-model, with $1 < k < N$. Then

1. $\frac{\operatorname{SSW}}{\sigma^2} \sim \chi^2(N - k)$, and $\operatorname{SSW}$ is independent of the group means $\overline{Y}_{1\cdot}, \ldots, \overline{Y}_{k\cdot}$;
2. under $H_0$, $\frac{\operatorname{SSB}}{\sigma^2} \sim \chi^2(k - 1)$ and $F \sim F(k - 1, N - k)$.
:::

::: proof
Let $\mathbf{Y}$ be the vector of the responses, $\boldsymbol{\mu}$ its mean and $\mathbf{Z} = \frac{1}{\sigma}(\mathbf{Y} - \boldsymbol{\mu})$, a standard normal vector of $\mathbb{R}^N$. Let $V_T$ be the treatment space, spanned by the indicator vectors of the $k$ groups, of dimension $k$. Let $V_0$ be the line of $\mathbf{1}$, which lies in $V_T$. Let $P_T$ and $P_0$ be the projection matrices onto $V_T$ and $V_0$.

The projection of $\mathbf{y}$ onto $V_T$ is the vector $\mathbf{m}$ of the group means, since $\mathbf{y} - \mathbf{m}$ is orthogonal to each indicator: its entries add to 0 within each group. In the same way $P_0\mathbf{y} = \overline{y}_{\cdot\cdot}\mathbf{1}$. So $\operatorname{SSW} = \lVert (I - P_T)\mathbf{Y} \rVert^2$ and $\operatorname{SSB} = \lVert (P_T - P_0)\mathbf{Y} \rVert^2$. The matrix $P_T - P_0$ is the projection onto $L = V_T \cap V_0^\perp$, of dimension $k - 1$.

1. The mean $\boldsymbol{\mu}$ lies in $V_T$, so $(I - P_T)\mathbf{Y} = \sigma(I - P_T)\mathbf{Z}$. By @thm:sdist-projection-chi-squared with $P = P_T$, $\frac{\operatorname{SSW}}{\sigma^2} = \lVert (I - P_T)\mathbf{Z} \rVert^2 \sim \chi^2(N - k)$, and it is independent of $P_T\mathbf{Z}$. The group means are the entries of $P_T\mathbf{Y} = \boldsymbol{\mu} + \sigma P_T\mathbf{Z}$.
2. Under $H_0$, $\boldsymbol{\mu} = \mu\mathbf{1}$ lies in $V_0$, so $(P_T - P_0)\mathbf{Y} = \sigma(P_T - P_0)\mathbf{Z}$. The same theorem with the projection onto $L$ gives $\frac{\operatorname{SSB}}{\sigma^2} \sim \chi^2(k - 1)$. It is a function of the group means, so it is independent of $\operatorname{SSW}$ by part 1. Then $F = \frac{(\operatorname{SSB}/\sigma^2)/(k - 1)}{(\operatorname{SSW}/\sigma^2)/(N - k)}$ is the ratio of @def:sdist-f, and $\sigma$ cancels.
:::

::: lean thm:anova-f-null
:::

The **F test** rejects $H_0$ at the level $\alpha$ when $F > F_{k-1,N-k,\alpha}$, and its p-value is $\mathbb{P}(F' \ge F)$ for $F' \sim F(k - 1, N - k)$. The test is one-sided: differences between the means make $\operatorname{SSB}$ large, and nothing makes it small. @fig:anova-f-null compares simulated values of $F$ with the density.

::: figure fig:anova-f-null {fig=p2-anova-f-null width=0.8}
A histogram of 20000 values of $F$ for four groups of 5 normal values with equal means, simulated with a fixed seed, and the density of $F(3, 16)$. The shaded tail beyond $F_{3,16,0.05} = 3.239$ holds 5.0 percent of the simulated values.
:::

::: example ex:anova-lan-table (Lan's ANOVA table)
For Lan's data, $\operatorname{SSB} = 5\big((-2.5)^2 + 1.5^2 + (-1.5)^2 + 2.5^2\big) = 85$. The four groups have the sums of squared deviations 10, 10, 10 and 18, so $\operatorname{SSW} = 48$, and $\operatorname{SST} = 133$.

| Source | SS | df | MS | $F$ |
| --- | --- | --- | --- | --- |
| Between | 85 | 3 | 28.33 | 9.44 |
| Within | 48 | 16 | 3.00 | |
| Total | 133 | 19 | | |

$F = 9.44$ is far above $F_{3,16,0.05} = 3.239$, and the p-value is 0.0008. The fertilizers differ. The estimate of $\sigma$ is $s = \sqrt{\operatorname{MSW}} = 1.73$ kg.
:::

The table is the output of a short algorithm. Two passes over the data are safer than the formula $\operatorname{SST} = \sum y_{ij}^2 - N\overline{y}_{\cdot\cdot}^2$, which loses digits when the mean is large compared with the spread.

::: example ex:anova-cancellation (Lost digits)
Add $10^8$ to each of Lan's twenty values, as if a counter recorded them from a large start. The deviations do not change, so $\operatorname{SST} = 133$. In double precision, with the values added in order, the formula $\sum y_{ij}^2 - N\overline{y}_{\cdot\cdot}^2$ gives 128. The sum of the squares is near $2 \cdot 10^{17}$, where the gap between two doubles is 32. With $10^9$ in place of $10^8$ it gives 0. The two passes give 133 in both cases, since they square the deviations, which are small.
:::

::: algorithm alg:anova-one-way (One-way analysis of variance)
Input: groups $y_{i1}, \ldots, y_{in_i}$ for $i = 1, \ldots, k$, and a level $\alpha$.

1. Compute $N$, the group means $\overline{y}_{i\cdot}$ and the grand mean $\overline{y}_{\cdot\cdot}$.
2. In a second pass, add $n_i(\overline{y}_{i\cdot} - \overline{y}_{\cdot\cdot})^2$ to $\operatorname{SSB}$ and each $(y_{ij} - \overline{y}_{i\cdot})^2$ to $\operatorname{SSW}$.
3. Compute $\operatorname{MSB}$, $\operatorname{MSW}$ and $F$.
4. Return the table and the p-value $\mathbb{P}(F' \ge F)$, with the distribution function of $F$ from @alg:sdist-incomplete-beta.
:::

```go file=examples/P2/anova/anova.go region=oneway
// OneWay returns the one-way ANOVA table of k groups, which may differ in
// size: the rows "between", "within" and "total".
func OneWay(groups [][]float64) Table {
    k, n, sum := len(groups), 0, 0.0
    for _, g := range groups {
        n += len(g)
        for _, v := range g {
            sum += v
        }
    }
    grand := sum / float64(n)
    ssb, ssw, sst := 0.0, 0.0, 0.0
    for _, g := range groups {
        m := mean(g)
        ssb += float64(len(g)) * (m - grand) * (m - grand)
        for _, v := range g {
            ssw += (v - m) * (v - m)
            sst += (v - grand) * (v - grand)
        }
    }
    t := Table{{Source: "between", SS: ssb, DF: k - 1}, {Source: "within", SS: ssw, DF: n - k}}
    return finish(t, sst, n-1)
}
```

## Two groups

With two groups, the analysis of variance is the two-sample $t$ test.

::: proposition prop:anova-f-two-groups (F is t squared)
For $k = 2$, $F = T^2$, where $T$ is the pooled two-sample $t$ statistic of @prop:hyt-two-sample. The $F$ test and the two-sided $t$ test give the same p-value.
:::

::: proof
With $k = 2$, $\overline{y}_{\cdot\cdot} = \frac{n_1\overline{y}_{1\cdot} + n_2\overline{y}_{2\cdot}}{n_1 + n_2}$, so $\overline{y}_{1\cdot} - \overline{y}_{\cdot\cdot} = \frac{n_2}{N}(\overline{y}_{1\cdot} - \overline{y}_{2\cdot})$ and $\overline{y}_{2\cdot} - \overline{y}_{\cdot\cdot} = -\frac{n_1}{N}(\overline{y}_{1\cdot} - \overline{y}_{2\cdot})$. Then
$$ \operatorname{SSB} = \frac{n_1n_2^2 + n_2n_1^2}{N^2}(\overline{y}_{1\cdot} - \overline{y}_{2\cdot})^2 = \frac{(\overline{y}_{1\cdot} - \overline{y}_{2\cdot})^2}{\frac{1}{n_1} + \frac{1}{n_2}} . $$
$\operatorname{MSB} = \operatorname{SSB}$, and $\operatorname{MSW}$ is the pooled variance $s_p^2$ with $N - 2$ degrees of freedom. So $F = \frac{(\overline{y}_{1\cdot} - \overline{y}_{2\cdot})^2}{s_p^2(1/n_1 + 1/n_2)} = T^2$. If $T \sim t(N - 2)$, then $T^2 \sim F(1, N - 2)$, and $\mathbb{P}(T^2 \ge t^2) = \mathbb{P}(|T| \ge |t|)$.
:::

::: lean prop:anova-f-two-groups
:::

::: check chk:anova-sums-of-squares
1. Three groups of 4 have the means 5, 7 and 9 and the sample variances 2, 3 and 1. Find $\operatorname{SSB}$, $\operatorname{SSW}$ and $F$.
2. A study has $k = 4$ groups and $N = 30$ units. Find the degrees of freedom of the three rows of its ANOVA table.
3. Why does the $F$ test reject only for large values of $F$?
:::
