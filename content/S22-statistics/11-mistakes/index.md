---
title: "Mistakes with statistics"
---

In the autumn of 1973, 4526 people applied to the six largest departments of the graduate school of the University of California at Berkeley. Of the 2691 men, 44.5% were admitted. Of the 1835 women, only 30.4% were admitted [@bickel1975]. A difference of 14 percentage points looks like strong evidence that the departments preferred men. But each department decided on its own applicants. So we must look at the departments one at a time.

::: figure fig:mis-opening {fig=s22-mis-opening width=1}
The admission rates of men (hollow points) and of women (filled points) in the six largest departments of Berkeley in 1973 [@bickel1975]. The dashed lines are the rates over all six departments together.
:::

@fig:mis-opening shows the rates of each department. In four of the six departments, women had the higher rate. In department A, 82% of the women were admitted and only 62% of the men. So the comparison of the totals points one way, and the comparison inside the departments points the other way, or shows almost no difference. Both comparisons use the same true counts. This chapter explains how that can happen. It also collects other common ways in which correct numbers lead to wrong conclusions, with a proof of why each one misleads.

::: note {for=teachers}
Each section starts from a mistake that students can find in newspapers, and then proves a short statement that explains it. The proofs use only weighted means, the rules of chance of S21 and the algebra of fractions. The Berkeley data are real; the other data sets are invented and marked as invented. Chapters 7 and 10 give the theory of regression and of tests; this chapter looks at the ways in which they are misread.
:::

## Goals

After this chapter you can:

1. find a cut axis or a pictogram in a graph, and compute how much it makes a change look larger;
2. explain Simpson's paradox with the formula for a rate as a weighted mean, and compare groups with equal weights;
3. tell a correlation or a sequence in time from a cause, and explain regression to the mean;
4. explain why a significant result can come from a true null hypothesis more often than the level $\alpha$ suggests, and correct the level for many tests;
5. tell a change in percentage points from a percent change, and combine successive percent changes.

## What you need

From Chapter 1 you need [[confounding-variable|confounding variables]] (@def:sty-confounding), the rate of a group as a weighted mean (@prop:sty-rate-mix) and [[randomized-controlled-experiment|randomized controlled experiments]] (@def:sty-rce). From Chapter 2 you need the [[weighted-mean|weighted mean]] (@def:dst-weighted). From Chapter 6 you need correlation and cause (@sec:crr-cause), and from Chapter 7 the [[regression-effect|regression effect]] (@def:lsl-regression-effect). From Chapter 10 you need the [[p-value-school|p-value]] and the [[significance-level-school|significance level]] (@def:tst-pvalue, @def:tst-level). From S21 you need the [[base-rate|base rate]] (@ex:bay-table), the probability of a union (@prop:eql-at-most) and [[percent-change|percent change]] from S9.
