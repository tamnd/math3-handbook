---
title: "The root-mean-square"
---

How far do the values of a list lie from their mean? Each value $x_i$ has its [[deviation-from-mean|deviation]] $x_i - \bar{x}$. We want one number for the typical size of the deviations. Their mean is no use, because the deviations always add up to 0 (@prop:dst-deviations). The positive and the negative deviations cancel.

## Sizes of numbers

There are two natural ways to stop the signs from cancelling. We can take the absolute values, or we can square. The mean of the absolute values is easy to understand. The squares lead to a number with better algebra, and the rest of statistics uses it.

::: definition def:sdv-rms (Root-mean-square)
The **root-mean-square** of the numbers $a_1, \ldots, a_n$ is
$$ \sqrt{\frac{1}{n} \sum_{i=1}^{n} a_i^2} . $$
:::

The name gives the order of the steps, read from right to left. First square each number, then take the mean of the squares, then take the square root of that mean. The root undoes the squaring, so the result has the same units as the numbers.

::: example ex:sdv-rms (The deviations of a small list)
The list 1, 2, 4, 7, 11 has the mean 5 and the deviations $-4$, $-3$, $-1$, 2 and 6. Their squares are 16, 9, 1, 4 and 36. The mean of the squares is $\frac{66}{5} = 13.2$, so the root-mean-square of the deviations is $\sqrt{13.2} \approx 3.63$. The mean of the absolute values is $\frac{4 + 3 + 1 + 2 + 6}{5} = 3.2$.
:::

@fig:sdv-squares draws each deviation as a square. The mean area is 13.2, and the side of a square with this area is 3.63.

::: figure fig:sdv-squares {fig=s22-sdv-squares width=1}
The deviations $-4$, $-3$, $-1$, 2 and 6 of the list 1, 2, 4, 7, 11 as squares. The last square has their mean area 13.2, and its side is the root-mean-square 3.63.
:::

In the example the root-mean-square is larger than the mean of the absolute values. This always holds, unless all the sizes are equal.

::: proposition prop:sdv-rms-mean (The root-mean-square is at least the mean size)
Let $R$ be the root-mean-square of $a_1, \ldots, a_n$, and let $m = \frac{1}{n} \sum_{i=1}^{n} |a_i|$. Then $R \geq m$. Equality holds exactly when all the numbers $|a_i|$ are equal.
:::

::: proof
A sum of squares is never negative, so
$$ 0 \leq \frac{1}{n} \sum_{i=1}^{n} (|a_i| - m)^2 = \frac{1}{n} \sum_{i=1}^{n} a_i^2 - 2m \cdot \frac{1}{n} \sum_{i=1}^{n} |a_i| + m^2 = R^2 - 2m^2 + m^2 = R^2 - m^2 . $$
Here we used $|a_i|^2 = a_i^2$ and the rules of S20. So $R^2 \geq m^2$, and since $R \geq 0$ and $m \geq 0$, $R \geq m$. Equality holds exactly when each square $(|a_i| - m)^2$ is 0, that is, when each $|a_i|$ equals $m$.
:::

The squares give more weight to large numbers. In the example, the deviation 6 gives 36 of the total 66. So the root-mean-square reacts more to far values than the mean of the absolute values.

::: pitfall pit:sdv-order (The order of the steps)
The steps of the root-mean-square cannot change places. The square of the mean of $-4$, $-3$, $-1$, 2 and 6 is 0, and the mean of the square roots of the sizes has no use. Square first, then take the mean, then the root.
:::

::: check chk:sdv-rms
1. Find the root-mean-square of 3, $-4$, 5 and 0, and the mean of their absolute values.
2. Find the root-mean-square of the list 7, 7, 7, 7.
3. The root-mean-square of a list is 0. What can you say about the list?
:::
