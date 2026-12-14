---
title: A plan for any equation
---

You now have a tool for each thing that can make an equation hard: fractions, decimals, brackets, and the letter on both sides. Put the tools in a fixed order and you get one plan. @fig:fra-plan shows the plan as a chain of steps, with a long example beside it.

::: figure fig:fra-plan {fig=s11-fra-plan width=0.8}
The plan as a chain of five steps and a check. Beside each step is the equation after that step, for the example $\frac{x - 1}{2} - \frac{x - 3}{3} = 2 - \frac{x}{6}$. The check puts $x = \frac{9}{2}$ in the first equation, and both sides are $\frac{5}{4}$.
:::

::: algorithm alg:fra-plan (A plan for a linear equation)
To solve a linear equation with fractions, decimals or brackets:

1. Clear the fractions and the decimals: multiply every term by a common multiple of the denominators.
2. Expand the brackets. Watch the sign in front of each bracket.
3. Collect the like terms on each side.
4. Move the terms with $x$ to one side and the numbers to the other side.
5. Divide both sides by the coefficient of $x$.
6. Check the answer in the first equation, not in a later one.
:::

Each of the first five steps gives an equivalent equation, so the last equation has the same solutions as the first. The check finds a slip in the arithmetic. Do it in the first equation, because a slip in step 2 also hides in every later equation.

::: example ex:fra-plan-long (Every step of the plan)
Solve $\frac{x - 1}{2} - \frac{x - 3}{3} = 2 - \frac{x}{6}$.

The denominators are 2, 3 and 6. Their least common multiple is 6.

$$
\begin{aligned} \frac{x - 1}{2} - \frac{x - 3}{3} &= 2 - \frac{x}{6} && \text{the equation} \\ 3(x - 1) - 2(x - 3) &= 12 - x && \text{step 1: multiply every term by } 6 \\ 3x - 3 - 2x + 6 &= 12 - x && \text{step 2: expand, } -2 \cdot (-3) = 6 \\ x + 3 &= 12 - x && \text{step 3: collect like terms} \\ 2x &= 9 && \text{step 4: add } x \text{, take away } 3 \\ x &= \tfrac{9}{2} && \text{step 5: divide by } 2 \end{aligned}
$$

Step 6, the check. For $x = \frac{9}{2}$ the left side is $\frac{7/2}{2} - \frac{3/2}{3} = \frac{7}{4} - \frac{1}{2} = \frac{5}{4}$. The right side is $2 - \frac{9}{12} = 2 - \frac{3}{4} = \frac{5}{4}$. Both sides agree, so $x = \frac{9}{2}$.

Cover the right side of each line and redo the steps on paper. In step 1, see that the 2 on the right is multiplied too, and that the numerators keep their brackets.
:::

The plan also works when the equation mixes decimals and fractions. Clear both in one step with one multiple.

::: example ex:fra-plan-mixed (Decimals and fractions together)
Solve $0.5(x + 4) = \frac{x + 14}{4}$. The number $0.5$ is $\frac{1}{2}$, so the denominators are 2 and 4, and you multiply by 4.

$$
\begin{aligned} 0.5(x + 4) &= \frac{x + 14}{4} && \text{the equation} \\ 2(x + 4) &= x + 14 && \text{step 1: multiply by } 4 \\ 2x + 8 &= x + 14 && \text{step 2: expand} \\ x &= 6 && \text{step 4: take away } x \text{ and } 8 \end{aligned}
$$

Check: $0.5 \cdot 10 = 5$ and $\frac{20}{4} = 5$.
:::

::: remark rem:fra-skip (Skip a step that you do not need)
The plan is a list of tools, not a rule to use each one. In $3x + 4 = 19$ there is nothing to clear, expand or collect, so you start at step 4. In $4(x + 1) = 20$ dividing first is faster. Sometimes all the letters go away in step 4. Then the equation is true for every number or for no number. Chapter 12 studies these equations, among them the [[identity>|identities]].
:::

::: check chk:fra-plan
1. Solve $\frac{2(x - 1)}{3} = \frac{x + 4}{2}$ with the plan. Name each step.
2. Which steps of the plan do you need for $3x + 4 = 19$?
3. Solve $0.2(x - 5) = \frac{x}{10}$.
:::
