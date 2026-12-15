---
title: "Data that is close to normal"
---

A normal curve is a model. Some distributions follow it closely, and others do not follow it at all. In this section we compare the normal curve with a binomial distribution, with an invented list that is close to normal, and with an invented list that is not.

## Counts of successes

Let $X$ be the number of heads in 100 tosses of a fair coin. By S21, $X$ has the mean $np = 50$ and the standard deviation $\sqrt{np(1 - p)} = \sqrt{25} = 5$. In @fig:nor-opening the bar of each count $k$ stands over the interval from $k - \frac12$ to $k + \frac12$, with the height $P(X = k)$.

::: proposition prop:nor-bars (Probabilities as areas of bars)
Let $X$ take whole-number values, and draw over each $k$ a bar from $k - \frac12$ to $k + \frac12$ with the height $P(X = k)$. Then for whole numbers $a \le b$, the probability $P(a \le X \le b)$ is the area of the bars over the interval from $a - \frac12$ to $b + \frac12$.
:::

::: proof
Each bar has the width 1, so its area is its height $P(X = k)$. The bars over the interval from $a - \frac12$ to $b + \frac12$ are exactly the bars of $k = a, a + 1, \dots, b$, and they do not overlap. The events $X = k$ for these $k$ exclude each other, so the sum of their probabilities is $P(a \le X \le b)$.
:::

So to compare the normal curve with the bars, we must take the area from $a - \frac12$ to $b + \frac12$, not from $a$ to $b$. This change by one half is the **continuity correction**.

::: example ex:nor-coin (Heads in 100 tosses)
(a) For $45 \le X \le 55$ we take the area from 44.5 to 55.5 under the normal curve with the mean 50 and the standard deviation 5. The ends have $z = \pm\frac{5.5}{5} = \pm 1.1$, so the area is $2\Phi(1.1) - 1 = 2 \times 0.8643 - 1 = 0.7286$. The exact binomial value is 0.7287. Without the correction we would take $z = \pm 1$ and get 0.6827, which is far off.

(b) For $X \ge 60$ we take the area to the right of 59.5, with $z = \frac{9.5}{5} = 1.9$. It is $1 - \Phi(1.9) = 1 - 0.9713 = 0.0287$. The exact value is 0.0284.
:::

::: remark rem:nor-de-moivre
The fact behind these good answers is the theorem of de Moivre and Laplace. For a fixed chance $p$ of success and a large number $n$ of trials, the bars of the binomial distribution follow the normal curve with the mean $np$ and the standard deviation $\sqrt{np(1 - p)}$. It is a special case of the central limit theorem of Chapter 8, and this book uses it without proof. A common rule of thumb asks for at least 10 expected successes and at least 10 expected failures, that is, $np \ge 10$ and $n(1 - p) \ge 10$ [@diez2019].
:::

::: pitfall pit:nor-small-p (A rare success)
For $n = 20$ and $p = 0.05$ the expected number of successes is $np = 1$, far below 10. The distribution is skewed: $P(X = 0) = 0.3585$ and $P(X = 1) = 0.3774$, and the bars fall off to the right. The normal curve with the mean 1 and the standard deviation $\sqrt{0.95} \approx 0.975$ puts the area $\Phi(-1.54) \approx 0.062$ to the left of $-0.5$, on negative counts that cannot happen. Do not use the normal curve here.
:::

## Lists of data

For a list of data we have no theorem. We compare the list with the normal curve that has the same mean and standard deviation, and we look at the result.

::: example ex:nor-heights (A list close to normal)
The heights of 20 students, in cm, are 156, 160, 162, 164, 165, 166, 167, 168, 169, 170, 170, 171, 172, 173, 174, 176, 178, 180, 184 and 185. These numbers are invented. The mean is $\bar{x} = 170.5$ cm, the median is 170 cm, and the standard deviation (with the divisor $n$) is $\sigma \approx 7.41$ cm.

Within one standard deviation of the mean, from 163.1 to 177.9 cm, lie 13 of the 20 heights, which is 65%. Within two standard deviations, from 155.7 to 185.3 cm, lie all 20. The normal curve predicts 68% and 95%. For 20 values these are good agreements: one height more inside the first band would give 70%. The mean and the median are close, as for a symmetric curve. @fig:nor-shapes (a) shows the histogram with the normal curve.
:::

::: figure fig:nor-shapes {fig=s22-nor-shapes width=0.95}
Two invented lists of 20 values on a density scale, each with the normal curve of its own mean and standard deviation. (a) Heights: the curve follows the bars. (b) Waiting times: the bars are skewed to the right, and the curve spills below 0.
:::

::: example ex:nor-waits (A list far from normal)
The waiting times of 20 patients at a clinic, in minutes, are 2, 3, 3, 4, 4, 5, 5, 5, 6, 6, 7, 8, 9, 10, 12, 14, 17, 21, 26 and 33. These numbers are invented. The mean is 10 minutes, the median is 6.5 minutes and the standard deviation is about 8.15 minutes.

Within one standard deviation, from 1.85 to 18.15 minutes, lie 17 of the 20 times, which is 85%, not 68%. The mean lies far to the right of the median, which is the mark of a long tail to the right. The normal curve with the mean 10 and the standard deviation 8.15 puts the area $\Phi(-1.23) \approx 0.11$ to the left of 0, so it predicts that 11% of the patients wait a negative time. @fig:nor-shapes (b) shows the mismatch. A normal model is wrong for this list.
:::

The two examples suggest a short test. A list is close to normal when its histogram is roughly symmetric with one peak and its mean and median are close. Also, about 68% and 95% of the values lie within one and two standard deviations of the mean. A list of values that cannot be negative, with a standard deviation as large as the mean, cannot be close to normal: the normal curve would put a large area below 0. In Chapter 5 we add a test with the quartiles.

::: pitfall pit:nor-everything-normal (Not all data is normal)
The word "normal" suggests that other distributions are strange. They are not. A list with a lower limit of 0 and no upper limit, such as the waiting times above, is often skewed to the right. Use the normal curve only after a look at the histogram.
:::

::: check chk:nor-data
1. A fair die is rolled 600 times. The number of sixes has the mean 100 and the standard deviation about 9.13. Estimate the chance of at most 90 sixes with the continuity correction.
2. A list of exam marks from 0 to 100 has the mean 85 and the standard deviation 12. Can its histogram be close to a normal curve? Look at the area above 100.
3. Explain in one sentence why the continuity correction is needed for counts but not for a density curve.
:::
