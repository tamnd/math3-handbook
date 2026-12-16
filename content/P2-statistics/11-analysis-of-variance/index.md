---
title: "The analysis of variance"
---

Lan tests four fertilizers on a field of 20 plots. Each fertilizer goes to 5 plots chosen at random, and she weighs the harvest of each plot in kilograms. @fig:anova-opening shows her data. The four group means differ: 21, 25, 22 and 26 kg. But the plots within a group also differ, by a few kilograms. Are the differences between the means larger than the scatter within the groups would make by chance?

::: figure fig:anova-opening {fig=p2-anova-opening width=1}
Lan's harvests, in kg, for the fertilizers A to D, with 5 plots each. The short bars are the group means, and the dashed line is the grand mean 23.5. For the marked plot of group D, the deviation $29 - 23.5 = 5.5$ splits into the part $26 - 23.5 = 2.5$ between the groups and the part $29 - 26 = 3$ within the group.
:::

Chapter 6 compared two means with a $t$ test. With four groups there are six pairs, and six tests at the level 0.05 reject a true hypothesis much more often than 5 percent of the time. The analysis of variance answers the question with one test. It splits the variation of the data into a part between the groups and a part within the groups, and compares the two with the $F$ law of Chapter 2. The same split, with more parts, handles two factors at once and designs with blocks.

The chapter first builds the one-way model, the decomposition of the sums of squares and the $F$ test, with a proof by orthogonal projections. It then computes the mean of each mean square, which explains the power of the test. Contrasts and three methods of multiple comparison say which means differ. Two-way layouts and blocks follow, then checks of the assumptions, and finally the analysis of variance as a regression on indicator columns.

## Goals

After this chapter you can:

- write the one-way model, split the total sum of squares into the parts between and within groups, and fill an ANOVA table;
- prove that the $F$ statistic has the law $F(k - 1, N - k)$ under the null hypothesis, and compute the mean squares under the alternative;
- estimate contrasts, and give simultaneous intervals by the methods of Bonferroni, Tukey and Scheffé;
- analyse a balanced two-way layout with interaction and a randomized block design;
- check the assumptions with residuals, and see the analysis of variance as a comparison of two nested linear models.

## Prerequisites

From Chapter 2 you need the $F$ and $t$ laws (@def:sdist-f, @def:sdist-t) and the laws of projections of normal vectors (@thm:sdist-projection-chi-squared, @cor:sdist-independent-projections). From Chapter 5 you need Bonferroni's intervals (@prop:cint-bonferroni) and the paired interval (@prop:cint-paired). From Chapter 6 you need tests, power and the two-sample $t$ test (@def:hyt-power-function, @prop:hyt-two-sample, @def:hyt-fwer). From Chapter 10 you need the linear model and its normal theory (@def:ols-linear-model, @def:ols-hat-matrix, @thm:ols-normal-inference). From A1 you need the Cauchy-Schwarz inequality (@thm:cauchy-schwarz). The points $t_{k,\alpha}$ and $F_{m,n,\alpha}$ are in the tables at the end of the volume (@sec:p2-tables).
