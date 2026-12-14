---
title: Equivalent equations
---

The scale solved $x + 2 = 5$ in one move: take 2 units from both pans, and $x = 3$ is left. The two equations look different, but they ask the same question. @fig:bal-same-set tests both of them for the numbers $0$ to $6$. They are true in the same column and false in all the others.

::: figure fig:bal-same-set {fig=s11-bal-same-set width=0.75}
The equations $x + 2 = 5$ and $x = 3$ for $x = 0$ to $6$. Both are true at $x = 3$ and false at every other number in the table.
:::

The table checks seven numbers. A move of a solution must keep the solutions for every number, and that needs a proof.

## Same solution set

::: definition def:bal-equivalent-equations (Equivalent equations)
Two equations are **equivalent equations** if they have the same solution set.
:::

::: lean def:bal-equivalent-equations
:::

So $x + 2 = 5$ and $x = 3$ are equivalent, because both have the solution set $\{3\}$. Also $2x + 3 = 9$, $2x = 6$ and $x = 3$ are equivalent. A solution is a chain of equivalent equations. The chain ends at an equation such as $x = 3$, whose solution set you can read.

Compare this with [[equivalent-expressions|equivalent expressions]]. Two expressions are equivalent when they have the same value for every number. Two equations are equivalent when they are true for the same numbers.

The equations $x = 2$ and $x^2 = 4$ are not equivalent. The number $-2$ solves $x^2 = 4$, because $(-2)^2 = 4$, but it does not solve $x = 2$. The solution sets $\{2\}$ and $\{-2, 2\}$ are different.

## The two moves keep the solutions

In the theorem, $A$ and $B$ stand for the two sides of an equation. They are expressions in the unknown $x$.

::: theorem thm:bal-moves (Moves that keep the solution set)
Let $A = B$ be an equation, and let $c$ be a number.

(a) The equation $A + c = B + c$ has the same solution set as $A = B$.

(b) If $c \ne 0$, the equation $c \cdot A = c \cdot B$ has the same solution set as $A = B$.
:::

::: lean thm:bal-moves
:::

To take away $c$ is to add $-c$, so part (a) also covers taking the same number away from both sides. To divide by $c$ is to multiply by $\frac{1}{c}$, so part (b) also covers dividing both sides by a number that is not $0$.

::: proof
We show for each part that every solution of the first equation solves the second, and every solution of the second solves the first.

(a) Let a number solve $A = B$. For that number, $A$ and $B$ have the same value. If you add $c$ to two equal values, you get equal values, so $A + c = B + c$ is true. Now let a number solve $A + c = B + c$. Add $-c$ to both sides. Then $A + c - c = B + c - c$ is true, and that says $A = B$. So the two solution sets are the same.

(b) Let a number solve $A = B$. Then $A$ and $B$ have the same value, and $c$ times equal values are equal. So $c \cdot A = c \cdot B$ is true. Now let a number solve $c \cdot A = c \cdot B$. Because $c \ne 0$, the number $\frac{1}{c}$ exists. Multiply both sides by it. Then $\frac{1}{c} \cdot c \cdot A = \frac{1}{c} \cdot c \cdot B$ is true, and that says $A = B$. So the two solution sets are the same.
:::

The way back is the important part of the proof. A move that only goes forward can add solutions. Then the last equation has an answer that does not solve the first one.

## Why the number must not be $0$

Multiply both sides of $x = 3$ by $0$. You get $0 \cdot x = 0 \cdot 3$, which is $0x = 0$. Every number solves this equation. @fig:bal-times-zero compares the two equations: the move by $0$ changes the solution set $\{3\}$ into the set of all numbers.

::: figure fig:bal-times-zero {fig=s11-bal-times-zero width=0.75}
The equation $x = 3$ is true in one column. After both sides are multiplied by $0$, the equation $0x = 0$ is true in every column.
:::

The proof shows where the move breaks. To go back from $0x = 0$ to $x = 3$, we must multiply by $\frac{1}{0}$, and no such number exists. The way forward keeps the solutions, but the way back is lost. On a scale, multiplying both pans by $0$ empties both pans. An empty scale is level for every weight of a box.

::: example ex:bal-solve (A solution as a chain of equivalent equations)
Solve $5x - 4 = 11$.

Step 1. Add $4$ to both sides: $5x - 4 + 4 = 11 + 4$, so $5x = 15$.

Step 2. Multiply both sides by $\frac{1}{5}$: $x = 3$.

Each step is a move of the theorem, so all three equations have the same solution set. The last one has the solution set $\{3\}$, so the first one does too. Check: $5 \cdot 3 - 4 = 11$.
:::

::: pitfall pit:bal-divide-by-x (Do not divide by an expression that can be $0$)
A learner divides both sides of $x^2 = 3x$ by $x$ and gets $x = 3$. But $x = 0$ also solves $x^2 = 3x$, because $0 = 0$. The move divided by $x$, and for $x = 0$ that is a division by $0$. The theorem allows only a number $c$ that is not $0$. The solution set of $x^2 = 3x$ is $\{0, 3\}$.
:::

::: check chk:bal-equivalent
1. Are $x + 6 = 10$ and $x = 4$ equivalent equations? Name the move.
2. Are $3x = 12$ and $x = 4$ equivalent equations? Name the move.
3. Are $x = 5$ and $0 \cdot x = 0 \cdot 5$ equivalent equations?
4. Solve $4x + 7 = 31$ with a chain of equivalent equations.
:::
