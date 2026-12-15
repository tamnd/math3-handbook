---
title: Count by columns
---

An array has rows, and it also has columns. You can count the same array in two ways. @fig:arr-count shows the chairs of the show as counters, 3 rows of 5. In (a), Lan counts by rows: 5, 10, 15. In (b), Kim counts by columns. Each column has 3 chairs, and there are 5 columns: 3, 6, 9, 12, 15.

::: figure fig:arr-count {fig=s3-arr-count width=1}
One array, two ways to count. (a) By rows: 3 rows of 5. (b) By columns: 5 columns of 3.
:::

Both girls find 15 chairs. They count the same chairs, so they must find the same number. Lan writes $3 \times 5 = 15$. Kim writes $5 \times 3 = 15$.

::: proposition prop:arr-columns (Rows or columns)
An array with 3 rows of 5 also has 5 columns of 3. So $3 \times 5$ and $5 \times 3$ count the same things, and $3 \times 5 = 5 \times 3$.
:::

::: proof (Why it works)
Each chair is in one row and in one column. When you count by rows, you count every chair once. When you count by columns, you also count every chair once. So both counts give the number of chairs.
:::

Chapter 4 shows that this works for every multiplication. For now, use it to pick the easier count. For 4 rows of 10, count by rows in tens: 10, 20, 30, 40. That is faster than 10 columns of 4.

::: example ex:arr-muffins (A muffin tray)
A muffin tray has 2 rows of 6 cups. Count in sixes, 2 steps: 6, 12. Or count the columns: there are 6 columns of 2, so count in twos: 2, 4, 6, 8, 10, 12. Both ways give 12 cups.
:::

::: pitfall pit:arr-corner-twice (Count each thing once)
Ben counts the dots in the top row of an array of 3 rows of 4, and then the dots in the first column: $4 + 3 = 7$. But the dot in the corner is in both, and the other dots are in neither. Count all the rows, or all the columns.
:::

::: check chk:arr-columns
1. An array has 4 rows of 2. How many columns are there? How many in each column?
2. Write two multiplications for an array of 2 rows of 10. How many are there in all?
3. Which is the faster count for 5 rows of 2: by rows or by columns?
:::
