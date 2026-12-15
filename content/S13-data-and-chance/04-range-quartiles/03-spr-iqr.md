---
title: The interquartile range
---

The range of the homework times is $44 - 20 = 24$ minutes. It depends on two pupils only: the fastest one and the slowest one. The quartiles describe the middle half of the class, and the distance between them is a second measure of spread. @fig:spr-iqr shows both.

::: figure fig:spr-iqr {fig=s13-spr-iqr width=1}
The homework times of 12 pupils. The range, 24 minutes, spans all the data. The interquartile range, 10 minutes, spans the shaded middle half, from $Q_1 = 26$ to $Q_3 = 36$.
:::

## The spread of the middle half

::: definition def:spr-iqr (Interquartile range) {lean="none: the school name for the upper quartile minus the lower quartile of data"}
The **interquartile range** of numerical data is the upper quartile minus the lower quartile: $Q_3 - Q_1$.
:::

For the homework times, the interquartile range is $36 - 26 = 10$ minutes. By @prop:spr-order, it is never negative, and it is never larger than the range.

What happens when one pupil worked much longer? @fig:spr-outlier changes the longest time from 44 to 80 minutes. The range grows from 24 to 60, but the interquartile range stays 10.

::: figure fig:spr-outlier {fig=s13-spr-outlier width=1}
Top: the 12 homework times, with the range 24 and the interquartile range 10. Bottom: the longest time is 80 instead of 44. The range grows to 60, and the interquartile range stays 10.
:::

::: proposition prop:spr-iqr-resists (The interquartile range resists an outlier)
Data have $n \geq 6$ values. When the greatest value increases by $d$, the range increases by $d$, and the quartiles, the median and the interquartile range do not change.
:::

::: proof
The least value stays the same, and the greatest value grows by $d$, so the range grows by $d$. The greatest value stays the greatest, so all the values keep their places in the order. The lower half and the median do not use the last place, so $Q_1$ and the median do not change. The upper half has at least 3 values, since $n \geq 6$. Its greatest value grows by $d$, and the median of the upper half uses only its middle places. With 3 or more values, the middle places are not the last place. So $Q_3$ does not change, and neither does $Q_3 - Q_1$.
:::

The same proof works when the least value gets smaller. So the interquartile range, like the median, is resistant to outliers. This is why the median and the interquartile range are good partners: they describe the middle of the data and the spread of the middle, and a few strange values do not move them.

::: example ex:spr-compare (Comparing two classes)
In a jumping test, class A has the quartiles 142 cm and 168 cm, and the range 70 cm. Class B has the quartiles 150 cm and 162 cm, and the range 80 cm. Which class jumps more evenly?

Step 1. The interquartile range of class A is $168 - 142 = 26$ cm. For class B it is $162 - 150 = 12$ cm.

Step 2. The middle half of class B is packed into 12 cm, less than half of the 26 cm of class A.

Step 3. Class B has the larger range, but that can come from one or two pupils. The middle halves show that class B jumps more evenly.
:::

::: example ex:spr-not-half-range (A non-example: half the range)
Kim says that the interquartile range is half of the range, because it covers half of the data. For the homework times, half the range is 12, but the interquartile range is 10. After the change to 80 minutes, half the range is 30, and the interquartile range is still 10. The middle half of the values is not the middle half of the number line.
:::

::: pitfall pit:spr-iqr-two-numbers (The interquartile range is one number)
Leo writes: "The interquartile range is 26 to 36." These are the two quartiles. The interquartile range is their difference, 10 minutes. As with the range, give one number with its unit.
:::

::: check chk:spr-iqr
1. Find the interquartile range of 4, 7, 8, 10, 12, 15, 16, 19.
2. Data have $Q_1 = 35$ and an interquartile range of 18. Find $Q_3$.
3. In the data 2, 3, 5, 6, 7, 9, 10, the value 10 becomes 50. Which of the range and the interquartile range changes?
4. Why is the interquartile range never larger than the range?
:::
