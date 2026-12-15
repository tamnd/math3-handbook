---
title: Choosing what to solve for
---

Often neither equation starts as $y = \dots$ or $x = \dots$. Take the system $3x + y = 5$, $2x - 3y = 7$. Step 1 of the substitution method asks us to solve one equation for one unknown. There are four choices: $x$ or $y$, from the first or the second equation. Some choices give whole numbers, and others give fractions. In this section we prove that Step 1 is always allowed, and we learn to choose well.

## Solving one equation for one unknown

::: proposition prop:sub-solve-for (Solving for y)
Let $p$, $q$ and $r$ be numbers with $q \neq 0$. The equation $px + qy = r$ has the same solutions as the equation
$$y = \frac{r - px}{q}.$$
In the same way, if $p \neq 0$, it has the same solutions as $x = \frac{r - qy}{p}$.
:::

::: proof
Subtract $px$ from both sides of $px + qy = r$. This gives the [[equivalent-equations|equivalent equation]] $qy = r - px$. Since $q \neq 0$, we may divide both sides by $q$, and we get the equivalent equation $y = \frac{r - px}{q}$. Each step can be undone: multiply by $q$, then add $px$. So the two equations have the same solutions. The proof for $x$ is the same, with the roles of $x$ and $y$ changed.
:::

The proposition needs $q \neq 0$. The equation $2x + 0 \times y = 6$ cannot be solved for $y$: it says nothing about $y$. It gives $x = 3$ instead.

So Step 1 is always possible when the equation contains the unknown. With @thm:sub-works, the method works for every system of two linear equations in which one equation contains $y$ or $x$. The choice of equation and unknown changes the work, but not the answer.

## A good choice

Look for an unknown with the coefficient 1 or $-1$. Then Step 1 gives no fractions. @fig:sub-choose shows the four steps for the system above.

::: figure fig:sub-choose {fig=s14-sub-choose width=0.9}
Solving $3x + y = 5$, $2x - 3y = 7$. In the first equation $y$ has the coefficient 1, so we solve for $y$. The expression $5 - 3x$ goes in brackets into the second equation. The arrows are numbered with the steps of the method.
:::

::: example ex:sub-choose (A coefficient of 1)
Solve the system $3x + y = 5$, $2x - 3y = 7$.

Step 1. In $3x + y = 5$ the unknown $y$ has the coefficient 1. Subtract $3x$: $y = 5 - 3x$.

Step 2. Substitute into the second equation, with brackets: $2x - 3(5 - 3x) = 7$.

Step 3. [[expand|Expand]]: $2x - 15 + 9x = 7$, so $11x - 15 = 7$, $11x = 22$ and $x = 2$.

Step 4. Then $y = 5 - 3 \times 2 = -1$.

Check: $3 \times 2 + (-1) = 5$ and $2 \times 2 - 3 \times (-1) = 4 + 3 = 7$. The solution is $(2, -1)$.
:::

::: pitfall pit:sub-brackets (Forgotten brackets)
In @ex:sub-choose, Lan writes $2x - 3 \times 5 - 3x = 7$, with no brackets. She gets $-x - 15 = 7$ and $x = -22$. But the whole expression $5 - 3x$ takes the place of $y$, so $-3$ multiplies both of its terms: $-3(5 - 3x) = -15 + 9x$. Always write the substituted expression in brackets, then expand. A check in both equations finds the error: with $x = -22$ and $y = 5 - 3 \times (-22) = 71$, we get $2 \times (-22) - 3 \times 71 = -257$, not 7.
:::

## When there is no coefficient 1

If no coefficient is 1 or $-1$, Step 1 gives a fraction. The method still works. To remove the fraction, multiply both sides of the new equation by its denominator. @fig:sub-fractions shows the system of the next example.

::: figure fig:sub-fractions {fig=s14-sub-fractions width=0.55}
The lines $2x + 3y = 12$ and $5x - 4y = 7$ meet at $(3, 2)$. No coefficient is 1, but substitution still gives the exact point.
:::

::: example ex:sub-fractions (Fractions in Step 1)
Solve the system $2x + 3y = 12$, $5x - 4y = 7$.

Step 1. Solve the first equation for $x$, as in @prop:sub-solve-for: $x = \frac{12 - 3y}{2}$.

Step 2. Substitute: $5 \times \frac{12 - 3y}{2} - 4y = 7$.

Step 3. Multiply both sides by 2: $5(12 - 3y) - 8y = 14$. Expand: $60 - 15y - 8y = 14$, so $-23y = -46$ and $y = 2$.

Step 4. Then $x = \frac{12 - 3 \times 2}{2} = \frac{6}{2} = 3$.

Check: $6 + 6 = 12$ and $15 - 8 = 7$. The solution is $(3, 2)$.
:::

::: example ex:sub-bad-choice (A non-example: a hard choice)
In @ex:sub-choose, Tuan solves the second equation $2x - 3y = 7$ for $x$: $x = \frac{7 + 3y}{2}$. This is correct, but it brings a fraction. He gets $3 \times \frac{7 + 3y}{2} + y = 5$, then $21 + 9y + 2y = 10$, $11y = -11$ and $y = -1$. The answer is the same, $(2, -1)$, but the work is longer. A choice is not wrong, only easier or harder.
:::

::: check chk:sub-choosing
1. Solve the system $x - 4y = 2$, $3x + 2y = 20$. Which unknown do you solve for first?
2. Solve the system $2x + y = 1$, $3x - 2y = 12$.
3. Tuan solves $x + y = 5$, $3x - 2y = 5$. He writes $y = 5 - x$, then $3x - 2 \times 5 - x = 5$. Find his error, and solve the system.
4. Solve the system $2x + 3y = 7$, $3x + 2y = 8$.
:::
