---
title: "Two proofs for the sum of squares"
---

A pile of balls with a square base has a name. Fruit sellers build it with oranges, and old forts built it with cannonballs.

::: definition def:sqc-pyramidal (Square pyramidal number)
For a whole number $n \ge 1$, the $n$th **square pyramidal number** is
$$ P_n = 1^2 + 2^2 + \dots + n^2 = \sum_{k=1}^{n} k^2. $$
It is the number of balls in a pyramid with $n$ layers, in which the layer number $k$ from the top is a square of $k$ by $k$ balls.
:::

@fig:sqc-layers shows the layers of a pyramid with 4 layers.

::: figure fig:sqc-layers {fig=s20-sqc-layers width=0.6}
The four layers of a pyramid with 4 layers, seen from above. They hold 1, 4, 9 and 16 balls, so the pyramid holds $P_4 = 30$ balls.
:::

The first square pyramidal numbers are 1, 5, 14, 30, 55, 91. Each is the sum of the [[square-number|square numbers]] up to a point, as the triangle numbers are the sums of the whole numbers.

## A proof by induction

::: theorem thm:sqc-squares (The sum of the first n squares)
For every whole number $n \ge 1$,
$$ 1^2 + 2^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6}. $$
:::

::: proof
We use [[mathematical-induction|proof by induction]], as in @thm:dmn-principle. Let $P(n)$ be the statement of the theorem.

[[induction-base|Base case]]. For $n = 1$ the left side is $1^2 = 1$, and the right side is $\frac{1 \cdot 2 \cdot 3}{6} = 1$.

[[induction-step|Induction step]]. Let $n \ge 1$, and assume that $1^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6}$. This is the [[induction-assumption|induction hypothesis]]. We must show that $1^2 + \dots + n^2 + (n + 1)^2 = \frac{(n + 1)(n + 2)(2n + 3)}{6}$. By the induction hypothesis, the left side is
$$ \frac{n(n + 1)(2n + 1)}{6} + (n + 1)^2 = \frac{(n + 1)\left(n(2n + 1) + 6(n + 1)\right)}{6} = \frac{(n + 1)(2n^2 + 7n + 6)}{6}. $$
Since $(n + 2)(2n + 3) = 2n^2 + 7n + 6$, this is the right side.

By induction, $P(n)$ is true for every $n \ge 1$.
:::

In the step, we took out the common factor $n + 1$ before we multiplied. This keeps the numbers small, and it shows the factor $n + 1$ that the right side needs. Look for the common factors of the new term and the old sum before you expand.

The proof by induction checks the formula. It does not tell us where the formula comes from. The next proof shows why the factor $2n + 1$ appears.

## Three triangles of numbers

Write the number $k$ in row $k$ of a triangle, $k$ times. For $n = 4$ the rows are $1$; $2, 2$; $3, 3, 3$; $4, 4, 4, 4$. The row number $k$ holds $k \cdot k = k^2$, so the whole triangle holds $P_n$. Now turn the triangle so that another side is at the bottom, and turn it once more (@fig:sqc-triangles).

::: figure fig:sqc-triangles {fig=s20-sqc-triangles width=0.95}
Three triangles of numbers for $n = 4$. In (a) the row number $k$ holds the number $k$, $k$ times. The triangles (b) and (c) are (a) turned, so each holds $1 + 4 + 9 + 16 = 30$ too. In (d) each place holds the sum of the three numbers at that place, and that sum is always 9.
:::

::: proposition prop:sqc-three (Three triangles)
For every whole number $n \ge 1$, $3P_n = (2n + 1)\,T_n$.
:::

::: proof
Number the places of the triangle by the row $i$ from the top and the position $j$ in the row, with $1 \le j \le i \le n$. There are $1 + 2 + \dots + n = T_n$ places. Fill three triangles:
$$ A(i, j) = i, \qquad B(i, j) = n - (i - j), \qquad C(i, j) = n - (j - 1). $$
In $A$, the number $k$ fills the row $k$, so it appears $k$ times. In $B$, the number $k$ fills the places with $i - j = n - k$. These are the places $(n - k + j, j)$ for $j = 1, \dots, k$, so $k$ appears $k$ times again. In $C$, the number $k$ fills the places with $j = n - k + 1$, which are the rows $i = n - k + 1, \dots, n$: again $k$ places. So each triangle holds $\sum_{k=1}^{n} k \cdot k = P_n$.

At every place, $A + B + C = i + n - i + j + n - j + 1 = 2n + 1$. So the three triangles together hold $T_n$ places with $2n + 1$ at each, and $3P_n = (2n + 1)T_n$.
:::

Divide by 3 and put in $T_n = \frac{n(n + 1)}{2}$: we get $P_n = \frac{(2n + 1)n(n + 1)}{6}$, which is @thm:sqc-squares once more. This proof also explains the ratio $\frac{P_n}{T_n} = \frac{2n + 1}{3}$ that we saw in @fig:sqc-ratio.

## Sums over a part of the range

With the formula and the split rule @prop:sig-split, we can add the squares over any range of whole numbers.

::: example ex:sqc-part-range (Squares from 11 to 20)
By @prop:sig-split,
$$ \sum_{k=11}^{20} k^2 = P_{20} - P_{10} = 2870 - 385 = 2485. $$
The second sum stops at 10, one before the start of the range.
:::

::: example ex:sqc-pile-top (A pile without its top)
Lan has a pile of oranges whose bottom layer is a square of 12 by 12 and whose top layer is a square of 5 by 5. The top of the pyramid, the layers of 1 to 4 by 4, is missing. The pile holds $P_{12} - P_4 = \frac{12 \cdot 13 \cdot 25}{6} - 30 = 650 - 30 = 620$ oranges.
:::

## A pyramid that is a square

Can the balls of a square pyramid be laid out again as one flat square? For $n = 1$, yes: one ball. For $n = 24$,
$$ P_{24} = \frac{24 \cdot 25 \cdot 49}{6} = 4 \cdot 25 \cdot 49 = 4900 = 70^2. $$
So a pyramid of 24 layers holds the same number of balls as a square of 70 by 70. @fig:sqc-cannonball shows that no other $n$ up to 30 works. Édouard Lucas asked in 1875 if there are other values of $n$, and the answer is no. The proof needs much more than this book: G. N. Watson gave the first complete proof in 1918 [@pletser2014].

::: figure fig:sqc-cannonball {fig=s20-sqc-cannonball width=0.8}
For $n = 1$ to $30$, the part after the point of $\sqrt{P_n}$. For example, $\sqrt{P_2} = \sqrt5 = 2.236\dots$, so the bar for $n = 2$ has the height $0.236\dots$. The part is 0 only for $n = 1$ and $n = 24$, where $P_n$ is a square.
:::

::: check chk:sqc-squares-proof
1. Compute $P_{30}$ with @thm:sqc-squares.
2. Compute $\sum_{k=21}^{30} k^2$.
3. In the triangle $B$ of the proof of @prop:sqc-three with $n = 5$, which number is at the place $i = 5$, $j = 2$?
4. Check $3P_6 = 13 \cdot T_6$ with numbers.
:::
