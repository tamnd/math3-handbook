---
title: Checking the assumptions
---

The $F$ test assumes that the errors are independent, normal and of one variance $\sigma^2$. The data can test the last two, not the first. This section shows how to look at them, which failures matter, and two tests that need less.

## Residuals

The residuals of the one-way model are $e_{ij} = Y_{ij} - \overline{Y}_{i\cdot}$, the data minus the fitted group means. Two plots check them (@fig:anova-residuals). A plot of $e_{ij}$ against the fitted value $\overline{Y}_{i\cdot}$ shows the spread of each group: the spreads should be similar. A [[quantile-quantile-plot|normal quantile plot]] of the pooled residuals should be near a line. For Lan's data the four groups have the variances 2.5, 2.5, 2.5 and 4.5, and the residuals look normal.

::: figure fig:anova-residuals {fig=p2-anova-residuals width=1}
Residuals against fitted values for two simulated designs with four groups of 15 (seed 5). Left: one variance, four similar bands. Right: the standard deviation grows with the mean, and the bands open like a funnel.
:::

A funnel, as on the right of @fig:anova-residuals, often goes with positive data whose spread grows with the level. A logarithm or a square root of the data can make the spreads equal.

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
