---
title: The mean distance from the mean
---

The range uses two values, and the interquartile range uses the middle half. Mai wants a measure of spread that uses every value. Her idea is to measure how far each value is from the mean, and to take the mean of these distances. @fig:spr-mad shows the distances for two small groups with the same mean, 6.

::: figure fig:spr-mad {fig=s13-spr-mad width=1}
The distance of each value from the mean 6. Group A has the distances 2, 1, 0, 1, 2, and their mean is 1.2. Group B has the distances 4, 3, 0, 3, 4, and their mean is 2.8.
:::

## Distances from the mean

::: definition def:spr-mad (Mean absolute deviation) {lean="none: the school name for the mean of the distances of the data values from their mean"}
The distance of a value $x$ from the mean $m$ is $x - m$ when $x \geq m$, and $m - x$ when $x < m$. The **mean absolute deviation** of numerical data is the mean of the distances of all the values from the mean of the data.
:::

A distance is never negative. The word "absolute" says that we drop the sign: a value 3 below the mean and a value 3 above it are both at the distance 3.

::: example ex:spr-mad-buses (The bus lines)
Find the mean absolute deviation of the delays of line A and of line B.

Step 1. Both means are 6.

Step 2. Line A: 5, 5, 6, 6, 6, 6, 6, 7, 7. The distances are 1, 1, 0, 0, 0, 0, 0, 1, 1. Their sum is 4, and their mean is $4 \div 9 \approx 0.44$ minutes.

Step 3. Line B: 1, 2, 4, 5, 6, 8, 8, 10, 10. The distances are 5, 4, 2, 1, 0, 2, 2, 4, 4. Their sum is 24, and their mean is $24 \div 9 \approx 2.67$ minutes.

Step 4. On a usual day, a bus of line A is less than half a minute from its mean delay, and a bus of line B is more than 2.5 minutes from it.
:::

::: example ex:spr-not-signed (A non-example: differences with their signs)
Sam takes the differences $x - m$ with their signs. For group A they are $-2, -1, 0, 1, 2$, and their mean is 0. For group B they are $-4, -3, 0, 3, 4$, and their mean is 0 too. This is no measure of spread. As we learned in S8, the values above the mean balance the values below it, so these differences always add up to 0.
:::

::: proposition prop:spr-mad-zero (When the mean absolute deviation is 0)
The mean absolute deviation is never negative, and it is never larger than the range. It is 0 exactly when all the data values are equal.
:::

::: proof
Each distance is 0 or positive, so their mean is 0 or positive. The mean lies between the least and the greatest value, so the distance from any value to the mean is at most the range. The mean of numbers that are all at most the range is at most the range.

If all the values are equal to $a$, the mean is $a$, every distance is 0, and so is their mean. In the other direction, if the mean of the distances is 0, their sum is 0. A sum of numbers that are 0 or positive is 0 only when each of them is 0. So each value is at the distance 0 from the mean, and all the values are equal to the mean.
:::

## Which measure of spread?

- The range is quick, and it shows the full width of the data. One outlier can change it a great deal.
- The interquartile range goes with the median. It describes the middle half and resists outliers, so it suits skewed data.
- The mean absolute deviation goes with the mean. It uses every value, so it suits data without outliers.

In later volumes you meet the standard deviation, which also goes with the mean. It squares the differences instead of dropping their signs.

::: pitfall pit:spr-mad-median (Distances from the wrong centre)
Minh finds the distances from the median instead of the mean. For symmetric data the two centres agree, and so do the answers. For skewed data they do not. The mean absolute deviation measures the distances from the mean.
:::

::: check chk:spr-mad
1. Find the mean absolute deviation of 3, 5, 7, 9, 11.
2. Find the mean absolute deviation of 10, 10, 10, 10.
3. Two groups have the mean absolute deviations 1.5 and 4. Which group has values closer to its mean?
4. Why do we not use the mean of the differences $x - m$ with their signs?
:::
