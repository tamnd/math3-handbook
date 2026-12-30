---
title: The fangcheng rule
---

The eighth chapter of the Nine Chapters is called *fangcheng*, and its rule is the **fangcheng rule**: elimination on the columns of a counting board. You met the first moves in @sec:cnin-opening. This section gives the rest of the rule in Mikami's translation and proves that it works. Then it follows the rule into a problem where a number must be taken from nothing.

## The rule in the text

Mikami translates the rule in short commands, each with his explanation [@mikami1913, pp. 18-19]. The command for the first move ends with the words "directly leave out". He explains: "This means to subtract the terms in the right column as often as possible from the corresponding terms of the middle column thus multiplied" (p. 19). The command is repeated for the left column, and then for the second class of the left column with the middle column. The board is now in the form $(3, 2, 1, 39)$, $(0, 5, 1, 24)$, $(0, 0, 36, 99)$, with columns written as rows.

The text then finds the answer without fractions. In the last column, the 36 that is left at the top is the *fa*, the divisor. The 99 is the *shih*, the dividend for the third class (p. 19). For the second class, multiply the measure 24 of the middle column by the divisor and take away the dividend of the third class: $36 \cdot 24 - 99 = 765$. Divide by the 5 bundles of the second class, and the dividend is 153. For the first class, $36 \cdot 39 - 2 \cdot 153 - 99 = 999$, and $999/3 = 333$. Last, divide the three dividends by the divisor:
$$ \frac{333}{36} = 9\tfrac14, \qquad \frac{153}{36} = 4\tfrac14, \qquad \frac{99}{36} = 2\tfrac34. $$
In this problem every division before the last step is exact. That is a property of these numbers, and not of the method.

## The modern statement

Write the system as $\sum_{i} a_{ki} x_i = b_k$ for $k = 1, \dots, n$, with integer $a_{ki}$ and $b_k$. Column $k$ of the board holds equation $k$: the numbers $a_{k1}, \dots, a_{kn}$ from the top, and $b_k$ at the foot. A *move with pivot column* $j$ *in row* $i$ takes a column $k \ne j$ and replaces it by
$$ a_{ji} \cdot (\text{column } k) - a_{ki} \cdot (\text{column } j). $$
In equations, it replaces equation $k$ by $a_{ji}$ times itself less $a_{ki}$ times equation $j$. The fangcheng rule makes the moves with pivot column $j$ in row $j$, for $j = 1, \dots, n - 1$ and each $k > j$.

::: proposition prop:cnin-fangcheng (The fangcheng rule is elimination) {lean="none: the proof is the row operation lemma of A1 applied to the transposed board, and the statement fixes the order of the moves in prose"}
Suppose that at each step the pivot $a_{jj}$ of the current board is not 0. Then:

1. each move keeps the set of solutions of the system;
2. after the moves of the rule, column $k$ has zeros in rows $1, \dots, k - 1$;
3. if the last entry $d_n$ of row $n$ in column $n$ is not 0, the system has exactly one solution, and back substitution gives it;
4. every entry of the board stays an integer until back substitution.
:::

::: proof
1. A move multiplies equation $k$ by the nonzero number $a_{ji}$, and then adds $-a_{ki}$ times equation $j$. Each of these two row operations keeps the set of solutions (@thm:row-operations-preserve). So does the move, and equation $k$ can be got back as (new equation $k$ $+$ $a_{ki}$ times equation $j$)$/a_{ji}$.
2. We use induction on $j$. The move with pivot column $j$ in row $j$ puts $a_{jj}a_{kj} - a_{kj}a_{jj} = 0$ in row $j$ of column $k$. By the induction hypothesis, both column $j$ and column $k$ have zeros in rows $1, \dots, j - 1$. A combination of the two columns keeps these zeros.
3. By (2), the system is now triangular, and its diagonal entries are the pivots, which are not 0. The last equation is $d_n x_n = b^{\prime}_n$, so $x_n$ is fixed. Each equation above it then fixes one more unknown, from the bottom up. By (1), the triangular system and the first system have the same solutions.
4. A move forms products and differences of integers.
:::

Read the board with its columns as rows, and the rule is the [[gaussian-elimination|elimination]] of A1 on the transposed system. The one difference is the move itself. A1 divides by the pivot, and the board multiplies by it, so no fraction appears until back substitution.

## Numbers below nothing

Mikami next gives a problem where this goes wrong (p. 20). Two bundles of the first class of grain are less than one measure, but with one bundle of the second class they make one measure. In the same way, three bundles of the second class and one of the third make a measure. So do four of the third class and one of the first:
$$ 2x + y = 1, \qquad 3y + z = 1, \qquad x + 4z = 1. $$
The board has the columns $(2, 1, 0, 1)$, $(0, 3, 1, 1)$ and $(1, 0, 4, 1)$. The middle column has 0 at the top and needs no first move. The first move on the left column gives $2 \cdot (1, 0, 4, 1) - (2, 1, 0, 1)$. Its second entry is $0 - 1$, and as Mikami says, the rule now leads to "subtracting a number from nothing" (p. 20).

The text answers with the rule of *zheng* and *fu* (Mikami's *chêng* and *fu*), the positive and the negative. Mikami adds that the text does not say how these numbers were shown. Liu Hui states in his commentary that "the positive calculators were of the red colour and the negative black" (p. 20). The rule for subtraction begins on p. 21. Numbers of the same sign are subtracted, and numbers of different sign are added. Then "if a positive quantity has no opponent, make it negative". So $0 - 1 = -1$, and the left column becomes $(0, -1, 8, 1)$. A second part of the rule does the same for addition.

With signed numbers the rule runs on. Take the middle column, with pivot 3, and clear the second row of the left column:
$$ 3 \cdot (0, -1, 8, 1) + (0, 3, 1, 1) = (0, 0, 25, 4). $$
So $25z = 4$, and back substitution gives
$$ x = \frac{9}{25}, \qquad y = \frac{7}{25}, \qquad z = \frac{4}{25}, $$
the answer that Mikami's translation gives (p. 20). Check: $18/25 + 7/25 = 1$, $21/25 + 4/25 = 1$ and $9/25 + 16/25 = 1$.

@prop:cnin-fangcheng needs no change for this. Its proof uses only that the integers are closed under subtraction. The rule of signs in the text is the arithmetic that makes this true on a board of rods.

*What the restatement loses.* The proposition has a hypothesis that the text never states: each pivot is not 0. The text gives problems, and its numbers do not meet a zero pivot. Mikami reports that Liu Hui allows any entry to be cleared, in any order (p. 21). The proposition fixes one order to make the induction short. The proposition also uses no determinant, and the text has none. The divisor 36 of the grain problem is 3 times the determinant 12 of its system, but nothing on the board says so. Last, the rule of the text is a sequence of actions with rods. A column is a place on a board, not a vector. "Make it negative" is an action: you change the color of a rod.

::: check chk:cnin-fangcheng

1. Do the back substitution of the second problem in the manner of the text: find the divisor and the three dividends.
2. Why does part (1) of @prop:cnin-fangcheng need the pivot $a_{ji}$ to be nonzero?
3. Compute the determinant of the system @eq:cnin-grain and compare it with the divisor 36.

:::
