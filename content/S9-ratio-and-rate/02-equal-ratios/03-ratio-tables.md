---
title: Ratio tables
---

The pancakes of Chapter 1 use 2 eggs for every 3 cups of flour. Mai wants to cook for 2 people, for 8 people and for a whole class of 30. She needs a list of the egg and flour amounts that keep the mix the same. A table puts all these equivalent ratios in one place, so that she can read each amount from it.

## Rows, columns and moves

::: definition def:eqr-table (Ratio table) {lean="none: a layout of equivalent ratios; the propositions of this section give the content"}
A **ratio table** is a table with two rows, one for each quantity. Each column holds a pair of numbers, and all the columns are in the same ratio.
:::

@fig:eqr-table is a ratio table for the pancakes. The marked column is the recipe, $2 : 3$. Each other column comes from it by one move, which the hops show. Over the top, $\div 2$ gives 1 egg and 1.5 cups, and $\times 2$ gives 4 eggs and 6 cups. Another $\times 2$ gives 8 eggs and 12 cups. Under the table, $\times 5$ gives 10 eggs and 15 cups.

::: figure fig:eqr-table {fig=s9-eqr-table width=1}
A ratio table for 2 eggs for every 3 cups of flour. The marked column is the recipe. Each hop multiplies or divides both rows by the same number, so every column is in the ratio $2 : 3$.
:::

A hop always acts on the whole column. When you multiply the eggs by 2, you must multiply the cups by 2 too. That is @prop:eqr-same-mix, so each new column is in the same ratio as the old one. The columns need not be in order, and the table need not start at the recipe.

There is a third move. Look at the columns for 4 eggs and for 6 eggs. The first is $4 : 6$ and the second is $6 : 9$. Add them: $4 + 6 = 10$ eggs and $6 + 9 = 15$ cups. The column $10 : 15$ is in the table too. @fig:eqr-add-columns shows this sum.

::: figure fig:eqr-add-columns {fig=s9-eqr-add-columns width=0.7}
Adding two columns of a ratio table. $4 : 6$ and $6 : 9$ are both in the ratio $2 : 3$, and their sum $10 : 15$ is in the ratio $2 : 3$ too.
:::

::: proposition prop:eqr-add-columns (Adding two columns)
If two columns of a ratio table are in the ratio $a : b$, then the column that you get when you add them is in the ratio $a : b$ too.
:::

::: proof
The first column is in the ratio $a : b$, so it is some number $s$ of groups of $a : b$. Its two numbers are $s \times a$ and $s \times b$. In the same way, the second column is $t$ groups of $a : b$, with the numbers $t \times a$ and $t \times b$. Put all the groups together. There are $s + t$ groups of $a : b$, so the top row has $(s + t) \times a$ and the bottom row has $(s + t) \times b$. This is the sum of the two columns, and it is $s + t$ groups of $a : b$. So it is in the ratio $a : b$.
:::

In the pancakes, $4 : 6$ is 2 groups of $2 : 3$ and $6 : 9$ is 3 groups. Their sum is 5 groups, which is $10 : 15$. Two batches of pancakes poured into one bowl make a bigger batch of the same mix. In the same way, you can subtract a smaller column from a larger one: $10 : 15$ take away $4 : 6$ is $6 : 9$.

So a ratio table has three moves:

- multiply both numbers of a column by the same number;
- divide both numbers of a column by the same number;
- add two columns, or subtract a smaller column from a larger one.

## The build-up method

You can use the moves to find a missing value. Start from the column that you know, and build up to the number that you want.

::: example ex:eqr-build-up (Pens)
4 pens cost 10 coins. How much do 14 pens cost?

Step 1. Write the known column: 4 pens and 10 coins. @fig:eqr-build-up shows the whole table.

Step 2. Make columns that are easy to add. $\times 2$ gives 8 pens and 20 coins. Divide that by 4 to get 2 pens and 5 coins.

Step 3. Find columns whose pens add up to 14. $14 = 8 + 4 + 2$.

Step 4. Add those columns. $20 + 10 + 5 = 35$, so 14 pens cost 35 coins.
:::

::: figure fig:eqr-build-up {fig=s9-eqr-build-up width=1}
The build-up method. From 4 pens for 10 coins, make 8 pens for 20 coins and 2 pens for 5 coins. The 14 pens are $8 + 4 + 2$, so they cost $20 + 10 + 5 = 35$ coins.
:::

There are other ways to reach 14. You can divide $4 : 10$ by 2 to get 2 pens for 5 coins, and then multiply by 7 to get 14 pens for 35 coins. A good way is often to go to 1 first: 1 pen costs $10 \div 4 = 2.5$ coins, so 14 pens cost $14 \times 2.5 = 35$ coins. All the ways give the same answer, because every move keeps the ratio.

::: example ex:eqr-table-flour (Pancakes for a class)
How much flour do 30 eggs need, with 2 eggs for every 3 cups?

Step 1. Find a column with an easy number of eggs. The table of @fig:eqr-table has 10 eggs and 15 cups.

Step 2. Multiply that column by 3. $10 \times 3 = 30$ eggs and $15 \times 3 = 45$ cups.

Step 3. Check the ratio. $30 \div 2 = 15$ and $45 \div 3 = 15$, so the column is 15 groups of $2 : 3$. The class needs 45 cups of flour.
:::

## A table that is not a ratio table

Not every table of two rows is a ratio table. Look at this table.

| first row | 2 | 4 | 6 | 8 |
| --- | --- | --- | --- | --- |
| second row | 3 | 5 | 7 | 9 |

Each column adds 2 to both numbers. The first column is $2 : 3$, but the second column $4 : 5$ is not equivalent to $2 : 3$, as @sec:same-mix showed. So this is not a ratio table. To test a table, divide each number in the second row by the number above it. In a ratio table these quotients are all the same.

::: pitfall pit:eqr-table-add (Moves act on both rows)
Mai has a column of 4 eggs and 6 cups. She wants 5 eggs, so she adds 1 egg and 1 cup and writes 5 and 7. That is the additive error of @pit:eqr-add-same. Adding is a move only when you add a whole column of the table. Here she can add the column 1 egg and 1.5 cups, and get 5 eggs and 7.5 cups.
:::

::: check chk:eqr-ratio-tables
1. Copy and complete the ratio table for 3 cups of rice to 5 cups of water: rice 3, 6, 9, 1.5, 30; water 5, ?, ?, ?, ?.
2. A ratio table has the columns $6 : 4$ and $9 : 6$. Use one move to make a column with 15 in the top row.
3. 6 bottles of juice cost 15 coins. Use the build-up method to find the cost of 10 bottles.
4. Is this a ratio table? Top row 2, 3, 4; bottom row 6, 9, 13.
:::
