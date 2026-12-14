---
title: Brackets first
---

Think of a number. Take away 2 and multiply by 3. A friend thinks of the same number, adds 1 and multiplies by 2. You both get the same result. With $x$ for the number, the equation is

$$
3(x - 2) = 2(x + 1).
$$

The letter is inside the brackets, so we cannot move a term or divide yet. First we [[expand]] the brackets with the [[distributive-law]]. @fig:fra-expand-tiles shows both sides with [[algebra-tile|algebra tiles]]: three rows of $x - 2$ give three long tiles and six negative unit tiles, and two rows of $x + 1$ give two long tiles and two unit tiles.

::: figure fig:fra-expand-tiles {fig=s11-fra-expand-tiles width=0.75}
Each row is one copy of the bracket. Three copies of $x - 2$ hold $3x$ and six tiles of $-1$, so $3(x - 2) = 3x - 6$. Two copies of $x + 1$ hold $2x$ and two tiles of $1$, so $2(x + 1) = 2x + 2$.
:::

After the expansion the equation has no brackets, and you solve it with the steps of Chapter 7.

::: example ex:fra-brackets (Expand, then solve)
Solve $3(x - 2) = 2(x + 1)$.

$$
\begin{aligned} 3(x - 2) &= 2(x + 1) && \text{the equation} \\ 3x - 6 &= 2x + 2 && \text{expand both brackets} \\ x - 6 &= 2 && \text{take away } 2x \text{ on both sides} \\ x &= 8 && \text{add } 6 \text{ on both sides} \end{aligned}
$$

Check in the first equation: $3(8 - 2) = 3 \cdot 6 = 18$ and $2(8 + 1) = 2 \cdot 9 = 18$. Both sides are 18, so $x = 8$ is the [[solution]]. Cover the right side of each line and redo the steps on paper.
:::

Each step gives an equation with the same solutions as the one before. Expanding changes an expression into an equivalent one, so it does not change the solutions. A [[table-of-values]] shows the same answer in another way. @fig:fra-brackets-table lists the values of the two sides for some numbers. They agree at one place only.

::: figure fig:fra-brackets-table {fig=s11-fra-brackets-table width=0.7}
The values of $3(x - 2)$ and $2(x + 1)$ for $x = 5$ to $10$. The first row grows by 3 and the second by 2, so the first row catches up with the second. They are equal only at $x = 8$.
:::

## A minus before a bracket

A minus sign in front of a bracket multiplies every term in the bracket by $-1$. So $-(x - 3) = -x + 3$, and $-2(x - 3) = -2x + 6$.

::: example ex:fra-minus-bracket (A minus before the bracket)
Solve $5 - 2(x - 3) = x + 2$.

$$
\begin{aligned} 5 - 2(x - 3) &= x + 2 && \text{the equation} \\ 5 - 2x + 6 &= x + 2 && \text{expand: } -2 \cdot (-3) = 6 \\ 11 - 2x &= x + 2 && \text{collect like terms} \\ 9 &= 3x && \text{add } 2x \text{ and take away } 2 \\ x &= 3 && \text{divide both sides by } 3 \end{aligned}
$$

Check: $5 - 2(3 - 3) = 5 - 0 = 5$ and $3 + 2 = 5$.
:::

::: pitfall pit:fra-minus-bracket (The minus goes to every term)
In $5 - 2(x - 3)$, the factor is $-2$, not $2$. If you write $5 - 2x - 6$, you get the equation $-1 - 2x = x + 2$ and the wrong answer $x = -1$. The check shows the error: $5 - 2(-1 - 3) = 5 + 8 = 13$, but $-1 + 2 = 1$. Multiply each term in the bracket by $-2$, sign and all.
:::

## When not to expand

Expanding is not the only first step. If one side is a number times a bracket and the other side is a number, you can divide first.

::: example ex:fra-divide-first (Divide first)
In $4(x + 1) = 20$ you can expand and get $4x + 4 = 20$, then $4x = 16$ and $x = 4$. You can also divide both sides by 4 at once: $x + 1 = 5$, so $x = 4$. Both ways give the same answer. The second way is shorter because 20 is a multiple of 4.
:::

This does not work for $3(x - 2) = 2(x + 1)$: no division removes both brackets at once. There you expand first.

::: check chk:fra-brackets
1. Solve $4(x - 3) = 2(x + 1)$ and check your answer.
2. Solve $7 - (x - 2) = 3$.
3. Solve $6(x + 2) = 30$ in two ways: expand first, and divide first.
:::
