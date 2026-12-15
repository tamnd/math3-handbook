---
title: Exercises
---

::: exercise exr:cfi-margin {level=1}
A random sample of 200 phones from a factory finds 30% with a scratch. Find the estimated standard error, the 95% margin of error and the 95% confidence interval for the proportion of all phones with a scratch.
:::

::: exercise exr:cfi-read {level=1}
A report says "41% of the students walk to school, with a margin of error of 4 points at 95%". Give the 95% confidence interval, and the value of $\hat{p}$.
:::

::: exercise exr:cfi-levels {level=1}
A poll of 900 people finds $\hat{p} = 0.64$. Find the margins of error at 90% and at 99%.
:::

::: exercise exr:cfi-mean-large {level=1}
A random sample of 225 bags of flour has the mean mass 1003 g and the SD 15 g. Find the 95% confidence interval for the mean mass of all bags.
:::

::: exercise exr:cfi-size-4 {level=1}
How many people must a poll ask for a 95% margin of error of at most 4 points, for every $p$?
:::

::: exercise exr:cfi-t-small {level=1}
A sample of 10 values from a normal population has $\bar{x} = 20$ and $s = 3$. Find the 95% confidence interval for $\mu$ with $t^{*}$.
:::

::: exercise exr:cfi-true-false {level=2}
A 95% confidence interval for the proportion of all voters who support a law is 0.46 to 0.52. Say whether each sentence is right, and correct the wrong ones. (a) 95% of the voters support the law with a chance between 46% and 52%. (b) The method gives an interval that contains the true proportion for 95% of all samples. (c) There is a 95% chance that the next poll gives a value from 0.46 to 0.52. (d) The interval shows that less than half of the voters support the law.
:::

::: exercise exr:cfi-90-size {level=2}
How many people must a poll ask for a 90% margin of error of at most 3 points? Compare with the 1068 people for 95%.
:::

::: exercise exr:cfi-halve {level=2}
A poll of 600 people gives a margin of error of 4 points. How many people give a margin of 2 points? Of 1 point?
:::

::: exercise exr:cfi-small-t {level=2}
A sample of 20 runners has the mean time 52 minutes and $s = 6$ minutes. Find the 95% interval for the mean time with $t^{*}$, and with $z^{*}$. Which interval should you report, and why?
:::

::: exercise exr:cfi-mean-size {level=2}
The SD of the heights of adults is about 12 cm. How many adults must a study measure for a 95% margin of error of 2 cm for the mean height? Use $\frac{1.96\sigma}{\sqrt{n}} \le 2$.
:::

::: exercise exr:cfi-count-misses {level=2}
Twenty students each compute a 95% interval from their own random sample. Find the chance that all twenty intervals contain $p$. Use $0.95^{20} \approx 0.358$.
:::

::: exercise exr:cfi-bias {level=2}
A website asks its readers to vote on a question, and 12000 readers answer. 70% say yes. The website reports a margin of error of 0.8 points. Explain why the margin of error says almost nothing here.
:::

::: exercise exr:cfi-unbiased-small {level=2}
A population has three members, with the values 1, 3 and 5. List the 9 samples of size 2 drawn with replacement, compute $s^2$ for each, and check that the mean of the nine values of $s^2$ is $\sigma^2$.
:::

::: exercise exr:cfi-spreadsheet-99 {level=2}
Change the spreadsheet of Section 3 so that it computes 99% intervals. Which cell changes, and about what proportion of correct intervals do you expect?
:::

::: exercise exr:cfi-diff-hospital {level=2}
In a random sample of 200 patients of hospital A, 30 have a side effect of a medicine. In an independent random sample of 300 patients of hospital B, 33 have it. Find the 95% confidence interval for $p_A - p_B$. Do the data show a difference between the hospitals?
:::

::: exercise exr:cfi-divisor-n {level=3}
Let $v = \frac{1}{n}\sum_i (X_i - \bar{x})^2$, with the divisor $n$. Use @thm:cfi-variance-unbiased to find $E(v)$ and the bias of $v$ as an estimate of $\sigma^2$. What happens to the bias as $n$ grows?
:::

::: exercise exr:cfi-quarter-check {level=3}
Without the lemma, show from $(2p - 1)^2 \ge 0$ that $4p(1 - p) \le 1$. Then show that the margin $1.96\sqrt{\frac{\hat{p}(1 - \hat{p})}{n}}$ is at most $\frac{0.98}{\sqrt{n}}$.
:::

::: exercise exr:cfi-length {level=3}
Prove that the length of the 95% interval for a proportion is $3.92\sqrt{\frac{\hat{p}(1 - \hat{p})}{n}}$, and that for a fixed $\hat{p}$ four times the sample gives half the length.
:::

::: exercise exr:cfi-both {level=3}
Two independent studies each compute a 95% interval, for two different parameters. Find the chance that both intervals are correct. How high must the level of each interval be for a chance of 0.95 that both are correct?
:::

::: exercise exr:cfi-zero {level=3}
In a sample of 20, no member has the property, so $\hat{p} = 0$. What interval does @def:cfi-proportion-interval give? Explain why this interval is of no use, and which rule of the chapter warns about it.
:::

::: exercise exr:cfi-overlap {level=3}
Two independent samples give 95% intervals $\hat{p}_1 \pm m_1$ and $\hat{p}_2 \pm m_2$. Prove that if the two intervals do not overlap, then the 95% interval for $p_1 - p_2$ of @def:cfi-difference-interval does not contain 0. Use @fig:cfi-two to show that the converse is false.
:::

::: exercise exr:cfi-wilson {level=4 source=wilson1927}
Instead of putting $\hat{p}$ into the standard error, keep $p$. Prove that the set of all $p$ from 0 to 1 with $|\hat{p} - p| \le 1.96\sqrt{\frac{p(1 - p)}{n}}$ is an interval, and find its ends by solving a quadratic inequality in $p$. Compute the interval for $\hat{p} = 0$ and $n = 20$, and compare with @exr:cfi-zero.
:::

::: exercise exr:cfi-gosset {level=4 source=student1908}
With a computer, simulate 10000 samples of size 5 from a normal population with $\mu = 0$ and $\sigma = 1$. For each sample, compute $\bar{x}$ and $s$, and check whether $\bar{x} \pm 1.96\frac{s}{\sqrt5}$ contains 0, and whether $\bar{x} \pm 2.776\frac{s}{\sqrt5}$ contains 0. What proportions do you find? Explain the result.
:::

## Talk about it

1. Explain to a friend in your own words what "we are 95% confident that $p$ is between 0.489 and 0.551" means. Use the fifty intervals of @fig:cfi-fifty.
2. A town of 20000 and a country of 80 million need the same sample for the same margin of error. Why is this true, and why do people find it strange?
3. Project. Find a published poll in a newspaper or on the website of a polling company, with its sample size and its margin of error. Check the margin with the formula of this chapter. Then find the result of the election or the later official count, and see whether the interval contained it.
