---
title: The median
---

Mai's seven friends tell her how many minutes they read last night: 12, 15, 9, 20, 14, 11 and 18. She wants one number for "a usual time". She puts the times in order, from the shortest to the longest: 9, 11, 12, 14, 15, 18, 20. The middle time is 14 minutes. Three friends read less, and three read more.

## The middle value

::: definition def:mid-median (Median) {lean="none: the school name for the middle value of data in order, with the mean of the two middle values for an even number of values"}
Put the $n$ values of numerical data in order, from the least to the greatest. When $n$ is odd, the **median** is the middle value, the value in place $\dfrac{n + 1}{2}$. When $n$ is even, the median is the mean of the two middle values, in the places $\dfrac{n}{2}$ and $\dfrac{n}{2} + 1$.
:::

@fig:mid-median shows both cases. With 7 values, the middle place is $\dfrac{7 + 1}{2} = 4$, and the median is 14. When an eighth friend reads 25 minutes, the two middle places are 4 and 5, and the median is $(14 + 15) \div 2 = 14.5$.

::: figure fig:mid-median {fig=s13-mid-median width=0.95}
The median of data in order. (a) With 7 values, the median is the fourth value, 14. (b) With 8 values, the median is the mean of the fourth and the fifth values: 14.5.
:::

The median splits the data into two halves of the same size. This is its main property.

::: proposition prop:mid-half (The median splits the data in half)
At most half of the data values are less than the median, and at most half of the data values are greater than the median.
:::

::: proof
Put the $n$ values in order: $x_1 \leq x_2 \leq \cdots \leq x_n$. Let $m$ be the median.

When $n$ is odd, $m$ is $x_p$ with $p = \dfrac{n + 1}{2}$. A value less than $m$ comes before place $p$, so there are at most $p - 1 = \dfrac{n - 1}{2}$ of them. That is less than half of $n$. In the same way, a value greater than $m$ comes after place $p$, and there are at most $\dfrac{n - 1}{2}$ of them.

When $n$ is even, let $p = \dfrac{n}{2}$. Then $m$ is the mean of $x_p$ and $x_{p+1}$, so $x_p \leq m \leq x_{p+1}$. A value less than $m$ is less than $x_{p+1}$, so it comes before place $p + 1$. There are at most $p = \dfrac{n}{2}$ such values. In the same way, a value greater than $m$ comes after place $p$, and there are at most $\dfrac{n}{2}$ of them.
:::

So the median is a "middle" in the sense of counting: it has as many values on its left as on its right, or nearly so. The mean is a "middle" in the sense of balance, as in S8.

## The median from a frequency table

In a frequency table, the values are already in order. We count the places, not the rows.

::: example ex:mid-goals-median (The median number of goals)
Find the median of the goals in @fig:mid-table.

Step 1. There are $n = 20$ matches, an even number. The two middle places are 10 and 11.

Step 2. Count down the table. The value 0 fills places 1 to 3. The value 1 fills places 4 to 9. The value 2 fills places 10 to 14.

Step 3. Places 10 and 11 both hold 2, so the median is $(2 + 2) \div 2 = 2$ goals.
:::

::: example ex:mid-not-median (A non-example: the middle of the list as written)
Mai's friends gave their times in the order 12, 15, 9, 20, 14, 11, 18. The middle of this list is the fourth number, 20. But 20 is the longest time, not a middle one. A median is the middle of the data in order. Without ordering, the "middle" depends on who spoke first.
:::

::: pitfall pit:mid-median-rows (The middle row of a table)
Ben finds the median of the goals table by taking the middle row, the row for 2 goals. Here he is lucky. For a table with the rows 0: 10 matches, 1: 2 matches and 2: 1 match, the middle row is 1. But the median is 0, since 10 of the 13 values are 0. Count the places of the values, not the rows.
:::

::: check chk:mid-median
1. Find the median of 8, 3, 6, 10, 4.
2. Find the median of 8, 3, 6, 10, 4, 7.
3. A frequency table of shoe sizes reads: 36: 2 pupils, 37: 5, 38: 6, 39: 4, 40: 1. Find the median.
4. Can the median of whole numbers be a number that is not a whole number? Give an example.
:::
