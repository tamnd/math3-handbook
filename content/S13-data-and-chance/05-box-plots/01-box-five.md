---
title: The five-number summary
---

In Chapter 4 we found five numbers for the homework times: the least value, the lower quartile, the median, the upper quartile and the greatest value. These five numbers describe data in a short form. They say where the data start and end, where the middle is, and where the middle half lies.

## Five numbers for any data

::: definition def:box-five (Five-number summary) {lean="none: the school name for the list of the least value, the two quartiles, the median and the greatest value of data"}
The **five-number summary** of numerical data is the list of five numbers: the least value, the lower quartile $Q_1$, the [[data-median|median]], the upper quartile $Q_3$ and the greatest value.
:::

By Chapter 4, the five numbers are always in order, from the smallest to the largest. Two measures of spread can be read from them: the [[data-range|range]] is the last number minus the first, and the [[interquartile-range]] is the fourth number minus the second.

::: example ex:box-books (The books of 11 pupils)
Eleven pupils say how many books they read last year: 12, 5, 21, 8, 2, 10, 7, 12, 4, 15, 5. Find the five-number summary.

Step 1. Put the values in order: 2, 4, 5, 5, 7, 8, 10, 12, 12, 15, 21.

Step 2. There are 11 values, so the median is the sixth value, 8.

Step 3. The lower half is the first five values, 2, 4, 5, 5, 7. Its median is 5, so $Q_1 = 5$.

Step 4. The upper half is the last five values, 10, 12, 12, 15, 21. Its median is 12, so $Q_3 = 12$.

Step 5. The least value is 2 and the greatest is 21. The five-number summary is 2, 5, 8, 12, 21.

The range is $21 - 2 = 19$ books, and the interquartile range is $12 - 5 = 7$ books.
:::

::: example ex:box-not-five (A non-example: the mean in the middle)
Leo writes 2, 5, 9.2, 12, 21 for the books. The sum of the values is 101, and $101 \div 11$ is about 9.2, so his middle number is the mean. This list is not the five-number summary. Its middle number must be the median, 8. The five-number summary uses only values in order, so the mean has no place in it.
:::

## A change of unit

Data are often measured in one unit and then written in another: minutes in seconds, or metres in centimetres. Then every value is multiplied by the same number. Sometimes the same number is added to every value, as with a bonus of 3 marks. The five numbers follow the change.

::: proposition prop:box-scale (The five numbers follow a change of unit)
Let $k$ be a number and $c > 0$. If we add $k$ to each value of data, each number of the five-number summary grows by $k$. If we multiply each value by $c$, each number of the five-number summary is multiplied by $c$.
:::

::: proof
Adding $k$ keeps the values in the same order, and so does multiplying by $c > 0$. So the least value, the greatest value and the two halves are made of the same places as before. Each of the five numbers is a value at some place, or the mean of the values at two places. A value $x$ becomes $x + k$, and the mean of two values $a$ and $b$ becomes $\dfrac{(a + k) + (b + k)}{2} = \dfrac{a + b}{2} + k$. In the same way, the value $x$ becomes $c \times x$, and the mean of $a$ and $b$ becomes $\dfrac{c \times a + c \times b}{2} = c \times \dfrac{a + b}{2}$.
:::

For example, seven swimmers need 2, 3, 3, 4, 5, 6 and 8 minutes for a long swim. The five-number summary is 2, 3, 4, 6, 8 minutes. In seconds every value is multiplied by 60, so the five-number summary is 120, 180, 240, 360, 480 seconds. We do not have to find the quartiles again.

::: pitfall pit:box-unsorted (Five numbers from unsorted data)
Kim takes the third, sixth and ninth values of the books as they were written: 21, 10 and 4. These are not the quartiles and the median. The places count only in the data in order. Always put the values in order first, and check that the five numbers you find are in order too.
:::

::: check chk:box-five
1. Find the five-number summary of 9, 3, 7, 1, 12, 5, 8.
2. Find the five-number summary of 4, 6, 6, 7, 9, 10, 11, 15.
3. Some lengths have the five-number summary 12, 15, 18, 22, 30 cm. Give the five-number summary in millimetres.
4. Data have the five-number summary 3, 8, 11, 14, 20. Find the range and the interquartile range.
:::
