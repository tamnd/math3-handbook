---
title: "z-scores and percentiles"
---

Lan has 70 points in a maths test and 80 points in an English test. Which result is better? The raw numbers do not tell us. The two tests have different scales, and the class did better on one of them. @fig:zsc-opening shows the scores of the whole class, a list that we invented for this chapter.

::: figure fig:zsc-opening {fig=s22-zsc-opening width=0.95}
The invented scores of a class of 20 in two tests. (a) Maths: the mean is 60 and the standard deviation is 10. (b) English: the mean is 72 and the standard deviation is 4. Lan's score is the coloured dot in each test.
:::

In maths, Lan is 10 points above the mean, that is one standard deviation above it. In English, Lan is 8 points above the mean, that is two standard deviations above it. Measured in standard deviations, the English result is better. Only two pupils in the class have 80 or more in English, but four have 70 or more in maths. This chapter turns each value into a count of standard deviations, the z-score. With the normal curve of Chapter 4, a z-score also tells us what percent of a list lies below a value.

::: note {for=teachers}
Section 1 defines the z-score and proves that the z-scores of a list have the mean 0 and the standard deviation 1. Section 2 proves what a change of units does to a z-score, and compares values from two lists. Section 3 finds percents of a normal list with $\Phi$. Section 4 defines percentile ranks and percentiles for data and for a normal curve, and reads the table of Chapter 4 backwards. It ties the quartiles of the normal curve to the box plots of S13. Section 5 uses the quartiles and the normal percentile plot to judge whether a list is close to normal. Students often confuse the percentile rank 80 with a score of 80%. Ask each time: "80 percent of what?"
:::

## Goals

After this chapter you can:

1. find the z-score of a value and turn a z-score back into a value;
2. prove that the z-scores of a list have the mean 0 and the standard deviation 1, and say what a change of units does to them;
3. compare values from two lists with their z-scores, and say when this comparison is fair;
4. find the percent of a normal list below, above or between given values;
5. find percentile ranks and percentiles of data and of a normal curve, and use the quartiles $\mu \pm 0.674\sigma$;
6. judge whether a list is close to normal with its quartiles and with a normal percentile plot.

## What you need

From Chapter 3 you need the mean $\bar{x}$ and the standard deviation $\sigma$ of a list, with the divisor $n$. From Chapter 4 you need the function $\Phi$, its table and its rules (@def:nor-cdf, @prop:nor-rules), and the areas under any normal curve (@thm:nor-any). From S13 you need the [[quartile|quartiles]], the [[interquartile-range|interquartile range]] and the [[box-plot|box plot]]. From S20 you need the rules for sums (@prop:sig-constant, @prop:sig-factor, @prop:sig-add).
