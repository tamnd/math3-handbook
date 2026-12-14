---
title: Letters in the question
---

A class gets the task "solve $ax = 6$". One learner takes $a = 2$ and finds $x = 3$. Another takes $a = 3$ and finds $x = 2$. A third takes $a = 0$ and finds no solution. The letter $a$ is not the unknown here. It stands for a number that is fixed before we solve, and each value of $a$ gives a different equation. @fig:how-param-lines shows some of these equations on one graph. The solution is the $x$ where the line $y = ax$ meets the line $y = 6$.

::: figure fig:how-param-lines {fig=s11-how-param-lines width=0.6}
The lines $y = ax$ for $a = -2$, $1$, $2$ and $3$ meet the line $y = 6$ at $x = \frac{6}{a}$. For $a = 0$ the line $y = 0x$ is the $x$-axis, which never meets $y = 6$.
:::

## A letter that is fixed

::: definition def:how-parameter (Parameter) {lean="none: a word for a use of letters, not a statement"}
A **parameter** is a letter in an equation that stands for a fixed number, which we do not solve for. Each value of the parameter gives one equation. The [[unknown]] is the letter that we solve for.
:::

In $ax = 6$, the letter $a$ is the parameter and $x$ is the unknown. To solve an equation with a parameter is to give the solution set for every value of the parameter. The theorem of @sec:the-form-ax-equals-b tells you where to look: at the values that make the coefficient of $x$ equal to $0$.

::: example ex:how-ax-six (The equation ax = 6)
Step 1: find the special values. The coefficient of $x$ is $a$. It is $0$ only for $a = 0$.

Step 2: the case $a \ne 0$. By part (a) of the theorem, the only solution is $x = \frac{6}{a}$.

Step 3: the case $a = 0$. The equation is $0x = 6$. By part (b), there is no solution.
:::

@fig:how-param-table lists the solutions for some values of the parameter. It also lists a second equation, $(k - 2)x = k - 2$, with the parameter $k$.

::: figure fig:how-param-table {fig=s11-how-param-table width=0.75}
Top: the solution of $ax = 6$ for $a = -3$ to $3$. The framed column $a = 0$ has no solution. Bottom: the solution of $(k - 2)x = k - 2$ for $k = 0$ to $4$. The framed column $k = 2$ has every number as a solution.
:::

::: example ex:how-k-minus-two (The equation (k - 2)x = k - 2)
Step 1: find the special values. The coefficient of $x$ is $k - 2$. It is $0$ only for $k = 2$.

Step 2: the case $k \ne 2$. Then $k - 2 \ne 0$, so you may divide by it. The only solution is $x = \frac{k - 2}{k - 2} = 1$.

Step 3: the case $k = 2$. The equation is $0x = 0$, an identity. Every number is a solution.
:::

So for this equation the answer has two cases: one solution, $x = 1$, for every $k \ne 2$, and every number for $k = 2$.

## A plan for an equation with a parameter

::: example ex:how-m-plan (A parameter on both sides)
Solve $mx + 4 = 2x + m$ for the unknown $x$, for every value of the parameter $m$.

$$
\begin{aligned} mx + 4 &= 2x + m && \text{the equation} \\ mx - 2x + 4 &= m && \text{Step 1: take } 2x \text{ from both sides} \\ (m - 2)x &= m - 4 && \text{Step 2: take } 4 \text{ from both sides, take out } x \end{aligned}
$$

Step 3: the case $m \ne 2$. The only solution is $x = \frac{m - 4}{m - 2}$. For example, $m = 6$ gives $x = \frac{2}{4} = \frac{1}{2}$. Check: $6 \cdot \frac{1}{2} + 4 = 7$ and $2 \cdot \frac{1}{2} + 6 = 7$.

Step 4: the case $m = 2$. The equation is $0x = -2$, so there is no solution.
:::

The plan has four steps. Bring the equation to the form $ax = b$, where $a$ and $b$ are expressions in the parameter. Find the values of the parameter that make $a$ equal to $0$. For the other values, divide by $a$. For each special value, look at $b$ and use part (b) or part (c) of the theorem.

::: example ex:how-not-parameter (Non-example: the same letter as the unknown)
Ask a new question about $ax = 6$: for which $a$ is $x = 2$ a solution? Now $x$ is fixed at $2$, and you solve $2a = 6$ for $a$. The answer is $a = 3$. In this question, $a$ is the unknown and not a parameter. A letter is a parameter or an unknown because of the question, not because of its name.
:::

::: pitfall pit:how-divide-by-parameter (Do not divide by a parameter that can be 0)
From $(k - 2)x = k - 2$, a learner divides by $k - 2$ and writes "$x = 1$" for every $k$. This misses the case $k = 2$, where the division is by $0$ and every number is a solution. Before you divide by an expression in the parameter, find the values that make it $0$.
:::

::: pitfall pit:how-every-case (Give an answer for every value)
The answer "$x = \frac{6}{a}$" is not complete for $ax = 6$, because it says nothing about $a = 0$. Write the answer as a list of cases that covers every value of the parameter, as in @ex:how-ax-six.
:::

::: check chk:how-parameter
1. Solve $px = 10$ for every value of the parameter $p$.
2. For which value of $t$ is $(t + 1)x = 3$ without a solution?
3. Solve $(c - 5)x = 2c - 10$ for every value of $c$.
4. In $bx = 12$, for which $b$ is $x = 4$ the solution?
:::
