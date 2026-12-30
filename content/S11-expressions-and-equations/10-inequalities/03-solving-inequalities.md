---
title: Solving inequalities
---

Think of a number. Multiply it by $3$ and take away $4$. The result is less than $11$. Which numbers can you have thought of? In symbols the question is $3x - 4 < 11$. The number $2$ works, because $3 \cdot 2 - 4 = 2 < 11$. The number $6$ does not, because $3 \cdot 6 - 4 = 14$. To find all the numbers, we use the moves of @sec:moves-that-keep-the-order.

::: definition def:ine-linear (Linear inequality)
A **linear inequality** in $x$ is an inequality whose two sides are [[linear-expression|linear expressions]] in $x$. To solve a linear inequality is to find its [[solution-set]].
:::

::: lean def:ine-linear
:::

So $3x - 4 < 11$, $-2x + 1 \ge 7$ and $5 - x \ge 2x + 8$ are linear inequalities. We solve them as we solve linear equations, with one more rule: when we multiply or divide both sides by a negative number, the sign turns.

::: example ex:ine-solve-1 (Solve $3x - 4 < 11$)
Step 1. Add $4$ to both sides: $3x < 15$.

Step 2. Divide both sides by $3$. The number $3$ is positive, so the sign stays: $x < 5$.

Step 3. Draw the solution set. It is the ray to the left of $5$, with an open dot at $5$, because $5 < 5$ is false.

Step 4. Check one number inside and one number outside. For $x = 2$: $3 \cdot 2 - 4 = 2$ and $2 < 11$ is true. For $x = 6$: $3 \cdot 6 - 4 = 14$ and $14 < 11$ is false.
:::

@fig:ine-solve-1 shows the result. A filled triangle marks a test number that gives a true sentence. A white triangle marks one that gives a false sentence.

::: figure fig:ine-solve-1 {fig=s11-ine-solve-1 width=0.75}
The solution set of $3x - 4 < 11$ is the ray $x < 5$. The test number $2$ is inside and makes the sentence true. The test number $6$ is outside and makes it false.
:::

::: example ex:ine-solve-2 (Solve $-2x + 1 \ge 7$)
Step 1. Take away $1$ from both sides: $-2x \ge 6$.

Step 2. Divide both sides by $-2$. The number $-2$ is negative, so turn the sign: $x \le -3$.

Step 3. Draw the ray to the left of $-3$, with a closed dot at $-3$, as in @fig:ine-solve-2.

Step 4. Check. For $x = -5$: $-2 \cdot (-5) + 1 = 11$ and $11 \ge 7$ is true. For $x = 0$: $-2 \cdot 0 + 1 = 1$ and $1 \ge 7$ is false. For the end number $x = -3$: $-2 \cdot (-3) + 1 = 7$ and $7 \ge 7$ is true, so the dot is closed.
:::

::: figure fig:ine-solve-2 {fig=s11-ine-solve-2 width=0.75}
The solution set of $-2x + 1 \ge 7$ is the ray $x \le -3$. The test number $-5$ is inside, and the test number $0$ is outside.
:::

When $x$ is on both sides, first collect the terms in $x$ on one side. Collect them on the side where the coefficient of $x$ stays positive. Then you do not divide by a negative number.

::: example ex:ine-solve-3 (Solve $5 - x \ge 2x + 8$)
Step 1. Add $x$ to both sides: $5 \ge 3x + 8$.

Step 2. Take away $8$ from both sides: $-3 \ge 3x$.

Step 3. Divide both sides by $3$: $-1 \ge x$. Read it from the letter: $x \le -1$.

Step 4. Check. For $x = -2$: the left side is $7$, the right side is $4$, and $7 \ge 4$ is true. For $x = 0$: the left side is $5$, the right side is $8$, and $5 \ge 8$ is false.
:::

The solution set of a linear inequality is often a ray. The inequality $x^2 < 4$ is not linear, because $x^2$ is not a linear expression. Its solutions are the numbers between $-2$ and $2$, as $-1.5$, $0$ and $1.9$. The numbers $-3$ and $3$ are not solutions, because $9 < 4$ is false. So its solution set is not a ray, and the moves of this section do not find it.

::: pitfall pit:ine-boundary-only (Check only the end number)
For $3x - 4 < 11$ the end number is $5$. A check at $5$ gives $11 < 11$, which is false. This tells you that the dot is open, but it does not tell you the direction of the ray. The answers $x < 5$ and $x > 5$ both have an open dot at $5$. To find the direction, check one number inside the ray and one number outside it.
:::

::: check chk:ine-solve
1. Solve $4x + 3 \le 19$ and draw the solution set.
2. Solve $7 - 3x > 1$.
3. Solve $2x - 5 \ge 4x + 1$.
4. For $3x - 4 < 11$, is $4.9$ a solution?
:::
