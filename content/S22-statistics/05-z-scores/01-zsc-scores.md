---
title: "The z-score of a value"
---

A value of a list means little until we know where it lies in the list. Is it near the middle or far out? The mean gives the middle, and the standard deviation gives the usual distance from it. So we measure the distance of a value from the mean, and we count it in standard deviations.

## Distance from the mean in standard deviations

::: definition def:zsc-score (z-score)
Let $x_1, x_2, \dots, x_n$ be a list with the mean $\bar{x}$ and the standard deviation $\sigma > 0$. The **z-score** of a value $x$ is
$$ z = \frac{x - \bar{x}}{\sigma} . $$
:::

The z-score says how many standard deviations the value lies above the mean. A positive z-score is above the mean, a negative z-score is below it, and the z-score 0 is the mean. Some books say that $x$ is "$z$ standard units" from the mean.

We can also go back. Multiply the definition by $\sigma$ and add $\bar{x}$:
$$ x = \bar{x} + z\sigma . $$
So the value with the z-score $-1.5$ is one and a half standard deviations below the mean.

::: example ex:zsc-eight (Eight scores)
Eight pupils have the invented scores 45, 55, 55, 55, 60, 60, 70, 80. Find the z-scores.

The sum is 480, so the mean is $\bar{x} = 60$. The deviations from the mean are $-15, -5, -5, -5, 0, 0, 10, 20$. Their squares add up to $225 + 3 \cdot 25 + 0 + 0 + 100 + 400 = 800$. So $\sigma^2 = \frac{800}{8} = 100$ and $\sigma = 10$.

Divide each deviation by 10. The z-scores are $-1.5, -0.5, -0.5, -0.5, 0, 0, 1, 2$. @fig:zsc-scale shows the two scales: the scale of points, and under it the scale of z-scores.
:::

::: figure fig:zsc-scale {fig=s22-zsc-scale width=0.9}
The eight scores of @ex:zsc-eight on the scale of points. On the scale of z-scores below, the mean 60 is at 0, and each step of 10 points, one standard deviation, is one unit.
:::

For a list of lengths in centimetres, a z-score is a length divided by a length. The units cancel, so a z-score has no unit. This is why we can compare z-scores of lists with different units, as in @sec:zsc-change.

## The z-scores of a whole list

In @ex:zsc-eight, the z-scores add up to $-1.5 - 1.5 + 0 + 1 + 2 = 0$, and their squares add up to $2.25 + 0.75 + 1 + 4 = 8$. So their mean is 0 and the mean of their squares is 1. This is true for every list.

::: proposition prop:zsc-mean-sd (The z-scores have the mean 0 and the standard deviation 1)
Let $x_1, \dots, x_n$ be a list with the mean $\bar{x}$ and the standard deviation $\sigma > 0$, and let $z_i = \frac{x_i - \bar{x}}{\sigma}$. Then the list $z_1, \dots, z_n$ has the mean 0 and the standard deviation 1.
:::

::: proof
First, the deviations add up to 0. By @prop:sig-add and @prop:sig-constant,
$$ \sum_{i=1}^{n} (x_i - \bar{x}) = \sum_{i=1}^{n} x_i - n\bar{x} = n\bar{x} - n\bar{x} = 0 , $$
since $\bar{x}$ is the sum divided by $n$. By @prop:sig-factor, $\sum z_i = \frac{1}{\sigma} \sum (x_i - \bar{x}) = 0$, so the mean of the $z_i$ is 0.

The mean of the $z_i$ is 0, so the deviations of the $z_i$ from their mean are the $z_i$ themselves. Their variance is the mean of their squares. By @prop:sig-factor,
$$ \frac{1}{n} \sum_{i=1}^{n} z_i^2 = \frac{1}{\sigma^2} \cdot \frac{1}{n} \sum_{i=1}^{n} (x_i - \bar{x})^2 = \frac{\sigma^2}{\sigma^2} = 1 . $$
The standard deviation is the square root of the variance, which is 1.
:::

So the change from values to z-scores moves the mean to 0 and stretches or squeezes the scale so that the standard deviation becomes 1. The shape of the list stays the same: in @fig:zsc-scale the dots keep their order and their relative distances. In Chapter 4 the same change turned every normal curve into the standard one (@thm:nor-any).

::: pitfall pit:zsc-zero-sd (No spread, no z-score)
When all the values of a list are equal, the standard deviation is 0 and the definition divides by 0. Such a list has no z-scores. Each value is the mean, and there is no spread to measure distances with.
:::

::: pitfall pit:zsc-negative (A negative z-score is not a bad result)
A negative z-score says only "below the mean". For a list of running times or of prices, a value below the mean can be the better one. Read the sign together with the meaning of the list.
:::

::: check chk:zsc-scores
A list of masses has the mean 52 kg and the standard deviation 4 kg. (a) Find the z-score of 58 kg and of 47 kg. (b) Which mass has the z-score $-2.5$?
:::
