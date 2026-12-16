---
title: "The sample standard deviation"
---

Often the list is a sample, and we want the SD of the population from which it comes. The SD of the sample is the natural estimate. But it tends to be too small, and a small change in the formula corrects this.

## Two calculator buttons

::: definition def:sdv-sample (Sample standard deviation)
The **sample standard deviation** of a sample $x_1, \ldots, x_n$ with $n \geq 2$ is
$$ s = \sqrt{\frac{1}{n - 1} \sum_{i=1}^{n} (x_i - \bar{x})^2} . $$
:::

The only change from $\sigma$ is the divisor $n - 1$ in place of $n$. Many calculators have one button for each. The button for $\sigma$ is often marked $\sigma_x$ or $\sigma_n$, and the button for $s$ is often marked $s_x$ or $\sigma_{n-1}$. For the list 1, 2, 3 the sum of the squared deviations is 2. So $\sigma = \sqrt{2/3} \approx 0.816$ and $s = \sqrt{2/2} = 1$. Test your calculator on this list to learn which button is which.

::: proposition prop:sdv-s-sigma (The two SDs)
For a list of $n \geq 2$ values, $s = \sigma \sqrt{\frac{n}{n - 1}}$. So $s > \sigma$ unless $\sigma = 0$.
:::

::: proof
Both are roots of the same sum $\sum (x_i - \bar{x})^2$, divided by $n - 1$ and by $n$. So $s^2 = \frac{n}{n - 1} \sigma^2$. Take the square roots. If $\sigma > 0$, then $\sqrt{n/(n - 1)} > 1$ gives $s > \sigma$.
:::

For large lists the two numbers are close. For the 299 waits, $\sqrt{299/298} \approx 1.0017$, so $s \approx 13.89$ minutes and $\sigma \approx 13.87$ minutes. For small samples the difference matters: for $n = 4$ the factor is $\sqrt{4/3} \approx 1.155$.

## Why the divisor n - 1

Let a population have the mean $\mu$ and the SD $\sigma$, and let a sample of $n$ values have the mean $\bar{x}$. If we knew $\mu$, we would measure the deviations from $\mu$. But we must use $\bar{x}$, and @prop:sdv-min with $c = \mu$ gives
$$ \frac{1}{n} \sum_{i=1}^{n} (x_i - \mu)^2 = \frac{1}{n} \sum_{i=1}^{n} (x_i - \bar{x})^2 + (\bar{x} - \mu)^2 . $$ {#eq:sdv-split}
So the deviations from $\bar{x}$ are smaller than the deviations from $\mu$, unless $\bar{x} = \mu$. The sample mean lies in the middle of its own sample, nearer to the values than the population mean is. Dividing by $n - 1$ makes the estimate larger and corrects this.

A small population shows the effect exactly. Take the population 1, 2, 3, with $\mu = 2$ and $\sigma^2 = \frac23$. Draw a sample of 2 values with replacement. The 9 ordered samples (1, 1), (1, 2), ..., (3, 3) are equally likely. @fig:sdv-samples shows, for each sample, the mean square deviation $v$ with the divisor 2 and the value $s^2$ with the divisor 1.

::: figure fig:sdv-samples {fig=s22-sdv-samples width=1}
The 9 samples of size 2 from the population 1, 2, 3. The mean of the 9 values of $v$ is $\frac13$, too small. The mean of the 9 values of $s^2$ is $\frac23$, the variance of the population.
:::

::: example ex:sdv-nine (The nine samples)
The samples (1, 1), (2, 2) and (3, 3) give $v = 0$. The four samples (1, 2), (2, 1), (2, 3) and (3, 2) give $v = \frac14$, and (1, 3) and (3, 1) give $v = 1$. The mean of $v$ is $\frac{0 + 4 \cdot \frac14 + 2 \cdot 1}{9} = \frac13$. Each $s^2$ is $2v$, so the mean of $s^2$ is $\frac23 = \sigma^2$.
:::

The same holds for every population and every $n$ when the values are drawn at random with replacement: the long-run mean of $s^2$ is $\sigma^2$. The proof uses the expected value of S21, and Chapter 8 returns to the spread of samples.

::: pitfall pit:sdv-which (Which SD to report)
Use $\sigma$ for a list that is the whole group of interest, such as the marks of one class. Use $s$ to estimate the SD of a population from a sample. With $n = 1$ there is no $s$: one value says nothing about spread.
:::

::: check chk:sdv-sample
1. For the sample 4, 8, find $\sigma$ and $s$.
2. For the sample 12, 15, 18, 15, find $\sigma$ and $s$.
3. A sample of 100 values has $\sigma = 5$. Find $s$ to two decimals.
:::
