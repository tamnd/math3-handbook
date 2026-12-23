---
title: Contrasts and multiple comparisons
---

The $F$ test says that the fertilizers differ, not which ones. Lan's four fertilizers are built from two ingredients: A has neither, B has nitrogen, C has potash, and D has both. She wants the effect of nitrogen, the effect of potash, and the six differences between pairs. Each is a linear combination of the group means.

## Contrasts

::: definition def:anova-contrast (Contrast)
A **contrast** of the group means is $\psi = \sum_i c_i\mu_i$ with $\sum_i c_i = 0$. Its estimate is $\hat\psi = \sum_i c_i\overline{Y}_{i\cdot}$.
:::

::: lean def:anova-contrast
:::

Since $\sum_i c_i = 0$, a contrast does not depend on $\mu$: $\psi = \sum_i c_i\alpha_i$. The difference $\mu_2 - \mu_1$ is a contrast with $c = (-1, 1, 0, 0)$, and so is the effect of nitrogen, $\frac12(\mu_B + \mu_D) - \frac12(\mu_A + \mu_C)$. The group means are independent with the variances $\frac{\sigma^2}{n_i}$, so $\hat\psi$ is unbiased with the variance $\sigma^2\sum_i \frac{c_i^2}{n_i}$.

::: proposition prop:anova-contrast-interval (An interval for a contrast)
Under the model of @def:anova-one-way-model, with $s^2 = \operatorname{MSW}$,
$$ T = \frac{\hat\psi - \psi}{s\sqrt{\sum_i c_i^2/n_i}} \sim t(N - k) , $$
and $\hat\psi \pm t_{N-k,\alpha/2}\, s\sqrt{\sum_i c_i^2/n_i}$ is a confidence interval for $\psi$ of level $1 - \alpha$.
:::

::: proof
$\hat\psi$ is a linear function of the normal group means, so $U = \frac{\hat\psi - \psi}{\sigma\sqrt{\sum_i c_i^2/n_i}} \sim \mathcal{N}(0, 1)$. By @thm:anova-f-null, $V = \frac{(N - k)s^2}{\sigma^2} \sim \chi^2(N - k)$ and $V$ is independent of the group means, so of $U$. Then $T = \frac{U}{\sqrt{V/(N - k)}}$ has the law $t(N - k)$ of @def:sdist-t.
:::

::: lean prop:anova-contrast-interval
:::

## Orthogonal contrasts

Two contrasts $c$ and $d$ are orthogonal when $\sum_i \frac{c_id_i}{n_i} = 0$. For equal group sizes this is the usual orthogonality of $c$ and $d$.

::: proposition prop:anova-orthogonal-contrasts (Orthogonal contrasts split the sum of squares)
Under the normal model:

1. the estimates of two orthogonal contrasts are independent;
2. if $c^{(1)}, \ldots, c^{(k-1)}$ are pairwise orthogonal contrasts, then $\operatorname{SSB} = \sum_{l=1}^{k-1} \operatorname{SS}_l$, with $\operatorname{SS}_l = \frac{\hat\psi_l^2}{\sum_i (c^{(l)}_i)^2/n_i}$.
:::

::: proof
For a contrast $c$, let $\mathbf{v}_c$ be the vector of $\mathbb{R}^N$ with the entry $\frac{c_i}{n_i}$ at each place of group $i$. Then $\hat\psi_c = \mathbf{v}_c^{\mathsf T}\mathbf{Y}$. The vector $\mathbf{v}_c$ is constant on the groups, so it lies in $V_T$, and $\mathbf{v}_c^{\mathsf T}\mathbf{1} = \sum_i c_i = 0$, so it lies in the space $L$ of the proof of @thm:anova-f-null. Also $\mathbf{v}_c^{\mathsf T}\mathbf{v}_d = \sum_i \frac{c_id_i}{n_i}$.

1. $\operatorname{Cov}(\hat\psi_c, \hat\psi_d) = \sigma^2\mathbf{v}_c^{\mathsf T}\mathbf{v}_d = 0$. The pair is normal, so the estimates are independent (@thm:sdist-mvn-independence).
2. $\operatorname{SS}_l = \frac{(\mathbf{v}_l^{\mathsf T}\mathbf{Y})^2}{\lVert\mathbf{v}_l\rVert^2}$ is the squared length of the projection of $\mathbf{Y}$ onto the line of $\mathbf{v}_l$. The $k - 1$ orthogonal vectors $\mathbf{v}_l$ span $L$, of dimension $k - 1$. So the sum of the $\operatorname{SS}_l$ is the squared length of the projection onto $L$, which is $\operatorname{SSB}$.
:::

::: lean prop:anova-orthogonal-contrasts
:::

::: example ex:anova-factorial-contrasts (Nitrogen and potash)
With $n_i = 5$ and $s^2 = 3$, take the three orthogonal contrasts
$$ \text{nitrogen: } \tfrac12(-1, 1, -1, 1), \qquad \text{potash: } \tfrac12(-1, -1, 1, 1), \qquad \text{both: } \tfrac12(1, -1, -1, 1) . $$
The estimates are $\hat\psi = 4$, 1 and 0 kg, each with the standard error $\sqrt{3 \cdot 1/5} = 0.775$. The sums of squares are $\frac{16}{0.2} = 80$, 5 and 0, and they add to $\operatorname{SSB} = 85$. Nitrogen has $t = 5.16$ on 16 degrees of freedom. Potash has $t = 1.29$, and the two ingredients do not interact. Each sum of squares has one degree of freedom and gives its own $F$ test.
:::

## Many contrasts at once

Each interval of @prop:anova-contrast-interval has the level $1 - \alpha$, but a family of them does not. Three methods give intervals that hold at the same time.

*Bonferroni.* For $m$ contrasts fixed in advance, use $t_{N-k,\alpha/(2m)}$ in place of $t_{N-k,\alpha/2}$. By @prop:cint-bonferroni the family has the level at least $1 - \alpha$.

*Tukey.* For all $\binom{k}{2}$ differences of means with equal group sizes $n$, use the law of the studentized range. Let $Z_1, \ldots, Z_k$ be independent $\mathcal{N}(0, 1)$ and $V \sim \chi^2(\nu)$ independent of them. The law of $Q = \frac{\max_i Z_i - \min_i Z_i}{\sqrt{V/\nu}}$ is the studentized range law with the parameters $k$ and $\nu$, and $q_{k,\nu,\alpha}$ is its upper $\alpha$ point.

::: proposition prop:anova-tukey (Tukey's intervals) {lean="none: the quantile of the studentized range is defined by this law; the module has no law of the studentized range"}
For $k$ groups of $n$ units under the normal model, with $s^2 = \operatorname{MSW}$ and $\nu = k(n - 1)$,
$$ \mathbb{P}\Big(|(\overline{Y}_{i\cdot} - \overline{Y}_{j\cdot}) - (\mu_i - \mu_j)| \le q_{k,\nu,\alpha}\frac{s}{\sqrt n} \text{ for all } i < j\Big) = 1 - \alpha . $$
:::

::: proof
Let $Z_i = \frac{\sqrt n(\overline{Y}_{i\cdot} - \mu_i)}{\sigma}$, independent $\mathcal{N}(0, 1)$, and $V = \frac{\nu s^2}{\sigma^2} \sim \chi^2(\nu)$, independent of them by @thm:anova-f-null. The largest of the $|Z_i - Z_j|$ is $\max_i Z_i - \min_i Z_i$. So all the inequalities hold exactly when $Q \le q_{k,\nu,\alpha}$.
:::

The law of $Q$ has no closed form. Its distribution function is a double integral, which tables and programs compute numerically. These intervals are **Tukey's method**. For $k = 4$ and $\nu = 16$, $q_{4,16,0.05} = 4.046$.

*Scheffé.* For all contrasts at once, even those chosen after a look at the data, there is **Scheffé's method**.

::: theorem thm:anova-scheffe (Scheffé's intervals)
Under the normal model, with $s^2 = \operatorname{MSW}$ and $S^2 = (k - 1)F_{k-1,N-k,\alpha}$,
$$ \mathbb{P}\Big(|\hat\psi_c - \psi_c| \le S\, s\sqrt{\textstyle\sum_i c_i^2/n_i} \text{ for every contrast } c\Big) = 1 - \alpha . $$
:::

::: proof
Let $D_i = \overline{Y}_{i\cdot} - \mu_i$ and $\overline{D} = \frac1N\sum_i n_iD_i$. Since $\sum_i c_i = 0$, $\hat\psi_c - \psi_c = \sum_i c_iD_i = \sum_i \frac{c_i}{\sqrt{n_i}} \cdot \sqrt{n_i}(D_i - \overline{D})$. By the Cauchy-Schwarz inequality (@thm:cauchy-schwarz),
$$ (\hat\psi_c - \psi_c)^2 \le \Big(\sum_i \frac{c_i^2}{n_i}\Big) \sum_i n_i(D_i - \overline{D})^2 , $$
with equality for $c_i = n_i(D_i - \overline{D})$, which is a contrast. So
$$ \max_c \frac{(\hat\psi_c - \psi_c)^2}{s^2\sum_i c_i^2/n_i} = \frac{\sum_i n_i(D_i - \overline{D})^2}{s^2} = (k - 1)F^* , $$
where $F^*$ is the $F$ statistic of the data $Y_{ij} - \mu_i$. These data follow the model with all effects 0 and have the same $\operatorname{SSW}$. By @thm:anova-f-null, $F^* \sim F(k - 1, N - k)$. Every interval holds exactly when $F^* \le F_{k-1,N-k,\alpha}$.
:::

::: lean thm:anova-scheffe
:::

@fig:anova-scheffe draws the proof for three groups. The proof also shows that the $F$ test rejects $H_0$ exactly when some contrast has a Scheffé interval without 0.

::: figure fig:anova-scheffe {fig=p2-anova-scheffe width=0.6}
Scheffé's bound for $k = 3$ groups. The contrasts form a plane, and each statistic $\frac{\hat\psi_c - \psi_c}{\sigma\sqrt{\sum_i c_i^2/n_i}}$ is the projection of one vector $\mathbf{w}$ onto the direction of $c$. All projections are at most $\lVert\mathbf{w}\rVert$, and $\lVert\mathbf{w}\rVert^2$ is $\chi^2(2)$. The circle of radius $\sqrt{\chi^2_{2,0.05}} = 2.45$ bounds all directions at once.
:::

::: example ex:anova-lan-pairs (Lan's six differences)
The standard error of a difference is $s\sqrt{2/5} = 1.095$ kg. The half widths of the 95 percent intervals are $t_{16,0.025} \cdot 1.095 = 2.32$ for one interval with no correction, $3.30$ for Bonferroni with $m = 6$, $\frac{4.046}{\sqrt2} \cdot 1.095 = 3.13$ for Tukey and $\sqrt{3 \cdot 3.239} \cdot 1.095 = 3.41$ for Scheffé. The differences $B - A = 4$, $D - A = 5$ and $D - C = 4$ exceed all of them. $B - C = 3$ is significant only without a correction (@fig:anova-contrasts).
:::

::: figure fig:anova-contrasts {fig=p2-anova-contrasts width=1}
The six differences of Lan's means with 95 percent intervals: unadjusted $t$, Bonferroni, Tukey and Scheffé, from left to right in each group. The vertical line is 0. For pairs of means, Tukey's intervals are the shortest of the three simultaneous methods.
:::

For the pairs of means Tukey's method is the best of the three. Bonferroni wins for a few contrasts fixed in advance. Scheffé pays for its generality, but it is the only one of the three that allows contrasts chosen after a look at the data.

::: example ex:anova-lan-holm (Holm's procedure on the six pairs)
If Lan wants tests and not intervals, the [[holm-procedure|Holm procedure]] of @alg:hyt-holm rejects more than Bonferroni and keeps the family-wise level. The six $t$ statistics on 16 degrees of freedom have the two-sided p-values 0.0003 for $D - A$, 0.0022 for $B - A$ and $D - C$, 0.015 for $B - C$, and 0.37 for $C - A$ and $D - B$. Holm compares them in order with $\frac{0.05}{6}$, $\frac{0.05}{5}$, $\frac{0.05}{4}$, $\frac{0.05}{3}$ and $\frac{0.05}{2}$. The first four are below their bounds, and $0.37 > 0.025$ stops the procedure. So Holm also finds $B - C$, which the intervals of @ex:anova-lan-pairs miss. The price is that Holm gives no interval for each difference.
:::

::: pitfall pit:anova-data-snooping (Contrasts chosen after a look at the data)
Lan sees that $B$ and $D$ are high and tests $\frac12(\mu_B + \mu_D) - \frac12(\mu_A + \mu_C)$ with a plain $t$ interval. The contrast was chosen because it is large, so its interval has less than the stated coverage. For a contrast found in the data, use Scheffé's interval.
:::

::: check chk:anova-contrasts
1. Is $c = (1, 1, -2)$ a contrast? Is it orthogonal to $(1, -1, 0)$ when $n_1 = n_2 = n_3$?
2. With $k = 3$, $n_i = 4$ and $s^2 = 2$, find the standard error of $\hat\mu_1 - \hat\mu_2$.
3. With $k = 4$ and $N - k = 16$, which multiplier is larger: $t_{16,0.05/12} = 3.008$ or $\sqrt{3F_{3,16,0.05}} = 3.117$? Which method uses it?
:::
