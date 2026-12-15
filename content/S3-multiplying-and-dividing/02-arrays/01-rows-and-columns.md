---
title: Rows and columns
---

Look at the stamps in @fig:arr-rows (a). They are in lines that go across: these are the rows. They are also in lines that go down: these are the columns. Each row has the same number of stamps. Things in rows and columns like this are an **array**.

::: figure fig:arr-rows {fig=s3-arr-rows width=1}
(a) An array of stamps: 3 rows, with 4 stamps in each row. (b) Buttons in rows that are not the same length: this is not an array.
:::

The stamps make 3 rows of 4. Each row is a group of 4, so the array is 3 groups of 4: $3 \times 4$. Count in fours, one step for each row: 4, 8, 12. There are 12 stamps.

::: proposition prop:arr-rows (An array is equal groups)
An array with 3 rows and 4 in each row has $3 \times 4$ things. Each row is one group. The number of rows is the number of groups, and the number in a row is the size of each group.
:::

::: proof (Why it works)
In an array, every row has the same number of things. So the rows are equal groups. There is one group for each row. You learned in @sec:times-sign that 3 groups of 4 is $3 \times 4$.
:::

The buttons in @fig:arr-rows (b) are in rows, but the rows do not have the same length. They are not an array. To count them, add the rows: $4 + 2 + 3 = 9$.

::: example ex:arr-window (A window)
A window has small glass panes in 2 rows, with 3 panes in each row. That is an array of 2 rows of 3. So there are $2 \times 3 = 6$ panes. Count in threes: 3, 6.
:::

::: pitfall pit:arr-rows-not-things (Rows are not things)
Ben sees 3 rows of 4 stamps. He says: "3 and 4, so there are 7 stamps." But 3 is the number of rows, and 4 is the number in each row. Neither one is a stamp count. Count the stamps in steps of 4: 4, 8, 12.
:::

::: check chk:arr-rows
1. An array has 2 rows, with 5 dots in each row. Write a multiplication. How many dots are there?
2. Rows of 3, 3 and 2 counters: is this an array?
3. Draw an array of 4 rows of 2 dots. How many dots are there?
:::
