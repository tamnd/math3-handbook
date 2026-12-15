---
title: The mode, and three measures of centre
---

The school shop sells T-shirts in the sizes S, M, L and XL. Last month it sold 12 in size S, 31 in size M, 20 in size L and 7 in size XL. To order new shirts, the shopkeeper wants to know the size that sells best. A mean size makes no sense, because sizes are categories. The answer is M, the size with the greatest frequency.

## The most frequent value

::: definition def:mid-mode (Mode and measure of centre) {lean="none: the school names for a value of greatest frequency in data, and for the mean, the median and the mode as one-number summaries of where the data lie"}
The **mode** of data is a value with the greatest frequency. Data can have more than one mode, when two or more values share the greatest frequency. The mean, the median and the mode are each called a **measure of centre**: one number that says where the middle of the data lies.
:::

The mode works for categorical data and for numerical data. The mean and the median work only for numerical data, since they add or order the values. In the goals of @fig:mid-table the mode is 1 goal, with 6 matches. In the pocket money at the start of the chapter, the mode is 10.

::: example ex:mid-two-modes (Two modes)
The shoe sizes of 9 pupils are 35, 36, 36, 37, 38, 38, 39, 40, 41. The values 36 and 38 both have the frequency 2, and no value has more. So the data have two modes, 36 and 38.
:::

::: example ex:mid-no-mode (A non-example: a mode that tells nothing)
The heights of 5 pupils are 141, 147, 150, 153 and 160 cm. Each value has the frequency 1, so by the definition each value is a mode. A mode that is every value says nothing about the middle. For data with few equal values, use the median or the mean.
:::

## Moving all the values

Ben's class wrote a test, and the teacher adds a bonus of 3 marks to each pupil. What happens to the three measures of centre? @fig:mid-shift shows small data before and after: the whole dot plot moves 3 to the right.

::: figure fig:mid-shift {fig=s13-mid-shift width=0.85}
The data 2, 3, 3, 4, 6 and the same data with 3 added to each value. The dot plot moves 3 to the right, and so does the mean, from 3.6 to 6.6.
:::

::: proposition prop:mid-shift (Adding a number to each value)
When the same number $k$ is added to each data value, the mean, the median and each mode increase by $k$.
:::

::: proof
Let the data be $x_1, x_2, \ldots, x_n$. The new sum is $(x_1 + k) + (x_2 + k) + \cdots + (x_n + k) = (x_1 + x_2 + \cdots + x_n) + n \times k$. Divide by $n$: the new mean is the old mean plus $k$. Adding $k$ does not change the order of the values, since $x_i \leq x_j$ exactly when $x_i + k \leq x_j + k$. So the values in the middle places are the old ones plus $k$, and so is the median, also when it is the mean of two values. Finally, the value $x + k$ appears in the new data as often as $x$ appears in the old data. So the values of greatest frequency move by $k$ too.
:::

The same kind of proof shows that multiplying each value by a positive number $k$ multiplies the mean, the median and each mode by $k$. For example, prices in coins that all rise by 10% are multiplied by 1.1, and so are their mean and median.

::: example ex:mid-bonus (Using the rule)
The marks of a test have the mean 61, the median 58 and the mode 55. Each pupil gets a bonus of 3 marks. Find the new measures of centre without the data.

Step 1. The bonus adds $k = 3$ to each value.

Step 2. By @prop:mid-shift, the new mean is $61 + 3 = 64$, the new median is $58 + 3 = 61$, and the new mode is $55 + 3 = 58$.
:::

::: pitfall pit:mid-mode-frequency (The mode is a value, not a frequency)
Minh says: "The mode of the goals is 6." But 6 counts the matches with 1 goal, and it is not a count of goals. The mode is the value, 1 goal. Its frequency, 6, says how often the mode occurs.
:::

::: check chk:mid-mode
1. Find the mode of the colours red, blue, red, green, blue, red, yellow.
2. Find the modes of 4, 7, 7, 2, 4, 9, 1.
3. Why does the shop in this section have a mode of the sizes, but no mean?
4. The mean of some temperatures is 12 degrees and the median is 11 degrees. Each temperature drops by 5 degrees. Find the new mean and median.
:::
