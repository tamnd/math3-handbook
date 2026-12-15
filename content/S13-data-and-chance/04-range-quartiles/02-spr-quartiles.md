---
title: The quartiles
---

The median cuts the data in order into two halves. If we cut each half again at its own median, we get four parts with about the same number of values in each. The two new cuts are the quartiles. Together with the median, they show where the lower quarter, the middle half and the upper quarter of the data lie.

## Medians of the halves

::: definition def:spr-quartiles (Lower and upper quartile) {lean="none: the school rule for quartiles as the medians of the lower and upper halves of data in order, with the median left out of both halves when the number of values is odd"}
Put the $n$ values in order. The lower half is the first $\dfrac{n}{2}$ values when $n$ is even, and the first $\dfrac{n - 1}{2}$ values when $n$ is odd. The upper half is the same number of values at the end. When $n$ is odd, the middle value belongs to neither half. The lower quartile is the median of the lower half, and the upper quartile is the median of the upper half. Together they are the **quartiles** of the data.
:::

@fig:spr-quartiles shows both cases. With 11 values, the median is the sixth value, 10. The lower half is 3, 5, 6, 8, 9, with the median 6, and the upper half is 12, 13, 15, 18, 20, with the median 15. With 10 values, the halves have 5 values each, and the quartiles are 5 and 13.

::: figure fig:spr-quartiles {fig=s13-spr-quartiles width=1}
The quartiles of data in order. (a) 11 values: the median 10 is left out of both halves, and the quartiles are 6 and 15. (b) 10 values: the median 9 lies between the halves, and the quartiles are 5 and 13.
:::

We write the lower quartile as $Q_1$ and the upper quartile as $Q_3$. The median is in the middle, and sometimes it is written $Q_2$. These names are short for "first quartile" and "third quartile".

::: proposition prop:spr-order (The five numbers are in order)
For any data, the least value $\leq Q_1 \leq$ the median $\leq Q_3 \leq$ the greatest value.
:::

::: proof
Each value of the lower half is at least the least value of the data. The median of numbers that are all at least $a$ is at least $a$, since it is one of them or the mean of two of them. So $Q_1$ is at least the least value. Each value of the lower half comes at or before the middle place of the data, so it is at most the median. In the same way, $Q_1$, the median of these values, is at most the median of the data. The same reasons, with the upper half, give the median $\leq Q_3 \leq$ the greatest value.
:::

::: example ex:spr-homework (Quartiles of homework times)
Twelve pupils write down their minutes of homework last night: 31, 25, 44, 20, 35, 28, 40, 22, 33, 27, 37, 30. Find the quartiles.

Step 1. Put the values in order: 20, 22, 25, 27, 28, 30, 31, 33, 35, 37, 40, 44.

Step 2. There are 12 values, so the median is the mean of the sixth and seventh: $(30 + 31) \div 2 = 30.5$.

Step 3. The lower half is 20, 22, 25, 27, 28, 30. Its median is $(25 + 27) \div 2 = 26$, so $Q_1 = 26$.

Step 4. The upper half is 31, 33, 35, 37, 40, 44. Its median is $(35 + 37) \div 2 = 36$, so $Q_3 = 36$.
:::

About a quarter of the pupils worked less than 26 minutes, and about a quarter worked more than 36 minutes. The middle half worked from 26 to 36 minutes.

Calculators, spreadsheets and other books use slightly different rules for the quartiles. For example, some put the median into both halves when $n$ is odd. With small data, the answers can differ a little. With large data they are close. In this book we always use the rule of the definition.

::: example ex:spr-not-quarter-points (A non-example: the quarter points of the range)
Ben cuts the range of the homework times, from 20 to 44, into four equal parts, at 26, 32 and 38. He calls 26 and 38 the quartiles. But the quartiles count values: a quarter of the data lie below $Q_1$. Ben's points measure lengths on the number line. Here the true upper quartile is 36, not 38, and the median is 30.5, not 32.
:::

::: pitfall pit:spr-median-in-half (The median inside a half)
For 11 values, Sam puts the median 10 into both halves of @fig:spr-quartiles (a). His lower half is 3, 5, 6, 8, 9, 10, with the median 7, so he gets $Q_1 = 7$. In this book the middle value of an odd list belongs to neither half, and $Q_1 = 6$.
:::

::: check chk:spr-quartiles
1. Find the median and the quartiles of 4, 7, 8, 10, 12, 15, 16, 19.
2. Find the median and the quartiles of 2, 3, 3, 5, 6, 8, 9, 11, 14.
3. Can the lower quartile be equal to the median? Give an example.
4. About what fraction of the data lie between the two quartiles?
:::
