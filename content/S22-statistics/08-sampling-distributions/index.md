---
title: "Samples vary: sampling distributions"
---

In a large school, 40% of the students walk to school. Thirty students of a class do not know this number. Each of them asks a random sample of 25 students of the school, and finds the proportion of walkers in the sample. @fig:sdi-opening shows the 30 results of a simulation of this class.

::: figure fig:sdi-opening {fig=s22-sdi-opening width=1}
Thirty sample proportions, each from a random sample of 25 students. The dashed line is the proportion 0.4 of the whole school.
:::

Only six of the thirty samples give 0.40 exactly. The others give numbers from 0.20 to 0.56. No student did anything wrong: a random sample is the result of chance, so the number that it gives is the result of chance too. But the results are not wild. Most of them lie between 0.28 and 0.48, and they pile up near the true value. How far from the truth can the number of one sample be? In this chapter we answer this question with the probability of S21. The answer is the base of Chapters 9 and 10.

::: note {for=teachers}
Section 1 separates the parameter of a population from a statistic of a sample. Section 2 lets the students see sampling variation in a simulation with coins or a spreadsheet, and defines the sampling distribution. Section 3 proves that the variance of a sum of independent random variables is the sum of the variances, and gets the standard error $\sqrt{p(1 - p)/n}$ of a sample proportion. Section 4 does the same for a sample mean. Section 5 states the central limit theorem without proof and checks it with exact computations. The most common error is to mix up the SD of the data with the standard error of a statistic. Ask each time: "the spread of what?"
:::

## Goals

After this chapter you can:

1. tell a parameter from a statistic, and say which numbers of a study are which;
2. simulate the sampling distribution of a sample proportion, with coins or a spreadsheet, and describe its centre, spread and shape;
3. prove that a sample proportion has the expected value $p$ and the standard error $\sqrt{p(1 - p)/n}$, and that a sample mean has the expected value $\mu$ and the standard error $\frac{\sigma}{\sqrt{n}}$;
4. use the square root law to say how the error changes with the size of the sample;
5. use the normal curve to find the chance that a sample proportion or a sample mean falls in a given interval.

## What you need

From S13 you need [[population|populations]], [[sample-of-population|samples]], [[random-sample|random samples]] and [[sampling-variation|sampling variation]], and [[histogram|histograms]]. From S21 you need random variables, the [[expected-value|expected value]], the linearity of expectation, the variance and the standard deviation of a random variable, independent events and the binomial distribution. From Chapter 3 you need the mean $\mu$ and the SD $\sigma$ of a list, with the divisor $n$. From Chapter 4 you need the normal curve and the area $\Phi(z)$ to the left of $z$. In particular, the area between $-1.96$ and 1.96 is 0.95.
