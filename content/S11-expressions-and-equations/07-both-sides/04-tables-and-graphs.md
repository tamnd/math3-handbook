---
title: Tables and graphs
---

Ana has 4 euros in her money box and saves 3 euros every week. Ben has 10 euros and saves 1 euro every week. After $x$ weeks Ana has $3x + 4$ euros and Ben has $x + 10$ euros. When do they have the same amount? This is the question $3x + 4 = x + 10$ again, the equation of Mia's marbles. @fig:bot-table answers it with a [[table-of-values|table of values]].

::: figure fig:bot-table {fig=s11-bot-table width=0.85}
The savings of Ana and Ben week by week. In week 3 both have 13 euros. The last row shows Ana's amount minus Ben's: it grows by 2 each week, so it is 0 only in week 3.
:::

Read the table from left to right. At the start Ben has 6 euros more. Each week Ana saves 2 euros more than Ben, so the gap shrinks by 2. After 3 weeks the gap is 0, and both have 13 euros. After that, Ana has more. So $x = 3$ is the solution, and the last row shows that there is no other one.

## The table method

A table of values of both sides finds a solution in the column where the two sides agree. It is a good first try when the solution is a small whole number.

::: example ex:bot-table (Solving with a table)
Solve $5x - 3 = 2x + 9$ with a table.

Step 1. Make a row for each side, and fill in $x = 1, 2, 3, 4, 5$.

Step 2. Look for the column where the rows agree. In @fig:bot-sign-table they agree at $x = 4$, where both sides are 17.

Step 3. Look at the gap between the rows. It changes by 3 from column to column, so the rows agree in one column only. The solution is $x = 4$.
:::

## The graph method

We can also draw each side of $3x + 4 = x + 10$ as a line. Take the points $(x, 3x + 4)$ for Ana and the points $(x, x + 10)$ for Ben. Each set of points lies on a straight line, as in @fig:bot-graph. The two lines cross at one point.

::: figure fig:bot-graph {fig=s11-bot-graph width=0.7}
The lines $y = 3x + 4$ and $y = x + 10$ cross at the point $(3, 13)$. Drop a line from the crossing point to the $x$-axis to read the solution $x = 3$.
:::

At the crossing point both lines have the same height. So the first coordinate of the crossing point is a solution of the equation, and the second coordinate is the common value of the two sides.

::: remark rem:bot-graph (Solutions are crossing points)
A number $s$ is a solution of the equation $A = B$ exactly when the graphs of $y = A$ and $y = B$ meet at a point with first coordinate $s$. For a linear equation the graphs are straight lines. Two lines with different steepness cross at exactly one point, which matches @prop:bot-one-solution.
:::

The steepness of a line is the coefficient of $x$. Ana's line climbs 3 for each step of 1 to the right, and Ben's line climbs 1. Chapter 12 and later volumes say more about steepness.

## When the table misses the answer

A table with whole numbers can miss a solution. The equation $6x + 5 = 2x + 7$ has the solution $\frac{1}{2}$, which lies between the columns $x = 0$ and $x = 1$. At $x = 0$ the left side is smaller, at $x = 1$ it is larger, so the sides change order between them. @fig:bot-between fills in the columns between 0 and 1.

::: figure fig:bot-between {fig=s11-bot-between width=0.7}
The two sides of $6x + 5 = 2x + 7$ for $x$ from 0 to 1 in steps of $\frac{1}{4}$. The sides agree at $x = \frac{1}{2}$, where both are 8.
:::

A graph shows the same thing: the lines cross between the grid lines. You can see roughly where they cross, but not the exact value. So a table or a graph helps you guess, and the moves of @sec:moving-terms find the exact answer.

## Lines that never meet

Here is a non-example: an equation that no table and no graph can solve. Take $x + 2 = x + 5$. The right side is always 3 more than the left side. @fig:bot-parallel shows the lines $y = x + 5$ and $y = x + 2$.

::: figure fig:bot-parallel {fig=s11-bot-parallel width=0.7}
The lines $y = x + 5$ and $y = x + 2$ have the same steepness. The gap between them is 3 at every $x$, so they never meet.
:::

The lines never cross, so the equation has no solution. With the moves you see the same thing: take $x$ from both sides, and you get $2 = 5$, which is false. This happens when $a = c$ in $ax + b = cx + d$, and Chapter 12 studies it.

::: pitfall pit:bot-read-graph (A graph gives a guess)
The lines of $6x + 5 = 2x + 7$ cross near $x = 0.5$. You can misread it as $x = 0.4$ or $x = 0.6$. Treat a value from a graph as a guess, and check it by substitution: $6 \cdot 0.4 + 5 = 7.4$ and $2 \cdot 0.4 + 7 = 7.8$, so $0.4$ is not a solution.
:::

::: check chk:bot-tables
1. Make a table of $2x + 1$ and $x + 4$ for $x = 0$ to $5$. Where do the rows agree?
2. Without drawing: where do the lines $y = 4x - 1$ and $y = 2x + 5$ cross?
3. Do the lines $y = 2x + 1$ and $y = 2x - 3$ cross? Explain with the equation $2x + 1 = 2x - 3$.
:::
