---
title: Summary
---

- The one-way model writes the response of unit $j$ in group $i$ as $\mu + \alpha_i + \varepsilon_{ij}$ with normal errors of one variance. Many $t$ tests between pairs inflate the family-wise error (@def:anova-one-way-model, @pit:anova-many-t-tests).
- The total sum of squares splits into the parts between and within the groups, by orthogonality (@thm:anova-decomposition).
- Under $H_0$ the ratio $F = \frac{\operatorname{MSB}}{\operatorname{MSW}}$ has the law $F(k - 1, N - k)$, by two orthogonal projections. For two groups $F = t^2$ (@thm:anova-f-null, @prop:anova-f-two-groups).
- $\mathbb{E}[\operatorname{MSB}] = \sigma^2 + \frac{1}{k - 1}\sum_i n_i\alpha_i^2$, which explains the power of the test. A test that does not reject does not show equal means (@thm:anova-expected-mean-squares, @pit:anova-no-difference).
- A contrast has a $t$ interval. Orthogonal contrasts split $\operatorname{SSB}$ into independent parts. Bonferroni, Tukey and Scheffé give simultaneous intervals, and only Scheffé's allow contrasts chosen from the data (@prop:anova-contrast-interval, @prop:anova-orthogonal-contrasts, @prop:anova-tukey, @thm:anova-scheffe).
- A balanced two-way layout splits into main effects, interaction and error, each with its own $F$ test (@thm:anova-two-way-decomposition). Unbalanced layouts need model comparisons (@pit:anova-unbalanced).
- Blocks remove the variation between similar units from the error. The paired $t$ test is a block analysis with two treatments (@def:anova-block-design, @prop:anova-paired-as-block).
- Unequal variances with unequal group sizes distort the level of the $F$ test. The Kruskal-Wallis test and the permutation $F$ test need less (@sec:anova-assumptions).
- Every $F$ test of the chapter compares two nested linear models (@prop:anova-nested-models).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\overline{Y}_{i\cdot}$ | the mean of the responses in group $i$ | @sec:anova-one-way |
| $\alpha_i$ | the treatment effect of group $i$ | @sec:anova-one-way |
| $\operatorname{SST}$ | the total sum of squares about the grand mean | @sec:anova-sums-of-squares |
| $\operatorname{SSB}$ | the sum of squares between the groups | @sec:anova-sums-of-squares |
| $\operatorname{SSW}$ | the sum of squares within the groups | @sec:anova-sums-of-squares |
| $\operatorname{MSB}$ | the mean square between the groups, $\operatorname{SSB}/(k - 1)$ | @sec:anova-sums-of-squares |
| $\operatorname{MSW}$ | the mean square within the groups, $\operatorname{SSW}/(N - k)$ | @sec:anova-sums-of-squares |
| $\psi$ | a contrast of the group means, a combination $\sum_i c_i\mu_i$ with $\sum_i c_i = 0$ | @sec:anova-contrasts |
| $q_{k,\nu,\alpha}$ | the upper $\alpha$ point of the studentized range law | @sec:anova-contrasts |
| $\gamma_{ij}$ | the interaction of the cell $(i, j)$ of a two-way layout | @sec:anova-two-way |
