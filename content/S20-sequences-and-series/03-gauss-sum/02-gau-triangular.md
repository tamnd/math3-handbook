---
title: "Staircases and triangle numbers"
---

In S8 you built staircases of dots with 1, 2, 3, ... dots in the rows. Their counts are the [[triangle-number|triangle numbers]] 1, 3, 6, 10, 15, and so on. We write $T_n$ for the triangle number with $n$ rows, so $T_n = 1 + 2 + \dots + n$. By @prop:gau-first-n,
$$ T_n = \frac{n(n + 1)}{2}. $$
In this section we see the same formula in pictures, and we find more facts about the triangle numbers.

## Two staircases make a rectangle

@fig:gau-staircase (a) builds a staircase of $T_6$ squares, with 1 square in the first column and 6 in the last. A copy of the staircase, turned through half a turn, fits on top of it. Together they fill a rectangle of 6 columns and 7 rows, so $2T_6 = 6 \cdot 7 = 42$ and $T_6 = 21$. This is the picture of the two rows of @fig:gau-rows: each column of the rectangle holds a number $k$ and its partner $7 - k$.

::: figure fig:gau-staircase {fig=s20-gau-staircase width=1}
(a) The staircase of $T_6 = 21$ squares, dark, and a copy of it turned round, light, fill a rectangle of $6 \cdot 7 = 42$ squares. (b) The staircases of $T_6$, dark, and $T_5$, light, fill a square of $6 \cdot 6 = 36$ squares.
:::

## Two neighbours make a square

In @fig:gau-staircase (b) the copy is one step lower. The staircase of $T_5$ fits on top of the staircase of $T_6$, and they fill a square of 6 by 6. So two neighbour triangle numbers add up to a [[square-number|square number]].

::: proposition prop:gau-neighbours (Two neighbour triangle numbers)
For every whole number $n \ge 1$, $T_{n - 1} + T_n = n^2$. Here $T_0 = 0$.
:::

::: proof
By the formula for $T_n$,
$$ T_{n - 1} + T_n = \frac{(n - 1)n}{2} + \frac{n(n + 1)}{2} = \frac{n\left((n - 1) + (n + 1)\right)}{2} = \frac{n \cdot 2n}{2} = n^2. $$
For $n = 1$ the formula gives $T_0 = \frac{0 \cdot 1}{2} = 0$, so the statement is $0 + 1 = 1$, which is true.
:::

For example, $T_9 + T_{10} = 45 + 55 = 100 = 10^2$. The difference of the two neighbours is simpler still: $T_n - T_{n - 1} = n$, since $T_n$ has one more row than $T_{n - 1}$, and that row has $n$ squares.

## Eight staircases and one square

Here is a stranger fact. Take a triangle number, multiply it by 8 and add 1. From $T_1, T_2, T_3, T_4 = 1, 3, 6, 10$ we get 9, 25, 49, 81. These are the squares of 3, 5, 7 and 9.

::: proposition prop:gau-eight (Eight times a triangle number)
For every whole number $n \ge 1$, $8T_n + 1 = (2n + 1)^2$.
:::

::: proof
$8T_n + 1 = 8 \cdot \frac{n(n + 1)}{2} + 1 = 4n^2 + 4n + 1 = (2n + 1)^2$, by the [[square-of-sum|square of a sum]] from S15.
:::

@fig:gau-pinwheel shows the same fact. Four rectangles of $n$ by $n + 1$ squares lie round one small square in the middle, and they fill a square with side $2n + 1$. Each rectangle is two staircases, as in @fig:gau-staircase (a). So the large square holds 8 staircases and 1 more square.

::: figure fig:gau-pinwheel {fig=s20-gau-pinwheel width=0.6}
Eight staircases of $T_3 = 6$ squares, in four pairs, lie round one square in the middle. Together they fill a square of $7 \cdot 7 = 49 = 8 \cdot 6 + 1$ squares.
:::

The fact gives a test. A whole number $m \ge 1$ is a triangle number exactly when $8m + 1$ is the square of a whole number. If $8m + 1 = k^2$, then $k$ is odd, and $m = T_n$ with $n = \frac{k - 1}{2}$.

::: example ex:gau-test (Is it a triangle number?)
Is 210 a triangle number? $8 \cdot 210 + 1 = 1681 = 41^2$. So yes: $210 = T_{20}$, since $\frac{41 - 1}{2} = 20$. Check: $\frac{20 \cdot 21}{2} = 210$.

Is 500 a triangle number? $8 \cdot 500 + 1 = 4001$. But $63^2 = 3969$ and $64^2 = 4096$, so 4001 lies between two neighbour squares and is not a square. So 500 is not a triangle number. It lies between $T_{31} = 496$ and $T_{32} = 528$.
:::

::: check chk:gau-triangular
1. Find $T_{12}$ and $T_{13}$, and check that $T_{12} + T_{13} = 13^2$.
2. Explain with @fig:gau-staircase (a) why $T_n$ is half of $n(n + 1)$.
3. Is 300 a triangle number? Is 400?
4. Which triangle number is $8 \cdot 36 + 1 = 289$ connected to?
:::
