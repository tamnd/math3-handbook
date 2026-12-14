---
title: True or false
---

Read these three sentences and decide whether each one is true.

- $7 + 5 = 12$. This is true.
- $3 \cdot 4 = 13$. This is false, because $3 \cdot 4$ is $12$.
- $2x + 1 = 7$. We cannot say yet. It depends on the number $x$.

The third sentence is true for some numbers and false for others. @fig:bal-true-table tests the numbers $0$ to $5$. For each number we compute the [[value-of-expression|value]] of the left side, $2x + 1$, and compare it with the right side, $7$. The two sides agree in one column only: $x = 3$.

::: figure fig:bal-true-table {fig=s11-bal-true-table width=0.75}
The two sides of $2x + 1 = 7$ for $x = 0$ to $5$. The sentence is true in the shaded column, $x = 3$, where both sides are $7$. In every other column it is false.
:::

## Equations and solutions

::: definition def:bal-equation (Equation, unknown and solution)
An **equation** is a sentence that says that two [[expression|expressions]] have the same value. A letter in the equation whose number we want to find is an **unknown**. A number is a **solution** of the equation if the sentence is true when you substitute the number for the unknown.
:::

::: lean def:bal-equation
:::

So $3$ is a solution of $2x + 1 = 7$, and $4$ is not. We also say that $3$ **solves** the equation. To solve an equation is to find all its solutions.

When two numbers are not equal, we write the sign $\ne$ and read it "is not equal to". For example, $3 \cdot 4 \ne 13$, and for $x = 4$ the two sides of $2x + 1 = 7$ give $9 \ne 7$.

::: example ex:bal-equations (Equations)
Each line is an equation with the unknown $x$.

- $x + 4 = 9$. The number $5$ is a solution, because $5 + 4 = 9$ is true. The number $4$ is not, because $4 + 4 = 8 \ne 9$.
- $10 = 2x$. The number $5$ is a solution. An equation can have the unknown on the right side.
- $x^2 = 9$. The number $3$ is a solution, and so is $-3$, because $(-3)^2 = 9$.
:::

The row $2x + 1$ is not an equation. It has no sign "$=$", so it does not say anything that can be true or false. It is an expression: a recipe for a number. An equation puts two expressions side by side and claims that their values agree.

## Test a number

To test whether a number is a solution, compute each side on its own, and then compare. Do not write the two sides in one chain.

::: example ex:bal-test (Is the number a solution?)
Is $4$ a solution of $3x - 2 = x + 6$? Is $3$?

Step 1. Substitute $4$ in the left side: $3 \cdot (4) - 2 = 10$.

Step 2. Substitute $4$ in the right side: $(4) + 6 = 10$.

Step 3. Compare: $10 = 10$, so $4$ is a solution.

For $3$: the left side is $3 \cdot 3 - 2 = 7$ and the right side is $3 + 6 = 9$. Since $7 \ne 9$, the number $3$ is not a solution.
:::

## What the sign "=" says

The sign "$=$" between two expressions says one thing: they have the same value. It is a claim that can be true or false. It is not an order to compute, and it does not point from a question to an answer.

@fig:bal-equals-chain reads a chain that many learners write to compute $3 + 4 + 2$. Each sign "$=$" compares the expressions on its two sides. The first sign claims that $3 + 4$ and $7 + 2$ are equal, which is false. Two lines say what the learner meant, and each sign in them is true.

::: figure fig:bal-equals-chain {fig=s11-bal-equals-chain width=0.7}
Under each expression is its value, and under each sign "$=$" is whether the values next to it agree. In the one line, the first sign is false: $7 \ne 9$. In the two lines, every sign is true.
:::

::: pitfall pit:bal-answer-is (The sign "=" does not mean "the answer is")
If you read "$=$" as "the answer is", you make three kinds of errors. You write chains such as $3 + 4 = 7 + 2 = 9$, in which a sign is false. You think that $8 = 3 + 5$ is written the wrong way round, but it is true: both sides are $8$. And you fill the box in $8 + 4 = \square + 5$ with $12$, the "answer" of $8 + 4$. The box needs $7$, because then both sides are $12$. Read each "$=$" as "has the same value as", and check that the two sides agree.
:::

::: check chk:bal-true-false
1. Is the sentence $15 - 6 = 3 \cdot 3$ true?
2. Is $2$ a solution of $5x - 3 = 2x + 3$? Is $1$?
3. Which number goes in the box: $6 + 9 = \square + 10$?
4. Is $x^2 + 1$ an equation?
:::
