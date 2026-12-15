---
title: The method of substitution
---

In the ribbon problem, one equation told us what $y$ is: $y = 2x + 1$. Then we could remove $y$ from the other equation. Many systems have such an equation, or we can make one. In this section we state the method and prove that it finds all the solutions, and only the solutions.

## The method

::: definition def:sub-method (Substitution method) {lean="none: the school name for solving a system by solving one equation for one unknown and putting the result into the other equation"}
The **substitution method** solves a system of two equations in $x$ and $y$ in four steps.

1. Solve one equation for one unknown, for example $y = mx + b$.
2. Substitute this expression for that unknown in the other equation. This gives an equation in one unknown.
3. Solve the equation in one unknown.
4. Put its solution into the expression of Step 1, to find the other unknown.

Then check the pair in both equations of the system.
:::

The word "substitute" means "put in place of". In S11 we substituted numbers for letters. Here we substitute an expression for a letter, so we write it in brackets.

## Why the method is correct

Substitution changes the system. The next theorem says that the new system has exactly the same solutions as the old one. So the method loses no solution, and it adds none.

::: theorem thm:sub-works (Substitution keeps the solutions)
Let $m$, $b$, $p$, $q$ and $r$ be numbers. The system
$$y = mx + b, \qquad px + qy = r$$
has the same solutions as the system
$$y = mx + b, \qquad px + q(mx + b) = r.$$
So its solutions are the pairs $(x, mx + b)$ for the numbers $x$ that solve $px + q(mx + b) = r$.
:::

::: proof
Let $(x, y)$ be a solution of the first system. Then $y = mx + b$, so $y$ and $mx + b$ are the same number. Put this number in place of $y$ in $px + qy = r$: we get $px + q(mx + b) = r$. So $(x, y)$ is a solution of the second system.

Conversely, let $(x, y)$ be a solution of the second system. Again $y = mx + b$, so $px + qy = px + q(mx + b) = r$. So $(x, y)$ is a solution of the first system.

The two systems have the same solutions. In the second system the equation $px + q(mx + b) = r$ contains only $x$. A pair is a solution exactly when $x$ solves it and $y = mx + b$.
:::

::: example ex:sub-ribbon (The ribbon)
Solve the system $y = 2x + 1$, $x + y = 7$.

Step 1. The first equation already gives $y$: $y = 2x + 1$.

Step 2. Substitute $2x + 1$ for $y$ in the second equation: $x + (2x + 1) = 7$.

Step 3. Solve: $3x + 1 = 7$, so $3x = 6$ and $x = 2$.

Step 4. Put $x = 2$ into Step 1: $y = 2 \times 2 + 1 = 5$.

Check: $5 = 2 \times 2 + 1$ and $2 + 5 = 7$. The solution is $(2, 5)$, the meeting point of @fig:sub-opening.
:::

The answer is a pair. Step 3 gives only $x$, and Step 4 is needed for $y$. A solution with one unknown only is not finished.

::: example ex:sub-x-first (Solving for x)
Solve the system $x = 3y - 2$, $2x + y = 10$.

Step 1. The first equation gives $x$.

Step 2. Substitute $3y - 2$ for $x$: $2(3y - 2) + y = 10$.

Step 3. Expand: $6y - 4 + y = 10$, so $7y = 14$ and $y = 2$.

Step 4. Then $x = 3 \times 2 - 2 = 4$.

Check: $4 = 6 - 2$ and $8 + 2 = 10$. The solution is $(4, 2)$.
:::

::: example ex:sub-same-equation (A non-example: back into the same equation)
Bao solves the system $x + y = 7$, $2x - y = 2$. He writes $y = 7 - x$ from the first equation, and he puts it back into the first equation: $x + (7 - x) = 7$, that is, $7 = 7$. This is true, but it says nothing about $x$. Bao substituted into the equation he started from, so he learned nothing new. Into the second equation: $2x - (7 - x) = 2$, so $3x = 9$, $x = 3$ and $y = 4$.
:::

::: pitfall pit:sub-half-answer (Half an answer)
Mai solves $y = x + 4$, $3x + y = 16$ and finds $4x + 4 = 16$, so $x = 3$. She writes "the answer is 3". But the system asks for a pair. Step 4 gives $y = 3 + 4 = 7$, and the solution is $(3, 7)$. Check: $9 + 7 = 16$. Always finish with both unknowns, and check both equations.
:::

::: check chk:sub-method
1. Solve the system $y = x + 3$, $2x + y = 12$ by substitution.
2. Solve the system $x = 2y$, $x + y = 9$ by substitution.
3. Solve the system $y = 4 - x$, $3x - y = 8$ by substitution.
4. Tuan writes $y = 5 - x$ from $x + y = 5$, puts it into $x + y = 5$, and gets $5 = 5$. What went wrong?
:::
