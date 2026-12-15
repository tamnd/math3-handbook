---
title: Adding and subtracting equations
---

Lan buys one notebook and one pen for 10. Bao buys one notebook and two pens for 13. Bao bought one pen more than Lan, and he paid 3 more. So a pen costs 3, and then a notebook costs 7. In equations, $n + p = 10$ and $n + 2p = 13$. We subtracted the first equation from the second: $(n + 2p) - (n + p) = 13 - 10$, that is, $p = 3$. In this section we prove that such steps are always allowed.

## A new equation from two old ones

If two equations are true, the sum of their left sides equals the sum of their right sides. The same holds for a difference, and for an equation plus a multiple of the other. The next theorem says more: the new equation can replace one of the old ones, and the solutions do not change.

::: theorem thm:elm-add (Adding a multiple of an equation)
Let $a$, $b$, $c$, $d$, $e$, $f$ and $k$ be numbers. The system
$$ax + by = c, \qquad dx + ey = f$$
has the same solutions as the system
$$ax + by = c, \qquad (d + ka)x + (e + kb)y = f + kc.$$
:::

::: proof
Let $(x, y)$ be a solution of the first system. Then $ax + by = c$, so $k(ax + by) = kc$. Add this to $dx + ey = f$: we get $dx + ey + k(ax + by) = f + kc$. Expand and collect: $(d + ka)x + (e + kb)y = f + kc$. So $(x, y)$ is a solution of the second system.

Conversely, let $(x, y)$ be a solution of the second system. Again $k(ax + by) = kc$. Subtract this from $(d + ka)x + (e + kb)y = f + kc$: we get $dx + ey = f$. So $(x, y)$ is a solution of the first system.
:::

For $k = 1$ we add the first equation to the second. For $k = -1$ we subtract it. @fig:elm-family shows the theorem with the lines of the opening.

::: figure fig:elm-family {fig=s14-elm-family width=0.55}
The lines $x + y = 10$ and $x - y = 4$ meet at $(7, 3)$. Their sum $2x = 14$ is the vertical line $x = 7$, and their difference $2y = 6$ is the horizontal line $y = 3$. All four lines pass through $(7, 3)$.
:::

Every new equation of the theorem has the meeting point $(7, 3)$ as a solution, so its line passes through that point. A good choice of $k$ gives a line with a coefficient 0, and this line is easy to read.

## The method

::: definition def:elm-method (Elimination method) {lean="none: the school name for solving a system by adding or subtracting multiples of its equations until one unknown is gone"}
The **elimination method** solves a system of two linear equations in $x$ and $y$ in four steps.

1. If needed, multiply one or both equations by numbers other than 0, so that one unknown has the same coefficient, or opposite coefficients, in the two equations.
2. Subtract one equation from the other if the coefficients are the same, or add the equations if they are opposite. That unknown is eliminated, and an equation in one unknown is left.
3. Solve the equation in one unknown.
4. Put its solution into one of the given equations, to find the other unknown.

Then check the pair in both given equations.
:::

"Eliminate" means "remove". Step 1 does not change the solutions, by Chapter 6. Step 2 does not change them, by @thm:elm-add.

::: example ex:elm-sum-diff (Adding)
Solve the system $x + y = 10$, $x - y = 4$.

Step 1. The coefficients of $y$ are 1 and $-1$, which are opposite.

Step 2. Add the equations: $2x = 14$.

Step 3. So $x = 7$.

Step 4. Put $x = 7$ into the first equation: $7 + y = 10$, so $y = 3$.

Check: $7 + 3 = 10$ and $7 - 3 = 4$. The solution is $(7, 3)$.
:::

::: example ex:elm-subtract (Subtracting)
Solve the system $3x + 2y = 16$, $x + 2y = 8$.

Step 1. The coefficients of $y$ are both 2.

Step 2. Subtract the second equation from the first: $(3x + 2y) - (x + 2y) = 16 - 8$, so $2x = 8$.

Step 3. So $x = 4$.

Step 4. Put $x = 4$ into the second equation: $4 + 2y = 8$, so $y = 2$.

Check: $12 + 4 = 16$ and $4 + 4 = 8$. The solution is $(4, 2)$.
:::

::: example ex:elm-no-cancel (A non-example: nothing cancels)
Bao adds the equations of the system $x + y = 10$, $2x + y = 13$. He gets $3x + 2y = 23$. This equation is true for the solution, but it still contains both unknowns, so it does not help. The coefficients of $y$ are the same, so he must subtract: $(2x + y) - (x + y) = 13 - 10$ gives $x = 3$, and then $y = 7$.
:::

::: pitfall pit:elm-sign (Signs in a subtraction)
Mai subtracts the second equation of $2x + 3y = 13$, $2x - y = 1$ from the first. She writes $3y - y = 2y$, so $2y = 12$ and $y = 6$. But she subtracts $-y$, and $3y - (-y) = 4y$. The right result is $4y = 12$, so $y = 3$ and $x = 2$. Put the subtracted equation in brackets: $(2x + 3y) - (2x - y) = 13 - 1$. Then expand with care.
:::

::: check chk:elm-adding
1. Solve the system $x + y = 9$, $x - y = 3$.
2. Solve the system $2x + y = 11$, $2x - 3y = -1$.
3. Solve the system $3x - 2y = 4$, $5x + 2y = 28$.
4. Should you add or subtract the equations of $x + 4y = 14$, $3x + 4y = 18$? Solve the system.
:::
