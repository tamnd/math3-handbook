---
title: The mean from a frequency table
---

Leo's football club played 20 matches this year. He wrote down the goals the club scored in each match, and made a frequency table. @fig:mid-table shows the dot plot and the table. To find the mean, he could write out all 20 numbers and add them. But the table already holds the facts he needs.

::: figure fig:mid-table {fig=s13-mid-table width=0.9}
The goals in 20 matches. The third column of the table multiplies each number of goals by the number of matches with it. The totals are 20 matches and 36 goals.
:::

## The rule for a table

Recall from S8 that the mean of $n$ data values is their sum divided by $n$. In a frequency table, equal values are counted together. Three matches had 0 goals, six matches had 1 goal, and so on.

::: proposition prop:mid-table (The mean from a frequency table)
A frequency table has the values $v_1, v_2, \ldots, v_k$ with the frequencies $f_1, f_2, \ldots, f_k$. The number of data values is $n = f_1 + f_2 + \cdots + f_k$, and the mean of the data is
$$\frac{v_1 \times f_1 + v_2 \times f_2 + \cdots + v_k \times f_k}{n}.$$
:::

::: proof
Each data value appears in exactly one row of the table, so the number of data values is the sum of the frequencies. To add all the data values, group the equal ones. The value $v_1$ appears $f_1$ times, and $f_1$ copies of $v_1$ add up to $v_1 \times f_1$. The same holds for each row. So the sum of all the data values is $v_1 \times f_1 + v_2 \times f_2 + \cdots + v_k \times f_k$. The mean is this sum divided by $n$.
:::

::: example ex:mid-goals (The mean number of goals)
Find the mean number of goals in @fig:mid-table.

Step 1. Multiply each value by its frequency: $0 \times 3 = 0$, $1 \times 6 = 6$, $2 \times 5 = 10$, $3 \times 4 = 12$ and $4 \times 2 = 8$.

Step 2. Add the products: $0 + 6 + 10 + 12 + 8 = 36$. The club scored 36 goals in all.

Step 3. Add the frequencies: $3 + 6 + 5 + 4 + 2 = 20$ matches.

Step 4. Divide: $36 \div 20 = 1.8$. The mean is 1.8 goals in a match.
:::

No match had 1.8 goals. The mean need not be a data value, and for counts it need not be a whole number. It says that 36 goals in 20 matches is as many as 1.8 goals in each match.

::: example ex:mid-not-table-mean (A non-example: the mean of the first column)
Sam adds the five values in the first column and divides by 5: $(0 + 1 + 2 + 3 + 4) \div 5 = 2$. This is not the mean of the data. It treats each number of goals as if it happened in one match. The 6 matches with 1 goal count six times in the data, and only once in Sam's sum.
:::

## Estimating the mean from a grouped table

In Chapter 2, Leo grouped the 30 heights of his class into intervals of 5 cm. The grouped table does not give the exact heights. But we can estimate the mean: we take the middle of each interval for all the values in it.

::: example ex:mid-estimate (Estimating the mean height)
The intervals from 135 to under 175 cm have the frequencies 2, 3, 7, 8, 4, 3, 2 and 1.

Step 1. The middles of the intervals are 137.5, 142.5, 147.5, 152.5, 157.5, 162.5, 167.5 and 172.5.

Step 2. Multiply each middle by its frequency and add: $137.5 \times 2 + 142.5 \times 3 + \cdots + 172.5 \times 1 = 4{,}580$.

Step 3. Divide by 30: $4{,}580 \div 30 \approx 152.7$ cm.
:::

The exact heights of Chapter 2 add up to 4,560, so the true mean is $4{,}560 \div 30 = 152$ cm. The estimate is close. It is only an estimate, because in each interval some heights are below the middle and some above.

::: pitfall pit:mid-rows (Dividing by the number of rows)
Kim adds the products of the goals table and gets 36. Then she divides by 5, the number of rows, and gets 7.2 goals in a match. No match had more than 4 goals, so 7.2 cannot be right. Divide by the number of data values, the sum of the frequencies.
:::

::: check chk:mid-mean
1. A table of the pets of 10 pupils reads: 0 pets: 4 pupils, 1 pet: 3, 2 pets: 2, 3 pets: 1. Find the mean number of pets.
2. Why can the mean number of goals be 1.8, although no match had 1.8 goals?
3. The mean of a frequency table is always between the least and the greatest value. Check this for the goals.
4. Ten parcels have masses from 0 to under 2 kg (4 parcels) and from 2 to under 4 kg (6 parcels). Estimate the mean mass.
:::
