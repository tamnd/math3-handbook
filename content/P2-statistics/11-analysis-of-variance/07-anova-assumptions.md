---
title: Checking the assumptions
---

The $F$ test assumes that the errors are independent, normal and of one variance $\sigma^2$. The data can test the last two, not the first. This section shows how to look at them, which failures matter, and two tests that need less.

## Residuals

The residuals of the one-way model are $e_{ij} = Y_{ij} - \overline{Y}_{i\cdot}$, the data minus the fitted group means. Two plots check them (@fig:anova-residuals). A plot of $e_{ij}$ against the fitted value $\overline{Y}_{i\cdot}$ shows the spread of each group: the spreads should be similar. A [[quantile-quantile-plot|normal quantile plot]] of the pooled residuals should be near a line. For Lan's data the four groups have the variances 2.5, 2.5, 2.5 and 4.5, and the residuals look normal.

::: figure fig:anova-residuals {fig=p2-anova-residuals width=1}
Residuals against fitted values for two simulated designs with four groups of 15 (seed 5). Left: one variance, four similar bands. Right: the standard deviation grows with the mean, and the bands open like a funnel.
:::

A plot can be backed by a test. Levene's test is the one-way analysis of variance of the absolute residuals $|e_{ij}|$. If one group has a larger spread, its absolute residuals have a larger mean, and $F$ is large. The test needs no new theory, and the $F$ law of its statistic is only approximate, since the $|e_{ij}|$ are not normal.

::: example ex:anova-levene (Levene's test on the two panels)
In the left panel of @fig:anova-residuals the mean absolute residuals of the four groups are 0.80, 0.58, 0.74 and 0.86, and $F = 0.76$ on 3 and 56 degrees of freedom, with $p = 0.52$. In the right panel they are 0.40, 0.58, 1.11 and 1.71, and $F = 8.08$, with $p = 0.0001$. The test agrees with the eye. For Lan's data the means are 1.2, 1.2, 1.2 and 1.6, and $F = 0.24$ with $p = 0.87$: no sign of unequal spreads.
:::

A funnel, as on the right of @fig:anova-residuals, often goes with positive data whose spread grows with the level. A logarithm or a square root of the data can make the spreads equal. Near the mean $\mu_i$ of a group, $\log y \approx \log\mu_i + \frac{y - \mu_i}{\mu_i}$, so $\log Y$ has the standard deviation about $\frac{\sigma_i}{\mu_i}$, as in the delta method of @prop:sdist-delta-method. If $\sigma_i$ is proportional to $\mu_i$, the logarithm makes the spreads nearly equal.

::: example ex:anova-log (A logarithm removes the funnel)
In the right panel of @fig:anova-residuals the group standard deviations are 0.49, 0.74, 1.32 and 2.25, with the largest 4.6 times the smallest. After the logarithm they are 0.243, 0.221, 0.258 and 0.293, within a factor 1.3. The analysis of variance of $\log Y$ compares the ratios of the group means, not their differences.
:::

## Which failures matter

*Normality.* The group means are near normal for moderate $n_i$ by the central limit theorem, and the $F$ test keeps its size near $\alpha$ for most laws without heavy tails.

*Equal variances.* The test depends on this more, and most when the group sizes differ. The table gives the size of the 5 percent $F$ test for three groups with the standard deviations 1, 2 and 4, by simulation (seed 7, 20000 runs).

| group sizes | 10, 10, 10 | 20, 10, 5 | 5, 10, 20 |
|---|---|---|---|
| size | 0.071 | 0.256 | 0.010 |

With equal sizes the size is near 0.05. When the small group has the large variance, $\operatorname{MSW}$ is too small and the test rejects five times too often. When the large group has the large variance, the test is too cautious. For two groups, Welch's interval of @prop:cint-welch does not assume equal variances, and there are versions of it for $k$ groups.

*Independence.* Nothing in the residual plots can show a common cause that moves the units of one group together. Randomization is the protection, as in @sec:anova-blocks.

## Tests that need less

The [[kruskal-wallis-test|Kruskal-Wallis test]] of @def:perm-kruskal-wallis replaces the data by their ranks in the pooled sample. Its null law is the same for every continuous law. A [[permutation-test|permutation test]] keeps the $F$ statistic and finds its null law from the data: under $H_0$ the units are [[exchangeable|exchangeable]], so the group labels can be shuffled. By @thm:perm-exact-level the test has the exact level $\alpha$ under this hypothesis.

::: example ex:anova-lan-ranks (Lan's data by ranks)
The twenty harvests have midranks from 1 to 20. The mean ranks of the four groups are 4.7, 14.3, 7.0 and 16.0 (@fig:anova-ranks). The Kruskal-Wallis statistic is $H = 12.94$, and the $\chi^2(3)$ law gives $p = 0.005$. The permutation test of $F$ with $10\,000$ random shuffles (seed 1) gives $p = 0.0014$, near the $F$ test's $0.0008$. All three tests find a difference.
:::

::: figure fig:anova-ranks {fig=p2-anova-ranks width=1}
Lan's harvests (left) and their midranks in the pooled sample (right), by fertilizer. The bars are the group means and the mean ranks, and the dashed lines are the grand mean 23.5 and the mean rank 10.5.
:::

For normal data the rank test loses little power against the $F$ test. For heavy tails it can win. The permutation test keeps the $F$ statistic, so it has the power of the $F$ test for normal data and the exact level for any exchangeable data.

::: check chk:anova-assumptions
1. The group standard deviations are 2, 2, 2 and 8 with sizes 20, 20, 20 and 5. Is the $F$ test likely too liberal or too cautious?
2. Why does a permutation test of $F$ not need normal errors?
3. Name one failure of the assumptions that no residual plot can find.
:::
