---
title: Simplifying
---

Ana and Ben write $3(x + 2) - 2(x - 1)$ in a shorter form. Ana gets $x + 8$. Ben gets $x + 4$. Who is right? They make the tables of values in @fig:lik-check-table. Ana's expression agrees with the start for each number in the table. Ben's expression differs for each number, so Ben made an error.

::: figure fig:lik-check-table {fig=s11-lik-check-table width=0.6}
Two checks with a table of values. In (a) the values of $3(x + 2) - 2(x - 1)$ and of $x + 8$ agree in each column. In (b) the values of $3(x + 2) - 2(x - 1)$ and of $x + 4$ differ in each column.
:::

Ben expanded $-2(x - 1)$ to $-2x - 2$. The factor $-2$ times the term $-1$ is $+2$, so the right result is $-2x + 2$. Then $3x + 6 - 2x + 2 = x + 8$, as Ana found.

## Linear expressions

Both $x + 8$ and $x + 4$ have the same form: a number times $x$, plus a number.

::: definition def:lik-linear-expression (Linear expression)
A **linear expression** in $x$ is an expression that we can write as $ax + b$, where $a$ and $b$ are numbers.
:::

::: lean def:lik-linear-expression
:::

For example, $3x - 5$, $7 - x$, $\frac{x}{2}$ and $4$ are linear expressions: $7 - x = (-1)x + 7$, $\frac{x}{2} = \frac{1}{2}x + 0$ and $4 = 0x + 4$. The expression $3(x + 2) - 2(x - 1)$ is linear too, because it is equal to $x + 8$.

The expression $x^2 + 1$ is not linear. In its table of values for $x = 0, 1, 2, 3$ the values are $1, 2, 5, 10$, and the steps $1, 3, 5$ are not constant. The table of $ax + b$ has the constant step $a$. The expression $\frac{1}{x}$ is not linear either: it has no value for $x = 0$, but $ax + b$ has a value for every number.

::: definition def:lik-simplify (Simplify) {lean="none: the name of a step of work, not a statement"}
To **simplify** a linear expression is to write it as $ax + b$, with the term in $x$ first and the constant term last. We call $ax + b$ its **simplest form**. A term with the coefficient $0$ is left out.
:::

## How to simplify

To simplify a linear expression, do these steps:

1. Expand each bracket. Take care with a minus sign in front of a bracket.
2. Collect the like terms: the terms in $x$, and the constant terms.
3. Write the term in $x$ first and the constant term last.
4. Check with a number: put the same number into the start and into the result.

::: example ex:lik-simplify (Simplify)
Simplify $5(2x - 1) - (3x - 4)$.

$$
\begin{aligned} 5(2x - 1) - (3x - 4) &= 10x - 5 - 3x + 4 && \text{expand each bracket} \\ &= (10x - 3x) + (-5 + 4) && \text{put like terms together} \\ &= 7x - 1 && \text{collect} \end{aligned}
$$

Check with $x = 1$: the start is $5 \cdot 1 - (-1) = 6$, and the result is $7 - 1 = 6$.
:::

Use a number such as $1$, $2$ or $3$ for the check. The number $0$ hides errors in the terms in $x$, because each of them is $0$ for $x = 0$.

## What a check can show

A check with numbers can find an error. If the values differ for one number, the two expressions are different, as for Ben. If the values agree for some numbers, the result is probably right, but the table does not prove it: the next number could give different values. The steps of the work prove it, because each step uses a law that is true for all numbers. In Chapter 4 you learn that for linear expressions, two numbers are enough.

::: pitfall pit:lik-check-zero (A check with 0 can miss an error)
Lina simplifies $4(x + 1) - x$ to $5x + 4$. For $x = 0$ both are $4$, so the check says nothing wrong. For $x = 1$ the start is $8 - 1 = 7$, but $5x + 4 = 9$. The right result is $3x + 4$.
:::

::: check chk:lik-simplify
1. Simplify $2(3x + 4) + 5x - 1$.
2. Simplify $6 - 2(x - 3)$.
3. Is $\frac{x + 6}{2}$ a linear expression? If yes, write it as $ax + b$.
4. Tom simplifies $3(x - 2) - (x + 1)$ to $2x - 5$. Check his result with $x = 1$. Is he right?
:::
