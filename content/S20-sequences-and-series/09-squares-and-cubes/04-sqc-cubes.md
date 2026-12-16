---
title: "The sum of cubes"
---

Now add the cubes. Write $C_n = 1^3 + 2^3 + \dots + n^3$ for the sum of the first $n$ cubes. The first sums are
$$ C_1 = 1, \quad C_2 = 9, \quad C_3 = 36, \quad C_4 = 100, \quad C_5 = 225. $$
These are the squares $1^2, 3^2, 6^2, 10^2, 15^2$, and $1, 3, 6, 10, 15$ are the triangle numbers. So we guess that $C_n = T_n^2$. Since $T_n = 1 + 2 + \dots + n$, the guess says: the sum of the first $n$ cubes is the square of the sum of the first $n$ whole numbers. We prove it in three ways.

## Rows of odd numbers

Write the odd numbers $1, 3, 5, 7, \dots$ in rows of 1, 2, 3, 4, ... numbers, as in @fig:sqc-nicomachus. Add each row. The sums are the cubes.

::: figure fig:sqc-nicomachus {fig=s20-sqc-nicomachus width=0.6}
The odd numbers in rows of $1, 2, 3, 4, 5$ numbers. The row sums are $1, 8, 27, 64, 125$, the cubes of $1$ to $5$.
:::

::: proposition prop:sqc-odd-rows (A row of odd numbers)
For every whole number $k \ge 1$, the $k$ odd numbers from $k^2 - k + 1$ to $k^2 + k - 1$ add up to $k^3$.
:::

::: proof
The numbers $k^2 - k + 1, k^2 - k + 3, \dots, k^2 + k - 1$ form an [[arithmetic-sequence]] with the common difference 2. From the first to the last number there are $\frac{(k^2 + k - 1) - (k^2 - k + 1)}{2} + 1 = k$ terms. By @thm:gau-sum, their sum is the number of terms times the mean of the first and the last term: $k \cdot \frac{2k^2}{2} = k^3$.
:::

The rows fit together with no gap. The last number of row $k$ is $k^2 + k - 1$, and the first number of row $k + 1$ is $(k + 1)^2 - (k + 1) + 1 = k^2 + k + 1$, the next odd number. Row 1 starts at 1.

::: theorem thm:sqc-cubes (The sum of the first n cubes)
For every whole number $n \ge 1$,
$$ 1^3 + 2^3 + \dots + n^3 = \left(\frac{n(n + 1)}{2}\right)^2 = T_n^2. $$
:::

::: proof
By @prop:sqc-odd-rows, $1^3 + 2^3 + \dots + n^3$ is the sum of the first $n$ rows of odd numbers. These rows hold $1 + 2 + \dots + n = T_n$ numbers, and they are the first $T_n$ odd numbers, since the rows fit together with no gap. By @prop:gau-odd, the sum of the first $m$ odd numbers is $m^2$. With $m = T_n$, the sum is $T_n^2$.
:::

::: example ex:sqc-cubes-ten (Ten cubes)
$1^3 + 2^3 + \dots + 10^3 = T_{10}^2 = 55^2 = 3025$. The cubes from 11 to 20 add up to $T_{20}^2 - T_{10}^2 = 210^2 - 55^2 = 44\,100 - 3025 = 41\,075$.
:::

## A proof by induction

The induction step for the cubes is short, because two neighbour triangle numbers add up to a square.

::: proof
Here is a second proof of @thm:sqc-cubes. [[induction-base|Base case]]: $1^3 = 1 = T_1^2$. [[induction-step|Induction step]]: assume $C_n = T_n^2$ for some $n \ge 1$. Then $C_{n+1} = T_n^2 + (n + 1)^3$, and we must show that this is $T_{n+1}^2$. By the difference of two squares,
$$ T_{n+1}^2 - T_n^2 = \left(T_{n+1} - T_n\right)\left(T_{n+1} + T_n\right) = (n + 1) \cdot (n + 1)^2 = (n + 1)^3. $$
Here $T_{n+1} - T_n = n + 1$ is the new row of the staircase, and $T_n + T_{n+1} = (n + 1)^2$ by @prop:gau-neighbours. So $C_{n+1} = T_{n+1}^2$, and by induction the theorem holds for every $n \ge 1$.
:::

## A square of products

A third proof uses the multiplication table. Multiply $T_n$ by itself and expand the brackets:
$$ T_n^2 = (1 + 2 + \dots + n)(1 + 2 + \dots + n) = \sum_{i=1}^{n} \sum_{j=1}^{n} i\,j. $$
So $T_n^2$ is the sum of all the numbers in the table of products $i \cdot j$ for $i, j$ from 1 to $n$. Cut the table into L-shapes, as in @fig:sqc-times-table. The L-shape number $k$ holds the row $k$ up to the column $k$, and the column $k$ above the row $k$.

::: figure fig:sqc-times-table {fig=s20-sqc-times-table width=0.42}
The table of products of 1 to 5, cut into five L-shapes. The L-shape of 3 holds $3, 6, 9$ and $6, 3$, with the sum 27.
:::

The L-shape number $k$ holds the row part $k \cdot 1 + k \cdot 2 + \dots + k \cdot k = k\,T_k$ and the column part $1 \cdot k + 2 \cdot k + \dots + (k - 1) \cdot k = k\,T_{k-1}$. By @prop:gau-neighbours, its sum is $k\left(T_k + T_{k-1}\right) = k \cdot k^2 = k^3$. The whole table is the sum of the $n$ L-shapes, so $T_n^2 = 1^3 + 2^3 + \dots + n^3$.

The same cut works with areas. In @fig:sqc-gnomon-square a square of side $T_4 = 10$ is cut into four L-shapes, the L-shape number $k$ with the width $k$. The L-shape number $k$ is made of $k$ squares of side $k$, so its area is $k \cdot k^2 = k^3$. For an even $k$, one of the $k$ squares is cut in two halves, which meet at the bend of the L.

::: figure fig:sqc-gnomon-square {fig=s20-sqc-gnomon-square width=0.42}
A square of side $1 + 2 + 3 + 4 = 10$ cut into L-shapes of the widths 1, 2, 3, 4. The L-shape of width $k$ holds $k$ squares of side $k$. So $10^2 = 1^3 + 2^3 + 3^3 + 4^3$.
:::

## Cubes and squares of sums

The theorem says that the sum of the cubes of $1, 2, \dots, n$ is the square of their sum. This is a fact about the numbers $1, 2, \dots, n$. It is not a rule for sums.

::: pitfall pit:sqc-cube-rule (The cube rule is not a sum rule)
Tom computes $2^3 + 3^3 + 4^3$ as $(2 + 3 + 4)^2 = 81$. But $8 + 27 + 64 = 99$. The rule $\sum k^3 = \left(\sum k\right)^2$ holds when the sum starts at 1 and takes every whole number up to $n$. For other numbers it fails, as the sum of products in @pit:sig-product fails. Tom can write the sum as $C_4 - C_1 = 100 - 1 = 99$.
:::

::: check chk:sqc-cubes
1. Compute $1^3 + 2^3 + \dots + 20^3$.
2. Which odd numbers form row 7 of @fig:sqc-nicomachus? Check that their sum is $7^3$.
3. Compute $\sum_{k=6}^{10} k^3$.
4. Is $C_n$ a square for every $n$? Is $P_n$?
:::
