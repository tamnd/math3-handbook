---
title: "A formula from a table"
---

We write $P_n$ for the sum of the first $n$ squares:
$$ P_n = 1^2 + 2^2 + \dots + n^2 = \sum_{k=1}^{n} k^2. $$
The letter P stands for the pyramid of the opening. We also put $P_0 = 0$, the empty sum. Before we prove anything, we collect numbers and look for a pattern.

## A table of sums

Each sum is the sum before it plus one more square: $P_n = P_{n-1} + n^2$. So the table is easy to make. We put the triangle numbers $T_n = \frac{n(n + 1)}{2}$ of Chapter 3 next to it.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $n^2$ | 1 | 4 | 9 | 16 | 25 | 36 | 49 | 64 | 81 | 100 |
| $P_n$ | 1 | 5 | 14 | 30 | 55 | 91 | 140 | 204 | 285 | 385 |
| $T_n$ | 1 | 3 | 6 | 10 | 15 | 21 | 28 | 36 | 45 | 55 |

The last column answers the question of the opening: the pyramid of 10 layers holds 385 oranges. But the table gives no rule for 30 layers. The sums grow fast, and no pattern is easy to see in the row of $P_n$.

## Divide by the triangle numbers

Each sum of squares is larger than the triangle number below it. How much larger? Divide:
$$ \frac{P_1}{T_1} = 1, \quad \frac{P_2}{T_2} = \frac53, \quad \frac{P_3}{T_3} = \frac{14}{6} = \frac73, \quad \frac{P_4}{T_4} = \frac{30}{10} = 3 = \frac93, \quad \frac{P_5}{T_5} = \frac{55}{15} = \frac{11}{3}. $$
Write all of them as thirds: $\frac33, \frac53, \frac73, \frac93, \frac{11}{3}$. The tops are the odd numbers $3, 5, 7, 9, 11$, and the top for $n$ is $2n + 1$. The other columns fit too: $\frac{P_{10}}{T_{10}} = \frac{385}{55} = 7 = \frac{21}{3}$. In @fig:sqc-ratio all ten ratios lie on one line.

::: figure fig:sqc-ratio {fig=s20-sqc-ratio width=0.6}
The ratios $\frac{P_n}{T_n}$ for $n = 1$ to $10$. They are $1, \frac53, \frac73, 3, \dots, 7$, and all ten points lie on the line $y = \frac{2n + 1}{3}$.
:::

So we guess that $P_n = \frac{2n + 1}{3}\,T_n$ for every $n$. With $T_n = \frac{n(n + 1)}{2}$ the guess becomes
$$ P_n = \frac{n(n + 1)(2n + 1)}{6}. $$
Test it at a column of the table that we did not use: for $n = 8$ it gives $\frac{8 \cdot 9 \cdot 17}{6} = 204$, and the table has 204.

## The table of differences

There is a second way to find the same formula, with the differences of Chapter 1. The differences of the sums are the squares, $P_n - P_{n-1} = n^2$. The differences of the squares are the odd numbers $2n + 1$, and the differences of the odd numbers are all 2. So the third differences of $(P_n)$ are constant (@fig:sqc-differences).

::: figure fig:sqc-differences {fig=s20-sqc-differences width=0.75}
The table of differences of $P_0, P_1, \dots, P_7$. Each number is the difference of the two numbers above it. The first differences are the squares, the second differences are the odd numbers from 3, and the third differences are all 2.
:::

Constant second differences gave a quadratic formula in @thm:npt-second. In the same way, constant third differences give a cubic formula: this is @exr:npt-third of Chapter 1. A cubic $an^3 + bn^2 + cn + d$ has third differences $6a$, so here $6a = 2$ and $a = \frac13$. We find the other three numbers from the table.

::: example ex:sqc-fit-cubic (Fit a cubic)
Let $P_n = \frac13 n^3 + bn^2 + cn + d$. From $P_0 = 0$ we get $d = 0$. From $P_1 = 1$ and $P_2 = 5$ we get
$$ \tfrac13 + b + c = 1, \qquad \tfrac83 + 4b + 2c = 5. $$
So $b + c = \frac23$ and $4b + 2c = \frac73$. Subtract twice the first equation from the second: $2b = 1$, so $b = \frac12$ and $c = \frac16$. Then
$$ P_n = \frac{n^3}{3} + \frac{n^2}{2} + \frac{n}{6} = \frac{2n^3 + 3n^2 + n}{6} = \frac{n(n + 1)(2n + 1)}{6}, $$
since $(n + 1)(2n + 1) = 2n^2 + 3n + 1$. This is the formula of the ratios again.
:::

::: example ex:sqc-twenty (Twenty squares)
Chapter 6 opened with the sum $\sum_{k=1}^{20} k^2$. The formula gives $\frac{20 \cdot 21 \cdot 41}{6} = 2870$. For the 30 layers of the seller, it gives $\frac{30 \cdot 31 \cdot 61}{6} = 9455$ oranges.
:::

::: pitfall pit:sqc-ten-columns (Ten columns are not a proof)
Sara sees that the formula fits all ten columns of the table, and she writes "so it holds for every $n$". This is not a proof, as @pit:npt-few-terms warns. Ten columns fit many rules: a rule can agree with ten columns and fail at the eleventh. The fit of a cubic is a proof only if we know that the third differences are 2 for every $n$, and that needs the formula $P_n - P_{n-1} = n^2$ for every $n$. In @sec:sqc-squares-proof we give complete proofs.
:::

::: check chk:sqc-squares-guess
1. Compute $P_{11}$ from $P_{10} = 385$, and then from the formula.
2. Compute $\frac{P_{12}}{T_{12}}$ with the formula. Is it $\frac{25}{3}$?
3. Use the formula to compute $1^2 + 2^2 + \dots + 50^2$.
4. Is 1240 a sum of the first $n$ squares for some $n$? Try $n = 15$.
:::
