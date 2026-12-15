---
title: Rules with equal steps
---

In S11 we laid matches in a row of squares. One square took 4 matches, and each new square took 3 more. The number of matches for $x$ squares is $3x + 1$. @fig:fn-steps shows its [[table-of-values|table of values]] for $x = 0$ to 5. When the input goes up by 1, the output goes up by 3. The step of the output is the same everywhere in the table.

::: figure fig:fn-steps {fig=s14-fn-steps width=0.75}
The table of $y = 3x + 1$. Each step of $+1$ in the top row goes with a step of $+3$ in the bottom row.
:::

The bike rental has the same property with the step 4: each extra hour costs 4 more. The candle has it with the step $-2$: each hour takes 2 cm away. The area of a square does not have it. The areas of the squares with the sides 0, 1, 2, 3 and 4 are 0, 1, 4, 9 and 16, and the steps are 1, 3, 5 and 7. They grow.

## Linear functions

The rules with equal steps are the main subject of this book. Their formulas are the [[linear-expression|linear expressions]] of S11.

::: definition def:fn-linear (Linear function) {lean="none: the school name for a rule x to m times x plus b; in Mathlib such a map of the real line is an affine map, fixed by the two numbers m and b"}
Let $m$ and $b$ be two fixed numbers. The rule that gives the output $y = mx + b$ for the input $x$ is a **linear function**. The number $m$ multiplies the input, and the number $b$ is added at the end.
:::

The numbers $m$ and $b$ can be any numbers: positive, negative, 0, fractions or decimals. Here are some linear functions that we have met.

1. The bike rental $c = 4h + 6$: here $m = 4$ and $b = 6$.
2. The matches $y = 3x + 1$: here $m = 3$ and $b = 1$.
3. The candle $y = 20 - 2t$. We write it as $y = -2t + 20$, so $m = -2$ and $b = 20$.
4. A [[proportional-relationship|proportional relationship]] $y = kx$ from S9, such as the price of $x$ kg of apples at 3 for each kilogram. Here $m = k$ and $b = 0$.
5. A fixed price: a cinema ticket costs 9 for every age from 12 to 60. The rule is $y = 9$, so $m = 0$ and $b = 9$.

The letters $m$ and $b$ are the usual names in many countries. Other books write $y = ax + b$ or $y = mx + c$. The name does not matter. What matters is the role: one number multiplies the input, and one number is added.

## Why the steps are equal

The next proposition explains the equal steps in every linear function. It also says what happens when the input grows by a step other than 1.

::: proposition prop:fn-equal-steps (Equal steps of a linear function)
Let $y = mx + b$ be a linear function. When the input grows from $x$ to $x + h$, the output grows by $m \times h$. In particular, when the input grows by 1, the output grows by $m$.
:::

::: proof
For the input $x$ the output is $mx + b$. For the input $x + h$ the output is $m(x + h) + b$. By the distributive law this is $mx + mh + b$. The change of the output is the difference of the two outputs: $(mx + mh + b) - (mx + b) = mh$. The change does not depend on $x$. It is $m \times h$ at every place in the table. For $h = 1$ the change is $m$.
:::

So in a linear function, the output changes at a constant [[rate]]: $m$ for each unit of the input. For the bike rental the rate is 4 for each hour. For the candle it is $-2$ cm for each hour, a loss of 2 cm. In Chapter 2 this rate gets its own name, the slope.

::: example ex:fn-steps (Steps of different sizes)
For $y = 5x - 2$ we have $m = 5$.

1. From $x = 3$ to $x = 4$ the output grows by 5: from 13 to 18.
2. From $x = 3$ to $x = 7$ the input grows by 4, so the output grows by $5 \times 4 = 20$: from 13 to 33.
3. From $x = 3$ to $x = 1$ the input changes by $-2$, so the output changes by $5 \times (-2) = -10$: from 13 to 3.
4. From $x = 0$ to $x = \tfrac{1}{2}$ the output grows by $5 \times \tfrac{1}{2} = \tfrac{5}{2}$: from $-2$ to $\tfrac{1}{2}$.
:::

## From a table to a formula

The proposition also works backwards. If a table has equal steps, we can find a linear function that gives it.

::: proposition prop:fn-step-test (A table with equal steps)
Suppose that a table has the inputs $0, 1, 2, 3, \dots$, that its output for the input 0 is $b$, and that each output is $m$ more than the one before it. Then each output is $mx + b$ for its input $x$, so the linear function $y = mx + b$ gives the table.
:::

::: proof
The output for 0 is $b = m \times 0 + b$. To get from the input 0 to the input $x$, we take $x$ steps of 1. Each step adds $m$ to the output, so $x$ steps add $m \times x$. So the output for $x$ is $b + mx$, which is $mx + b$.
:::

The number $b$ is the output for the input 0, the start value. The number $m$ is the step of the output for each step of 1 in the input. So we can read both numbers from the table.

::: example ex:fn-method-formula (Finding the formula of a table)
Find a formula for this table.

| $x$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $y$ | 7 | 4 | 1 | $-2$ | $-5$ |

Step 1. Find the steps of the output: $4 - 7 = -3$, $1 - 4 = -3$, $-2 - 1 = -3$ and $-5 - (-2) = -3$. All the steps are $-3$, so $m = -3$.

Step 2. Read the output for the input 0: $b = 7$.

Step 3. Write the formula: $y = -3x + 7$.

Step 4. Check one more column. For $x = 4$, $-3 \times 4 + 7 = -12 + 7 = -5$. It agrees with the table.
:::

The table may not start at 0. Then we can go backwards by one step to find $b$. If a table has the inputs 1, 2, 3 and the outputs 11, 15, 19, the step is 4, and the output for 0 is $11 - 4 = 7$. So the formula is $y = 4x + 7$.

::: example ex:fn-not-linear (A non-example)
The table of the area of a square has the inputs 0, 1, 2, 3, 4 and the outputs 0, 1, 4, 9, 16. The steps are 1, 3, 5 and 7. They are not equal. By @prop:fn-equal-steps, every linear function has equal steps. So no linear function gives this table. The area of a square is a rule, but it is not a linear function. S15 studies rules of this kind.
:::

## Inputs that do not go up by 1

In many tables the inputs go up by 2, by 5 or by uneven amounts. Then we compare each step of the output with its step of the input.

::: example ex:fn-uneven (A table with uneven inputs)
A table has the inputs 1, 2, 4 and 5 and the outputs 5, 8, 14 and 17. Is it a linear function?

Step 1. Write the steps of the inputs: $+1$, $+2$ and $+1$.

Step 2. Write the steps of the outputs: $+3$, $+6$ and $+3$.

Step 3. Divide each step of the output by its step of the input: $3 \div 1 = 3$, $6 \div 2 = 3$ and $3 \div 1 = 3$. The rate is 3 everywhere.

Step 4. Find $b$. From the input 1 back to 0 the output falls by 3, from 5 to 2. So $y = 3x + 2$. Check: $3 \times 4 + 2 = 14$.
:::

::: pitfall pit:fn-uneven-steps (Steps of the output without the input)
Leo looks at the outputs 5, 8, 14 and 17 of @ex:fn-uneven. He sees the steps 3, 6 and 3 and says that the rule is not linear. He forgot the inputs. The input jumped by 2 in the middle, so the output jumped by twice the rate. Always compare a step of the output with its step of the input. The rule is linear when the quotient is the same for every pair of columns.
:::

::: check chk:fn-steps
1. Which of these are linear functions? For each one, give $m$ and $b$: $y = 2x - 9$, $y = 7 - x$, $y = x^{2} + 1$, $y = \tfrac{1}{2}x$.
2. For $y = -4x + 3$, by how much does the output change when the input grows from 2 to 6?
3. Find a formula for the table with the inputs 0, 1, 2, 3 and the outputs $-5$, $-3$, $-1$, 1.
4. A table has the inputs 0, 2, 4, 6 and the outputs 1, 7, 13, 19. Find the formula.
:::
