---
title: "The standard deviation of a list"
---

The root-mean-square of the deviations measures how far the values of a list typically lie from their mean. It is the most used measure of spread, so it has its own name.

## The definition

::: definition def:sdv-sd (Standard deviation)
Let $x_1, \ldots, x_n$ be a list with the mean $\bar{x}$. The **variance of a list** is the mean of the squares of its deviations, and the **standard deviation of a list** is the square root of its variance:
$$ \sigma = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (x_i - \bar{x})^2} . $$
:::

So the SD is the root-mean-square of the deviations, and the variance is $\sigma^2$. The SD has the units of the data: minutes for the waits, and parts per billion for the ozone. The variance has squared units, such as square minutes, so reports give the SD.

When the list is a whole population, we write its mean as $\mu$ in place of $\bar{x}$. Then $\sigma = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (x_i - \mu)^2}$. The letter $\bar{x}$ is kept for the mean of a sample, which estimates $\mu$. Section 5 returns to samples.

::: example ex:sdv-small (Two small lists)
The list 1, 2, 3 has the mean 2 and the deviations $-1$, 0 and 1. The variance is $\frac{1 + 0 + 1}{3} = \frac23$, and the SD is $\sqrt{2/3} \approx 0.816$. The list 1, 2, 4, 7, 11 has the SD $\sqrt{13.2} \approx 3.63$, by @ex:sdv-rms.
:::

For the 299 waits of Old Faithful, a computer gives $\sigma \approx 13.9$ minutes. The typical wait differs from the mean 72.3 minutes by about 14 minutes. Some waits differ by more, and many by less. Most values of most lists lie within 2 SDs of the mean, and Section 4 proves a precise form of this.

::: proposition prop:sdv-zero (When the SD is 0)
The SD of a list is 0 exactly when all its values are equal.
:::

::: proof
If all the values equal $c$, then $\bar{x} = c$, each deviation is 0, and so $\sigma = 0$. Conversely, if $\sigma = 0$, then $\sum (x_i - \bar{x})^2 = 0$. A sum of numbers that are not negative is 0 only when each of them is 0. So $x_i = \bar{x}$ for each $i$.
:::

## A shortcut

For a long list, the deviations are tiresome. The next formula needs only the sum of the values and the sum of their squares.

::: proposition prop:sdv-shortcut (The shortcut for the variance)
For each list,
$$ \sigma^2 = \frac{1}{n} \sum_{i=1}^{n} x_i^2 - \bar{x}^2 . $$
In words: the variance is the mean of the squares minus the square of the mean.
:::

::: proof
Expand the square and use the rules for sums of S20:
$$ \frac{1}{n} \sum_{i=1}^{n} (x_i - \bar{x})^2 = \frac{1}{n} \sum_{i=1}^{n} x_i^2 - 2\bar{x} \cdot \frac{1}{n} \sum_{i=1}^{n} x_i + \frac{1}{n} \cdot n \bar{x}^2 . $$
The middle term is $-2\bar{x} \cdot \bar{x}$, and the last term is $\bar{x}^2$. Together they give $-\bar{x}^2$.
:::

Since $\sigma^2 \geq 0$, the proposition also shows that the mean of the squares is at least the square of the mean.

::: example ex:sdv-shortcut (The waits with the shortcut)
For the 299 waits, the mean of the squares is about 5421.666, and the mean is about 72.3144. So $\sigma^2 \approx 5421.666 - 72.3144^2 \approx 192.30$, and $\sigma \approx 13.87$ minutes.
:::

## A table of frequencies

Data often come as a table: the distinct values $v_1, \ldots, v_k$ with the frequencies $f_1, \ldots, f_k$, where $f_1 + \cdots + f_k = n$. Then the mean is the weighted mean $\bar{x} = \frac{1}{n} \sum_{j=1}^{k} f_j v_j$ of Chapter 2, and the SD has a similar form.

::: proposition prop:sdv-table (The SD from a table)
For a list given by the values $v_j$ with the frequencies $f_j$,
$$ \sigma^2 = \frac{1}{n} \sum_{j=1}^{k} f_j (v_j - \bar{x})^2 = \frac{1}{n} \sum_{j=1}^{k} f_j v_j^2 - \bar{x}^2 . $$
:::

::: proof
In the sum $\sum_{i=1}^{n} (x_i - \bar{x})^2$, the $f_j$ values equal to $v_j$ each give the term $(v_j - \bar{x})^2$. Collect them to get $f_j (v_j - \bar{x})^2$. This gives the first form. In the same way, $\sum_{i} x_i^2 = \sum_{j} f_j v_j^2$, and @prop:sdv-shortcut gives the second form.
:::

::: example ex:sdv-grouped (The SD from the grouped waits)
In @ex:dst-geyser-table the waits come in classes of 10 minutes with the frequencies 16, 60, 32, 81, 90, 19 and 1. Put each wait at the middle of its class: 45, 55, ..., 105. Then $\frac{1}{299} \sum f_j v_j^2 = \frac{1637475}{299} \approx 5476.505$, and the mean is $\frac{21735}{299} \approx 72.6923$. So $\sigma^2 \approx 5476.505 - 72.6923^2 \approx 192.33$, and $\sigma \approx 13.87$ minutes. This agrees with the true SD to two decimals. For other tables the estimate can be less close, because the values do not lie at the middles.
:::

::: pitfall pit:sdv-rounding (Rounding in the shortcut)
The shortcut subtracts two large, nearly equal numbers, so small errors in them become large errors in $\sigma^2$. With the mean rounded to 72.3, the waits give $5421.67 - 72.3^2 = 194.38$, and $\sigma \approx 13.94$. Keep many digits of the mean, or use the deviations.
:::

::: check chk:sdv-sd
1. Find the mean and the SD of 2, 4, 4, 4, 5, 5, 7, 9.
2. Use the shortcut to find the SD of 10, 11, 12, 13, 14.
3. Can the SD of a list be larger than the largest deviation in size? Explain.
:::
