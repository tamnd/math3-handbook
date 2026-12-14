---
title: Moving terms
---

Solve $5x - 3 = 2x + 9$ with the balance method. The first move is to add 3 to both sides, so that the $-3$ goes away. @fig:bot-move shows this move in three lines.

::: figure fig:bot-move {fig=s11-bot-move width=0.75}
Add $3$ to both sides of $5x - 3 = 2x + 9$. On the left, $-3 + 3 = 0$, so the term goes away. On the right, $9 + 3 = 12$. The term $-3$ seems to jump to the other side and come back as $+3$.
:::

Look at the first and the last line. The term $-3$ left the left side, and the term $+3$ arrived on the right side. It looks as if the term moved across the sign "$=$" and changed its sign. This is a short way to write the move "add 3 to both sides". It is not a new rule.

## Why the sign changes

The short way works for every term, also for a term with $x$, such as $2x$. Here is the statement for any [[term]] $T$.

::: proposition prop:bot-move-term (Moving a term)
Let $A$, $B$ and $T$ be expressions in $x$. The equations $A + T = B$ and $A = B - T$ have the same solution set.
:::

::: proof
Take any number for $x$. Then $A$, $B$ and $T$ become numbers. If $A + T = B$ is true for this number, take the value of $T$ from both sides: $A = B - T$ is true. If $A = B - T$ is true, add the value of $T$ to both sides: $A + T = B$ is true. So a number solves the first equation exactly when it solves the second one.
:::

::: lean prop:bot-move-term
:::

In words: a term that goes to the other side changes its sign. A term $+T$ becomes $-T$, and a term $-T$ becomes $+T$. The proposition is the rule "the same on both sides", written in one line.

## The plan

With the short way, a linear equation takes four lines or fewer.

::: algorithm alg:bot-solve (Solving a linear equation)
To solve a linear equation:

1. Move all the terms with $x$ to one side, and change the sign of each term that you move.
2. Move all the numbers to the other side, and change their signs too.
3. Combine the [[like-terms|like terms]] on each side.
4. Divide both sides by the coefficient of $x$.
5. Check the answer in the first equation.
:::

Choose the side for $x$ so that its coefficient is positive. This saves a sign.

::: example ex:bot-short (The short way)
Solve $5x - 3 = 2x + 9$.

$$
\begin{aligned} 5x - 3 &= 2x + 9 && \text{the first equation} \\ 5x - 2x &= 9 + 3 && \text{move } 2x \text{ left and } -3 \text{ right, change the signs} \\ 3x &= 12 && \text{combine like terms} \\ x &= 4 && \text{divide both sides by 3} \end{aligned}
$$

Check: $5 \cdot 4 - 3 = 17$ and $2 \cdot 4 + 9 = 17$.
:::

::: example ex:bot-right (The unknown goes right)
Solve $4 - 3x = 2x - 11$.

Step 1. The coefficient $-3$ is smaller than $2$. Move $-3x$ to the right, where it becomes $+3x$: $4 = 2x + 3x - 11$.

Step 2. Move $-11$ to the left, where it becomes $+11$: $4 + 11 = 2x + 3x$.

Step 3. Combine: $15 = 5x$.

Step 4. Divide by 5: $x = 3$.

Step 5. Check: $4 - 3 \cdot 3 = -5$ and $2 \cdot 3 - 11 = -5$.
:::

::: example ex:bot-fraction (A fraction for an answer)
Solve $6x + 5 = 2x + 7$.

Step 1. Move $2x$ to the left: $6x - 2x + 5 = 7$.

Step 2. Move $5$ to the right: $6x - 2x = 7 - 5$.

Step 3. Combine: $4x = 2$.

Step 4. Divide by 4: $x = \frac{2}{4} = \frac{1}{2}$.

Step 5. Check: $6 \cdot \frac{1}{2} + 5 = 8$ and $2 \cdot \frac{1}{2} + 7 = 8$.
:::

The rule moves terms, which are parts joined by $+$ or $-$. It does not move a factor. This non-example shows the difference.

::: pitfall pit:bot-coefficient (A factor does not move as a term)
In $3x = 12$ the 3 is a factor of the term $3x$. It is not a term. So $3x = 12$ does not give $x = 12 - 3$. To undo "times 3", use the [[inverse-operation|inverse operation]]: divide both sides by 3, which gives $x = 4$.
:::

The most common error of this chapter is a term that moves and keeps its sign.

::: pitfall pit:bot-sign (A moved term that keeps its old sign)
A learner writes $5x - 3 = 2x + 9$ as $5x - 2x = 9 - 3$. The $2x$ changed its sign, but the $-3$ did not. The learner gets $3x = 6$ and $x = 2$. Check it: $5 \cdot 2 - 3 = 7$, but $2 \cdot 2 + 9 = 13$. The table of @fig:bot-sign-table shows the two sides. They differ at $x = 2$ and agree at $x = 4$. Change the sign of every term that crosses "$=$", and of no other term. If you are not sure, write the move on both sides: "add 3 to both sides".
:::

::: figure fig:bot-sign-table {fig=s11-bot-sign-table width=0.6}
The values of $5x - 3$ and $2x + 9$. At $x = 2$ the sides are 7 and 13, so 2 is not a solution. At $x = 4$ both sides are 17.
:::

::: check chk:bot-moving
1. Move the term $-7$ to the other side in $4x - 7 = x$, and solve.
2. Solve $3x + 8 = 5x - 2$.
3. Ben writes $2x + 5 = x - 1$ as $2x - x = -1 + 5$. Find his error, and give the right answer.
:::
