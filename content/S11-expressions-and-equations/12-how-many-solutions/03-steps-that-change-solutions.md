---
title: Steps that change the solutions
---

The moves of Chapter 5 keep the solution set: add the same number to both sides, or multiply both sides by a number that is not $0$. Other steps look as safe, but they can change the solution set. Start with the move that the theorem of Chapter 5 forbids. Multiply both sides of $x + 1 = 4$ by $0$. @fig:how-zero compares the two solution sets.

::: figure fig:how-zero {fig=s11-how-zero width=0.85}
The solution set of $x + 1 = 4$ is the one point $3$. After both sides are multiplied by $0$, the equation $0 \cdot (x + 1) = 0 \cdot 4$ is true for every number, so the whole line is marked.
:::

The step went from one solution to every number. It added solutions. A step can also lose solutions. This section shows three steps that change the solution set, and how a check finds some of the errors but not all of them.

## Multiplying by 0

The equation $0 \cdot (x + 1) = 0 \cdot 4$ says $0 = 0$. Every number solves it. The step forward is true: if $x + 1 = 4$, then $0 \cdot (x + 1) = 0 \cdot 4$. But the step back is not possible, because no number undoes a multiplication by $0$. So the new equation has more solutions than the first one.

::: pitfall pit:how-times-zero (Never multiply both sides by 0)
Multiplying both sides by $0$ turns every equation into $0 = 0$. The new equation is an identity, so its solution set tells you nothing about the first equation. This also happens when you multiply by an expression that is $0$ for some number. Practise this in @exr:how-times-zero.
:::

## Dividing by an expression with the unknown

Divide both sides of $x^2 = 3x$ by $x$, and you get $x = 3$. You met this step in Chapter 5. @fig:how-divide tests both equations for $x = -2$ to $4$.

::: figure fig:how-divide {fig=s11-how-divide width=0.8}
Tables of values for the two sides of $x^2 = 3x$ and of $x = 3$. The first equation is true in two columns, $x = 0$ and $x = 3$. After the division by $x$, only the column $x = 3$ is left: the solution $0$ is lost.
:::

The division by $x$ is a division by $0$ when $x = 0$. The theorem of Chapter 5 allows only a number that is not $0$, so it does not cover this step. The safe way is to split the work into two cases.

::: example ex:how-two-cases (Solve x^2 = 3x in two cases)
Step 1: the case $x = 0$. Put $0$ into both sides: $0^2 = 0$ and $3 \cdot 0 = 0$. The sides agree, so $0$ is a solution.

Step 2: the case $x \ne 0$. Now $x$ is a number that is not $0$, so you may divide both sides by it. You get $x = 3$, and $3$ is not $0$, so it belongs to this case. Check: $3^2 = 9$ and $3 \cdot 3 = 9$.

Step 3: put the cases together. Every number is $0$ or not $0$, so the solution set is $\{0, 3\}$.
:::

::: pitfall pit:how-divide-by-x (Dividing by x can lose a solution)
When you divide both sides by an expression with the unknown, you lose every number that makes the expression $0$, if that number is a solution. Before you divide, ask: for which numbers is the expression $0$? Test those numbers in the first equation. Practise this in @exr:how-lost-zero.
:::

::: example ex:how-safe-divide (Non-example: a division that is safe)
Solve $(x^2 + 1) \cdot x = (x^2 + 1) \cdot 5$. The expression $x^2 + 1$ is never $0$, because $x^2$ is $0$ or more, so $x^2 + 1$ is $1$ or more. So you may divide both sides by $x^2 + 1$ for every number $x$. You get $x = 5$, and no solution is lost. The solution set is $\{5\}$.
:::

## Squaring both sides

Square both sides of $x = 3$, and you get $x^2 = 9$. In Chapter 5 you found the solution set of $x^2 = 9$: it is $\{-3, 3\}$. @fig:how-square marks both solution sets. The step added the solution $-3$.

::: figure fig:how-square {fig=s11-how-square width=0.85}
The equation $x = 3$ has one solution. After both sides are squared, $x^2 = 9$ has two solutions. The circled point $-3$ is new.
:::

Squaring keeps every old solution. This is the content of the next statement, where $A$ and $B$ are the two sides of an equation.

::: proposition prop:how-square-keeps (Squaring keeps the old solutions)
Let $A = B$ be an equation. Every solution of $A = B$ is also a solution of $A^2 = B^2$.
:::

::: proof
Take a solution of $A = B$. For this number, $A$ and $B$ have the same value. The squares of two equal numbers are equal. So $A^2$ and $B^2$ have the same value for this number, and the number solves $A^2 = B^2$.
:::

::: lean prop:how-square-keeps
:::

The way back fails. From $A^2 = B^2$ you only know that $A = B$ or $A = -B$, because a number and its negative have the same square. The numbers with $A = -B$ are the new solutions. @fig:how-parabola shows this on graphs.

::: figure fig:how-parabola {fig=s11-how-parabola width=0.8}
(a) The line $y = x$ meets the line $y = 3$ at one point, so $x = 3$ has one solution. (b) The curve $y = x^2$ meets the line $y = 9$ at two points, so $x^2 = 9$ has two solutions.
:::

::: example ex:how-square-check (Squaring, then a check)
A learner squares both sides of $x - 2 = 3$.

Step 1: square. The new equation is $(x - 2)^2 = 9$.

Step 2: solve. The number $x - 2$ has the square $9$, so $x - 2 = 3$ or $x - 2 = -3$. That gives $x = 5$ or $x = -1$.

Step 3: check in the first equation. For $x = 5$: $5 - 2 = 3$, true. For $x = -1$: $-1 - 2 = -3$, and $-3 \ne 3$, false.

So $-1$ is a new solution that the squaring added. The solution set of $x - 2 = 3$ is $\{5\}$.
:::

::: pitfall pit:how-square-adds (Squaring can add a solution)
After you square both sides, some answers may not solve the first equation. Always put each answer back into the first equation, not into the squared one. Practise this in @exr:how-square-adds.
:::

## What a check can find

A check puts each answer back into the first equation. It finds an answer that the steps added, because that answer makes the first equation false, as $-1$ did for $x - 2 = 3$. A check cannot find a solution that the steps lost. A lost solution is not on your list, so you never test it. In $x^2 = 3x$, the answer $3$ passes the check, and nothing tells you that $0$ is missing.

So the two errors need two different guards:

- against added solutions: check every answer in the first equation;
- against lost solutions: do not divide by an expression that can be $0$, or treat the numbers that make it $0$ as a case of their own.

::: check chk:how-steps
1. Which step changes the solution set of $x - 5 = 1$: adding $5$ to both sides, multiplying both sides by $0$, or dividing both sides by $2$?
2. Solve $x^2 = 7x$ with two cases.
3. Square both sides of $x = -4$. Which new solution appears?
4. A learner divides by $x$ and gets one answer, which passes the check. Can a solution still be missing? Explain.
:::
