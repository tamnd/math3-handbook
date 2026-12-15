---
title: "Is the list close to normal?"
---

The methods of @sec:zsc-percents and @sec:zsc-percentiles assume that the list is close to normal. Chapter 4 gave a first test with the percents within one and two standard deviations of the mean. Here we add two more tests: the quartiles, and a plot of the whole list against the normal percentiles.

## The test of the quartiles

For a normal list with the mean $\bar{x}$ and the standard deviation $\sigma$, @sec:zsc-percentiles gives the median $\bar{x}$ and the quartiles $\bar{x} \pm 0.674\sigma$. So compare three pairs of numbers: the median of the list with $\bar{x}$, and the quartiles of the list with $\bar{x} - 0.674\sigma$ and $\bar{x} + 0.674\sigma$. For a list that is close to normal, each pair is close. Also the two halves of the box, from $Q_1$ to the median and from the median to $Q_3$, are close in length.

::: example ex:zsc-check-heights (The heights pass)
The 20 heights of @ex:nor-heights have the mean 170.5 cm and the standard deviation 7.41 cm. The normal values are $170.5 - 0.674 \cdot 7.41 = 165.5$, 170.5 and $170.5 + 0.674 \cdot 7.41 = 175.5$. By the rule of S13, the list has $Q_1 = 165.5$, the median 170 and $Q_3 = 175$. The three pairs differ by at most 0.5 cm, less than a tenth of the standard deviation (@fig:zsc-check (a)).
:::

::: example ex:zsc-check-waits (The waiting times fail)
The 20 waiting times of @ex:nor-waits are 2, 3, 3, 4, 4, 5, 5, 5, 6, 6, 7, 8, 9, 10, 12, 14, 17, 21, 26, 33 minutes. They have the mean 10 and the standard deviation 8.15. The normal values are $10 - 0.674 \cdot 8.15 = 4.5$, 10 and $10 + 0.674 \cdot 8.15 = 15.5$.

The lower half is 2, 3, 3, 4, 4, 5, 5, 5, 6, 6, so $Q_1 = 4.5$. The upper half is 7, 8, 9, 10, 12, 14, 17, 21, 26, 33, so $Q_3 = 13$. The median is $\frac{6 + 7}{2} = 6.5$. The lower quartile agrees, but the median is 3.5 minutes below the mean. The box from 4.5 to 6.5 is short, and the box from 6.5 to 13 is long. The list has a long tail to the right (@fig:zsc-check (b)).
:::

::: figure fig:zsc-check {fig=s22-zsc-check width=0.95}
The quartiles and the median of each list (upper box) against the values $\bar{x} \pm 0.674\sigma$ and $\bar{x}$ of a normal list with the same mean and standard deviation (lower box). (a) The heights: the boxes almost agree. (b) The waiting times: the data box is lopsided.
:::

## The normal percentile plot

The test of the quartiles uses three points of the list. A plot can use all of them. The idea is to compare each value in the ordered list with the value that a normal list would have in the same place.

::: definition def:zsc-plot (Normal percentile plot)
Put the $n$ values of a list in order, $x_{(1)} \le x_{(2)} \le \dots \le x_{(n)}$. For $i = 1, \dots, n$, let $z_i$ be the number with $\Phi(z_i) = \frac{i - \frac12}{n}$. The **normal percentile plot** of the list is the set of the $n$ points $\big(z_i, x_{(i)}\big)$.
:::

Why $i - \frac12$? Of the $n$ values, $i - 1$ lie below $x_{(i)}$ and $n - i$ lie above it. Count $x_{(i)}$ half below and half above. Then the part of the list below $x_{(i)}$ is $\frac{i - \frac12}{n}$. So $z_i$ is the place in the standard normal curve that matches the place of $x_{(i)}$ in the list. For example, with $n = 20$, the smallest value goes with the area $\frac{0.5}{20} = 0.025$, that is with $z_1 = -1.96$.

If the list is close to normal with the mean $\bar{x}$ and the standard deviation $\sigma$, then $x_{(i)}$ is close to the percentile $\bar{x} + z_i \sigma$. So the points lie close to the line $x = \bar{x} + \sigma z$, with the slope $\sigma$. A plot that bends away from a line shows a list that is not normal.

::: example ex:zsc-plots (Two plots)
@fig:zsc-qq shows the normal percentile plots of the heights and of the waiting times, each with the line $x = \bar{x} + \sigma z$. The heights lie close to their line from end to end. The waiting times lie above the line at both ends and below it in the middle. On the left the points are flat: the smallest waits are close together and cannot go below 0. On the right they climb fast: the largest waits are far apart. This bend is the mark of a long right tail.
:::

::: figure fig:zsc-qq {fig=s22-zsc-qq width=0.95}
Normal percentile plots of 20 values, with the value $x_{(i)}$ up and $z_i$ across. The grey line is $x = \bar{x} + \sigma z$. (a) The heights lie close to the line. (b) The waiting times bend upward, the mark of a long right tail.
:::

::: remark rem:zsc-qq (Plots by computer)
Statistics programs draw this plot for any list, often with the name "normal quantile plot" or "Q-Q plot". Some programs use a slightly different rule for $z_i$, and some put $z_i$ up and the values across. The reading is the same: a straight band means close to normal.
:::

::: pitfall pit:zsc-small-lists (Short lists wobble)
A list of 10 or 20 values from a normal population does not lie exactly on a line. Its ends wobble most, because a few values decide them. Do not reject normality for one point at an end. Look for a clear bend through many points, as in @fig:zsc-qq (b).
:::

::: check chk:zsc-checking
A list of 8 values is 1, 2, 2, 3, 3, 4, 9, 16. (a) Find $z_1$ and $z_8$ for its normal percentile plot. (b) The list has the mean 5 and the standard deviation 4.74. Use the test of the quartiles to decide whether it is close to normal.
:::
