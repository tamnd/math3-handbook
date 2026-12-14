---
title: Solution sets
---

Which numbers solve $x^2 = 9$? The number $3$ does, because $3 \cdot 3 = 9$. If you stop there, you miss a solution. @fig:bal-square-table lists the squares of the whole numbers from $-4$ to $4$. The value $9$ appears twice: at $x = 3$ and at $x = -3$, because $(-3) \cdot (-3) = 9$.

::: figure fig:bal-square-table {fig=s11-bal-square-table width=0.75}
The squares of $-4$ to $4$. The two framed columns are the numbers whose square is $9$: $-3$ and $3$.
:::

An equation can have one solution, two, more, or none. To solve an equation is to find all of them, so we need a name for the whole collection.

## The set of all solutions

::: definition def:bal-solution-set (Solution set)
The **solution set** of an equation is the set of all its solutions. We write a set with braces around a list of its members.
:::

::: lean def:bal-solution-set
:::

The solution set of $2x + 1 = 7$ is $\{3\}$, a set with one member. The solution set of $x^2 = 9$ is $\{-3, 3\}$. The order of the members in the braces does not matter, so $\{3, -3\}$ is the same set.

A set can also have no members. We call it the empty set and write it as $\{\ \}$, a pair of braces with nothing inside. @fig:bal-sets marks four solution sets on number lines.

::: figure fig:bal-sets {fig=s11-bal-sets width=0.9}
The solution sets of four equations. The dots mark the solutions. The line for $x + 1 = x$ has no dot. The line for $x + x = 2x$ is marked from end to end, because every number is a solution.
:::

::: example ex:bal-four-sets (Four kinds of solution set)
Step 1. $x + 2 = 5$. The number $3$ is a solution, and for any other number the left side is not $5$. The solution set is $\{3\}$.

Step 2. $x^2 = 9$. The solutions are $3$ and $-3$. The solution set is $\{-3, 3\}$.

Step 3. $x + 1 = x$. No number is a solution. The solution set is $\{\ \}$.

Step 4. $x + x = 2x$. Every number is a solution. The solution set is the set of all numbers.
:::

The last equation says that $x + x$ and $2x$ are [[equivalent-expressions|equivalent expressions]]. An equation whose two sides are equivalent expressions is true for every number. You meet such equations again in Chapter 12.

## Proofs for the special sets

A table tests some numbers. To be sure that a set holds all the solutions and nothing more, we need a reason that works for every number.

::: proposition prop:bal-no-solution (No number solves $x + 1 = x$)
The equation $x + 1 = x$ has the solution set $\{\ \}$.
:::

::: proof
Take any number $x$. The left side, $x + 1$, is $1$ more than the right side, $x$. Two numbers that differ by $1$ are not equal. So the sentence is false for every number, and no number is a solution.
:::

::: lean prop:bal-no-solution
:::

@fig:bal-never shows the two sides for some numbers. The left row is always $1$ ahead of the right row. On a scale, the left pan always has one more unit, so it always goes down.

::: figure fig:bal-never {fig=s11-bal-never width=0.75}
The two sides of $x + 1 = x$. In every column the left side is $1$ more than the right side, so no column agrees.
:::

::: proposition prop:bal-two-solutions (The solutions of $x^2 = 9$)
The equation $x^2 = 9$ has the solution set $\{-3, 3\}$.
:::

::: proof
First, $3^2 = 9$ and $(-3)^2 = 9$, so both numbers are solutions. Now we show that there are no other solutions. Take a number $x$ that is $0$ or more. If $x$ is more than $3$, then $x \cdot x$ is more than $3 \cdot 3 = 9$. If $x$ is less than $3$, then $x \cdot x$ is less than $9$. So $3$ is the only solution that is $0$ or more. A negative number $x$ has the same square as the positive number $-x$. So a negative solution $x$ makes $-x$ a positive solution, which must be $3$. Then $x = -3$.
:::

::: lean prop:bal-two-solutions
:::

::: pitfall pit:bal-one-is-enough (Find all the solutions)
When you find one solution, the work is not always finished. The equation $x^2 = 9$ has two solutions, and $3$ is only one of them. Before you stop, ask: can another number make the sentence true? For $x^2 = 9$, try the negative number.
:::

::: pitfall pit:bal-zero-is-not-empty (No solution is not the solution $0$)
The equation $x + 1 = x$ has no solution. Its solution set is $\{\ \}$, with nothing inside. The set $\{0\}$ is different: it says that $0$ is a solution. But $0 + 1 = 1 \ne 0$, so $0$ is not a solution. Write $\{\ \}$ or say "no solution". Do not write $x = 0$.
:::

::: check chk:bal-sets
1. Write the solution set of $x + 4 = 4$.
2. Write the solution set of $x^2 = 16$.
3. Write the solution set of $x - 2 = x$.
4. Is $\{0\}$ the same as $\{\ \}$? Explain.
:::
