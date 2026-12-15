---
title: The mean of signed numbers
---

In a mountain village, the lowest temperatures of five winter days were $-6$, $-2$, $1$, $-4$ and $-4$ degrees. What was the mean of these temperatures? As in the earlier books, add the values and divide by the number of values. The sum is
$$-6 + (-2) + 1 + (-4) + (-4) = -15.$$
There are 5 values, so the mean is $(-15) \div 5 = -3$ degrees. @fig:idv-mean shows the five values and the mean on the number line.

::: figure fig:idv-mean {fig=s10-idv-mean width=0.8}
The lowest temperatures of five days. Two of the days had $-4$ degrees. The mean, $-3$, is marked under the line.
:::

The mean of a list of numbers is the sum of the numbers divided by how many numbers there are. With signed numbers, the sum can be negative or 0. So the mean can be negative or 0 too.

::: proposition prop:idv-mean-balance (The mean balances the list)
Let $m$ be the mean of a list of $n$ numbers. Subtract $m$ from each number in the list. Then the differences add to 0.
:::

::: proof
Call the sum of the numbers $S$. Then $m = S \div n$, so $m \times n = S$. The sum of the differences is the sum of the numbers, minus $m$ taken $n$ times. That is $S - n \times m = S - S = 0$.
:::

For the temperatures, the differences from $-3$ are $-3$, $1$, $4$, $-1$ and $-1$. Their sum is 0. The values below the mean and the values above it balance, as weights on a seesaw.

::: example ex:idv-mean (Means with negative numbers)
1. The mean of $-2$, $-5$, $-3$ and $-6$ is $(-16) \div 4 = -4$.
2. The mean of $-7$, $3$, $-1$ and $5$ is $0 \div 4 = 0$.
3. A lake level changes by $3$, $-8$, $-1$ and $-2$ cm in four weeks. The mean change is $(-8) \div 4 = -2$ cm each week.
4. The mean of $-1.5$, $-0.5$ and $0.5$ is $(-1.5) \div 3 = -0.5$.
:::

::: example ex:idv-mean-non (A non-example)
Leo finds the mean of $-6$, $-2$, $1$, $-4$ and $-4$. He drops the signs and adds $6 + 2 + 1 + 4 + 4 = 17$. Then he divides: $17 \div 5 = 3.4$. But the days were cold, and four of the five values are below 0. A mean of 3.4 degrees cannot be right. The signs are part of the numbers, and the correct mean is $-3$.
:::

## Finding a missing value

::: example ex:idv-method-mean (A missing temperature)
The mean of the temperatures at 06:00 on four days was $-2$ degrees. On three of the days the temperatures were $-5$, $1$ and $-3$ degrees. Find the temperature on the fourth day.

Step 1. Find the sum that the mean needs: $4 \times (-2) = -8$.

Step 2. Add the three known values: $-5 + 1 + (-3) = -7$.

Step 3. The fourth value is the difference: $-8 - (-7) = -8 + 7 = -1$. The temperature was $-1$ degree.

Step 4. Check: $-5 + 1 + (-3) + (-1) = -8$, and $(-8) \div 4 = -2$.
:::

::: pitfall pit:idv-zero-counts (A value of 0 still counts)
The mean of $-6$, $0$ and $3$ is $(-3) \div 3 = -1$, not $(-3) \div 2$. A day with a temperature of 0 degrees is still a day. Count every value, also the zeros, when you divide.
:::

::: check chk:idv-mean-of-signed-numbers
1. Find the mean of $-8$, $-3$, $2$ and $-7$.
2. Find the mean of $4$, $-9$, $0$, $-2$ and $7$.
3. The mean of three numbers is $-5$. Two of them are $-9$ and $2$. Find the third number.
4. Give three different numbers with the mean 0.
:::
