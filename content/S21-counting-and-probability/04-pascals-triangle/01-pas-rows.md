---
title: "The rows of the triangle"
---

We put the binomial coefficients in a table. We number the rows from 0, and in each row we number the places from 0.

::: definition def:pas-triangle (Pascal's triangle)
**Pascal's triangle** is the table of the binomial coefficients in which row $n$ holds the $n + 1$ numbers
$$ \binom{n}{0}, \ \binom{n}{1}, \ \binom{n}{2}, \ \dots, \ \binom{n}{n}. $$
The number in place $k$ of row $n$ is $\binom{n}{k}$. We write each row below the row before it, with the middle of all rows on one vertical line.
:::

So row 0 is $\binom{0}{0} = 1$, row 1 is $1, 1$, and row 4 is $\binom{4}{0}, \dots, \binom{4}{4} = 1, 4, 6, 4, 1$. @fig:pas-opening shows rows 0 to 7. In that figure we built the rows by sums. @sec:pas-rule proves that the sums give the binomial coefficients.

## What the rows show

The facts of Chapter 3 become patterns in the rows.

1. Each row starts and ends with 1, because $\binom{n}{0} = \binom{n}{n} = 1$. There is one way to choose nothing, and one way to choose all the objects.
2. Each row is the same from left to right and from right to left, because $\binom{n}{k} = \binom{n}{n - k}$ (@thm:cmb-symmetry). The vertical line through the top is a line of symmetry of the triangle.
3. The number in place 1 of row $n$ is $\binom{n}{1} = n$, the number of the row.
4. The numbers in place 2 are $\binom{2}{2}, \binom{3}{2}, \binom{4}{2}, \dots = 1, 3, 6, 10, 15, \dots$. These are the [[triangle-number|triangle numbers]], because $\binom{n}{2} = \frac{n (n - 1)}{2}$.
5. The sum of row $n$ is $2^n$ (@cor:cmb-sum).

::: example ex:pas-row-sums (The row sums)
The sums of rows 0 to 6 are
$$ 1, \quad 1 + 1 = 2, \quad 1 + 2 + 1 = 4, \quad 8, \quad 16, \quad 32, \quad 1 + 6 + 15 + 20 + 15 + 6 + 1 = 64. $$
Each sum is double the sum before it. @sec:pas-rule explains this: each number of a row goes into two numbers of the next row.
:::

::: example ex:pas-middle (The middle of a row)
Row 8 is $1, 8, 28, 56, 70, 56, 28, 8, 1$. It has 9 numbers, so it has one number in the middle, $\binom{8}{4} = 70$. Row 7 has 8 numbers, and two equal numbers $\binom{7}{3} = \binom{7}{4} = 35$ are in the middle. In each row the numbers increase up to the middle and then decrease (@exr:pas-increase).
:::

::: pitfall pit:pas-count-from-zero (The rows start at row 0)
The top row is row 0, and the first place of a row is place 0. So the sixth row from the top is row 5, and the third number of row 6 is $\binom{6}{2} = 15$, not $\binom{6}{3} = 20$. Row $n$ has $n + 1$ numbers.
:::

::: check chk:pas-rows
1. Write row 6 with the formula of @thm:cmb-formula.
2. Which row has 12 as its second number? Write the first three numbers of that row.
3. What is the sum of row 9?
4. In which places of row 7 is the number 21?
:::
