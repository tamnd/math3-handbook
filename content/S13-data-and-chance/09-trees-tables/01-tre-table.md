---
title: Tables of outcomes
---

In Chapter 7 we listed the 36 pairs of two dice in a table. The same idea works for any two stages: a coin and a die, two spinners, or two penalties.

## Two stages in a table

::: definition def:tre-table (Two-stage experiment and table of outcomes) {lean="none: the school names for an experiment whose outcomes are pairs, and the grid that lists the pairs"}
An experiment that is done in two steps, a first stage and then a second stage, is a **two-stage experiment**. Its outcomes are pairs: the result of the first stage and the result of the second stage. A **table of outcomes** lists these pairs with the results of the first stage down the left, the results of the second stage across the top, and one pair in each cell.
:::

When each stage has equally likely results, and the first stage does not change the second, the cells of the table are equally likely outcomes. This holds for two dice, for a coin and a die, and for two spinners. Experiments, as in Chapter 8, agree with it.

@fig:tre-coin-die shows the table of a coin and a die.

::: figure fig:tre-coin-die {fig=s13-tre-coin-die width=0.8}
The table of a coin and a die: 2 rows and 6 columns, so 12 outcomes. The shaded cells H2, H4 and H6 form the event "a head and an even number".
:::

::: example ex:tre-coin-die (A coin and a die)
The 12 cells are equally likely. The event "a head and an even number" has 3 cells, so its probability is $\tfrac{3}{12} = \tfrac{1}{4}$. The event "a tail or a 6" has the 6 cells of the row T and the cell H6, so its probability is $\tfrac{7}{12}$.
:::

::: example ex:tre-two-colours (A non-example: a table of colours)
A bag has 2 red counters and 1 blue counter. Leo takes a counter, puts it back, and takes a second one. He draws a table with the rows R and B and the columns R and B, and he gives each of its 4 cells the probability $\tfrac{1}{4}$. But red and blue are not equally likely at each stage. The table must list the counters, $\text{R}_1$, $\text{R}_2$ and B, and then it has $3 \times 3 = 9$ equally likely cells.
:::

## A symmetry of two dice

In the bar graph of the sums of two dice in Chapter 7, the bars go up from 2 to 7 and down again from 7 to 12, as in a mirror. The table explains why.

::: proposition prop:tre-mirror (The sums $s$ and $14 - s$)
For two dice, the sums $s$ and $14 - s$ have the same probability.
:::

::: proof
Turn each die upside down. On a standard die the opposite faces add up to 7. The top face $a$ goes to the bottom, and the opposite face $7 - a$ comes to the top. So the pair $(a, b)$ goes to the pair $(7 - a, 7 - b)$, with the sum $14 - (a + b)$. Each cell with the sum $s$ goes to a cell with the sum $14 - s$, and turning again brings it back. So the two sums have the same number of cells, and the same probability.
:::

So 2 and 12 have the same probability, $\tfrac{1}{36}$, and so do 5 and 9, with $\tfrac{4}{36}$.

::: example ex:tre-spinners (The product of two spinners)
Spinner 1 has three equal parts with the numbers 1, 2 and 3. Spinner 2 has four equal parts with the numbers 1, 2, 3 and 4. Mai spins both and multiplies the two numbers. Find the probability that the product is even.

Step 1. Draw the table with 3 rows and 4 columns. It has 12 equally likely cells.

Step 2. Fill in the products. The row 1 holds 1, 2, 3, 4; the row 2 holds 2, 4, 6, 8; the row 3 holds 3, 6, 9, 12.

Step 3. Count the even products: 2 in the row 1, 4 in the row 2 and 2 in the row 3, so 8 cells.

Step 4. The probability is $\tfrac{8}{12} = \tfrac{2}{3}$. Check with "not even": the 4 odd products 1, 3, 3 and 9 give $1 - \tfrac{4}{12} = \tfrac{2}{3}$.
:::

::: pitfall pit:tre-order (The pairs (1, 2) and (2, 1) are two outcomes)
Leo wants the probability of "a 1 and a 2" with two dice. He counts one cell, and he gets $\tfrac{1}{36}$. But the first die can show 1 and the second 2, or the other way round. These are two different cells, so the probability is $\tfrac{2}{36} = \tfrac{1}{18}$. Paint one die red, and the two outcomes are easy to tell apart.
:::

::: check chk:tre-table
1. Draw the table of two coins. Find the probability of one head and one tail.
2. Use @fig:tre-coin-die. Find the probability of a tail and a number greater than 4.
3. With two dice, find the probability of the sum 10. Which other sum has the same probability?
4. Two spinners each have the numbers 1, 2 and 3 on equal parts. Find the probability that the two numbers are equal.
:::
