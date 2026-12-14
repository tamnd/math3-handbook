---
title: Tables and patterns
---

Lay matches on a table to make squares in a row, as in @fig:let-matches. One square takes 4 matches. Two squares take 7, because the second square shares a side with the first. Three squares take 10. How many matches do you need for 100 squares?

::: figure fig:let-matches {fig=s11-let-matches width=0.85}
Squares of matches in a row. Each new square, drawn in colour, needs 3 new matches, because it shares one side with the square before it.
:::

You could lay 100 squares and count, but there is a shorter way. Look at how the picture grows. The first square has a left side, and after that each square adds 3 matches: a top, a bottom and a right side. So $n$ squares take $1 + 3n$ matches, which we write as $3n + 1$. For $n = 100$ you need $301$ matches.

::: definition def:let-table (Table of values) {lean="none: a way to show values, not a statement"}
A **table of values** of an expression lists some numbers for the letter in the top row, and under each number the value of the expression for it.
:::

@fig:let-match-table is the table of values of $3n + 1$ for $n = 1$ to $6$. Check that each value is the number of matches in @fig:let-matches. From each column to the next the value goes up by 3, the number of matches that each new square adds.

::: figure fig:let-match-table {fig=s11-let-match-table width=0.75}
The table of values of $3n + 1$. When $n$ goes up by 1, the value goes up by 3. The 3 in front of $n$ is the step of the table.
:::

## From a table to a picture

Each column of a table is a pair of numbers: $n$ and the value. If you draw each pair as a point, with $n$ to the right and the value up, you get @fig:let-points. The points lie on a straight line. The reason is the step of the table: each step of 1 to the right goes 3 up, the same at every point.

::: figure fig:let-points {fig=s11-let-points width=0.6}
The points with $n$ to the right and $3n + 1$ up, for $n = 0$ to $6$. Each step of $1$ to the right goes $3$ up, so the points lie on one straight line.
:::

## From a table to an expression

When the values of a table go up by the same step each time, you can find an expression for them.

::: example ex:let-find-rule (Find the rule of a table)
A table has the numbers $n = 1, 2, 3, 4$ and the values $5, 9, 13, 17$. Find an expression for the values.

Step 1. Find the step. The values go up by $4$ each time, so the expression starts with $4n$.

Step 2. Compare. For $n = 1$, $4n$ is $4$, but the value is $5$. The value is $1$ more than $4n$.

Step 3. Write the expression: $4n + 1$.

Step 4. Check another column. For $n = 4$, $4 \cdot 4 + 1 = 17$. It agrees.
:::

A square pond has side $n$ metres. A path of square tiles, each 1 metre wide, goes round it, as in @fig:let-border.

::: figure fig:let-border {fig=s11-let-border width=0.3}
A square pond of side $n = 4$ with a border of tiles. Count them: there are $20$, and $4n + 4 = 20$.
:::

::: example ex:let-border (Tiles round a pond)
How many tiles are there round the pond of @fig:let-border?

Each side of the pond has $n$ tiles next to it, which gives $4n$ tiles. The four corners add $4$ more. So the border has $4n + 4$ tiles. For $n = 4$ that is $20$, the count in the figure. For a pond of side $10$ it is $44$.
:::

::: pitfall pit:let-pattern-guess (A table shows a pattern but does not prove it)
A table checks only the numbers in it. The expression $n^2 - n + 41$ gives a prime number for $n = 1, 2, 3$ and for every $n$ up to $40$. But for $n = 41$ its value is $41^2$, which is not prime. To be sure that a rule holds for every $n$, give a reason from the picture or from the letters, as we did for the matches.
:::

::: check chk:let-tables
1. Make the table of values of $2n + 5$ for $n = 0$ to $5$. What is the step?
2. A table has the numbers $n = 1, 2, 3$ and the values $3, 8, 13$. Find an expression for the values.
3. How many matches make 20 squares in a row?
:::
