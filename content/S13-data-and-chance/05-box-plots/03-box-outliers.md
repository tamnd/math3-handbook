---
title: Outliers and the 1.5 × IQR rule
---

In Chapter 3, an [[outlier]] was a value far from the other values. But how far is far? Two people can look at the same dot plot and disagree. In this section we learn a rule that gives everyone the same answer. It measures the distance from the box in steps of the interquartile range.

## The fences

::: definition def:box-fences (Fences and the 1.5 × IQR rule) {lean="none: the school rule that marks the values more than one and a half interquartile ranges beyond the quartiles"}
Let $Q_1$ and $Q_3$ be the quartiles of numerical data, with the interquartile range $Q_3 - Q_1$. The lower **fence** is $Q_1 - 1.5 \times (Q_3 - Q_1)$, and the upper fence is $Q_3 + 1.5 \times (Q_3 - Q_1)$. By the 1.5 × IQR rule, a value below the lower fence or above the upper fence is an outlier.
:::

The letters IQR are short for "interquartile range". When data have outliers by the rule, we draw the box plot in a new way. Each whisker stops at the last value inside the fences, and each outlier is a separate dot. The fences are not drawn in the final picture. @fig:box-outlier shows them only to explain the rule.

::: example ex:box-puzzle (Minutes for a puzzle)
Twelve pupils solve the same puzzle. They need 7, 5, 22, 6, 8, 4, 10, 7, 9, 5, 6 and 8 minutes. Find the outliers by the rule, and draw the box plot.

Step 1. In order: 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 10, 22.

Step 2. The median is $(7 + 7) \div 2 = 7$. The lower half is 4, 5, 5, 6, 6, 7, so $Q_1 = (5 + 6) \div 2 = 5.5$. The upper half is 7, 8, 8, 9, 10, 22, so $Q_3 = (8 + 9) \div 2 = 8.5$.

Step 3. The interquartile range is $8.5 - 5.5 = 3$, and $1.5 \times 3 = 4.5$. The lower fence is $5.5 - 4.5 = 1$, and the upper fence is $8.5 + 4.5 = 13$.

Step 4. No value is below 1. The value 22 is above 13, so it is an outlier. The greatest value inside the fences is 10, so the right whisker stops at 10, and 22 is drawn as a separate dot.
:::

::: figure fig:box-outlier {fig=s13-box-outlier width=1}
The puzzle times of 12 pupils. The fences are 1 and 13 minutes. The right whisker stops at 10, the last value inside the fences, and the outlier 22 is a separate dot.
:::

::: example ex:box-not-outlier (A non-example: far, but inside the fences)
The data are 2, 4, 6, 8, 10, 12, 20. On a dot plot, 20 looks far from the rest. The median is 8, $Q_1 = 4$ and $Q_3 = 12$. The interquartile range is 8, and $1.5 \times 8 = 12$. The upper fence is $12 + 12 = 24$. The value 20 is below 24, so it is not an outlier by the rule.
:::

## The rule does not depend on the unit

Leo measures the puzzle times in seconds instead of minutes. Will the rule mark other values? It will not.

::: proposition prop:box-units (A change of unit keeps the outliers)
Let $c > 0$ and $k$ be numbers. Change each value $x$ of some data to $c \times x + k$. Then a value is an outlier of the old data by the 1.5 × IQR rule exactly when its new value is an outlier of the new data.
:::

::: proof
By @prop:box-scale, used twice, the new quartiles are $c \times Q_1 + k$ and $c \times Q_3 + k$. The new interquartile range is $(c \times Q_3 + k) - (c \times Q_1 + k) = c \times (Q_3 - Q_1)$. So the new lower fence is $c \times Q_1 + k - 1.5 \times c \times (Q_3 - Q_1)$, which is $c \times L + k$, where $L$ is the old lower fence. In the same way, the new upper fence is $c \times U + k$, where $U$ is the old upper fence. Since $c > 0$, we have $x < L$ exactly when $c \times x + k < c \times L + k$. In the same way, $x > U$ exactly when $c \times x + k > c \times U + k$.
:::

So in seconds, 22 minutes becomes 1320 seconds, and it is still the only outlier. The rule gives the same answer for jumps in centimetres or in metres, and for masses in grams or in kilograms.

::: pitfall pit:box-delete (An outlier is not a mistake)
Mai finds the outlier 22 and deletes it, because she thinks it is wrong. The rule does not say that a value is wrong. It only marks the values to look at again. If 22 is a typing error for 2, correct it. If one pupil did need 22 minutes, keep the value. It is part of the story of the data.
:::

::: check chk:box-outliers
1. Data have $Q_1 = 10$ and $Q_3 = 16$. Find the two fences.
2. For the data of question 1, which of the values 0, 3, 24 and 30 would be outliers?
3. Find the fences and the outliers of 3, 5, 6, 6, 7, 8, 9, 30. Where does the right whisker stop?
4. The interquartile range of some data is 0. Which values are outliers by the rule?
:::
