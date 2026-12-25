---
title: Comparing several means
---

Lan's question is one of many like it. A doctor compares three treatments, an engineer compares four alloys, a teacher compares five ways to teach fractions. In each case $k$ groups of units get $k$ treatments, and we want to know whether the treatments change the mean response. S22 met experiments of this kind, and the reason to give the treatments at random.

## The model

Write $Y_{ij}$ for the response of unit $j$ in group $i$, with $i = 1, \ldots, k$ and $j = 1, \ldots, n_i$. The total number of units is $N = n_1 + \cdots + n_k$.

::: definition def:anova-one-way-model (One-way model)
The **one-way analysis of variance** model is
$$ Y_{ij} = \mu + \alpha_i + \varepsilon_{ij} , \qquad i = 1, \ldots, k , \quad j = 1, \ldots, n_i , $$ {#eq:anova-one-way}
where the errors $\varepsilon_{ij}$ are independent $\mathcal{N}(0, \sigma^2)$, and the parameters satisfy the side condition $\sum_i n_i\alpha_i = 0$. The number $\alpha_i$ is the **treatment effect** of group $i$, and $\mu_i = \mu + \alpha_i$ is the mean of group $i$.
:::

::: lean def:anova-one-way-model
:::

The group means $\mu_1, \ldots, \mu_k$ are $k$ free numbers. The model writes them with $k + 1$ parameters, so one condition is needed to fix $\mu$ and the $\alpha_i$. With the side condition, $\mu = \frac1N\sum_i n_i\mu_i$ is the weighted mean of the group means, and $\alpha_i = \mu_i - \mu$. The model assumes that the groups differ only in their means: the variance $\sigma^2$ is the same in all groups. @sec:anova-assumptions checks this.

The question of Lan is the null hypothesis
$$ H_0 : \alpha_1 = \cdots = \alpha_k = 0 , $$
that is, $\mu_1 = \cdots = \mu_k$. The alternative is that at least two means differ.

## The estimates

Write $\overline{Y}_{i\cdot} = \frac{1}{n_i}\sum_j Y_{ij}$ for the mean of group $i$ and $\overline{Y}_{\cdot\cdot} = \frac1N\sum_{i,j} Y_{ij}$ for the grand mean. The dot marks the index that is averaged. The sum $\sum_{i,j}(Y_{ij} - \mu_i)^2$ splits into $k$ sums, one for each group, and the sum for group $i$ is smallest when $\mu_i = \overline{Y}_{i\cdot}$. So the least squares estimates are
$$ \hat\mu_i = \overline{Y}_{i\cdot} , \qquad \hat\mu = \overline{Y}_{\cdot\cdot} , \qquad \hat\alpha_i = \overline{Y}_{i\cdot} - \overline{Y}_{\cdot\cdot} . $$
They satisfy the side condition, since $\sum_i n_i\overline{Y}_{i\cdot} = N\overline{Y}_{\cdot\cdot}$. Each $\hat\mu_i$ is unbiased, with the variance $\frac{\sigma^2}{n_i}$.

::: example ex:anova-lan-estimates (Lan's estimates)
Lan's harvests in kg are A: 20, 22, 19, 23, 21; B: 24, 26, 23, 25, 27; C: 22, 20, 24, 21, 23; D: 27, 24, 29, 26, 24. The group means are 21, 25, 22 and 26, and the grand mean is 23.5. The estimated effects are $\hat\alpha = (-2.5, 1.5, -1.5, 2.5)$, which add to 0.
:::

::: example ex:anova-unequal-groups (Groups of unequal size)
A teacher tries three methods on classes of 4, 8 and 12 pupils, with the mean scores 60, 66 and 72. The grand mean is $\frac{4 \cdot 60 + 8 \cdot 66 + 12 \cdot 72}{24} = 68$, not the plain mean 66 of the three group means. The effects are $\hat\alpha = (-8, -2, 4)$, and $4 \cdot (-8) + 8 \cdot (-2) + 12 \cdot 4 = 0$. The estimate of $\mu_1$ is the least precise, with the variance $\frac{\sigma^2}{4}$, three times that of $\hat\mu_3$.
:::

Other books use the side condition $\sum_i \alpha_i = 0$, which makes $\mu$ the plain mean of the $\mu_i$. For the teacher it gives $\mu = 66$ and the effects $(-6, 0, 6)$. The two conditions give the same group means $\mu_i$, and the test of $H_0$ below depends only on these. For equal groups the two conditions agree.

## Why not many t tests

Lan could compare the groups in pairs with the two-sample $t$ test of @prop:hyt-two-sample. With $k = 4$ there are $\binom42 = 6$ pairs. Each test has the level 0.05, but the chance that at least one of the six rejects is larger. This chance is the [[family-wise-error-rate|family-wise error rate]] of @def:hyt-fwer.

::: pitfall pit:anova-many-t-tests (Many t tests find differences that are not there)
We simulated 20000 data sets of four groups of 5 with equal means, and ran the six $t$ tests at the level 0.05 on each. At least one test rejected in 20.5 percent of the data sets. With ten groups and 45 pairs, the rate rose to 63 percent. The more groups, the surer we are to find a "difference".
:::

The six tests are dependent, since each group mean enters three of them, so the rate is below $1 - 0.95^6 = 0.26$. It is still four times the nominal level. The analysis of variance asks one question of all the data, with a test of the exact level $\alpha$. When it rejects, @sec:anova-contrasts says which means differ, with a control of the family-wise error rate.

::: check chk:anova-one-way
1. A study has 3 groups with 4, 6 and 10 units. Find $N$ and the number of parameters $\mu_1, \mu_2, \mu_3, \sigma^2$ of the model.
2. The group means are 10, 12 and 15. Find $\hat\mu$ and the $\hat\alpha_i$ with the side condition $\sum_i n_i\alpha_i = 0$.
3. Why is the side condition needed?
:::
