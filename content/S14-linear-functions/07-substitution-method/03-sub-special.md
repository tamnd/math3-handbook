---
title: No solution or infinitely many
---

Bao solves the system $y = 2x + 3$, $4x - 2y = 1$ by substitution. He gets $4x - 2(2x + 3) = 1$, then $4x - 4x - 6 = 1$, that is, $-6 = 1$. The letter $x$ is gone, and the equation is false. Did Bao make an error? No. In Chapter 6 we saw that some systems have no solution, and that others have infinitely many. In this section we see how substitution shows these cases.

## The equation after substitution

Substitution always ends with an equation of the same shape. In the system $y = mx + b$, $px + qy = r$, Step 2 gives $px + q(mx + b) = r$. Expand and collect the terms in $x$:
$$(p + qm)x = r - qb.$$
This is an equation $ax = b$ as in S11, Chapter 12, with $a = p + qm$. There, such an equation has exactly one solution when $a \neq 0$. When $a = 0$, it has no solution if the right side is not 0, and every number is a solution if the right side is 0. Then the equation $0 = 0$ is an [[identity]].

::: theorem thm:sub-cases (What substitution shows)
Consider the system $y = mx + b$, $px + qy = r$.

1. If $p + qm \neq 0$, the system has exactly one solution. Its first coordinate is $x = \frac{r - qb}{p + qm}$.
2. If $p + qm = 0$ and $r - qb \neq 0$, the system has no solution.
3. If $p + qm = 0$ and $r - qb = 0$, the pairs $(x, mx + b)$ for every number $x$ are solutions, so the system has infinitely many solutions.
:::

::: proof
By @thm:sub-works, the solutions of the system are the pairs $(x, mx + b)$ for which $x$ solves $px + q(mx + b) = r$. This equation is equivalent to $(p + qm)x = r - qb$.

Case 1. If $p + qm \neq 0$, divide by $p + qm$. Exactly one $x$ works, $x = \frac{r - qb}{p + qm}$, and it gives exactly one pair.

Case 2. If $p + qm = 0$, the left side is $0 \times x = 0$ for every $x$. If also $r - qb \neq 0$, the equation reads $0 = r - qb$, which is false. No $x$ works, so there is no solution.

Case 3. If $p + qm = 0$ and $r - qb = 0$, the equation reads $0 = 0$, which is true for every $x$. So every pair $(x, mx + b)$ is a solution, and there are infinitely many.
:::

The three cases match the three cases of Chapter 6. If $q \neq 0$, the second line has the slope $-\frac{p}{q}$, and $p + qm = 0$ says that this slope equals $m$. So the lines are parallel in Case 2, and they are the same line in Case 3.

## Two examples

@fig:sub-cases shows the two systems of the next examples. Each has the first equation $y = 2x + 3$.

::: figure fig:sub-cases {fig=s14-sub-cases width=0.85}
Left: $y = 2x + 3$ and $4x - 2y = 1$ give parallel lines, and substitution gives the false equation $-6 = 1$. Right: $y = 2x + 3$ and $4x - 2y = -6$ give the same line, and substitution gives the true equation $-6 = -6$.
:::

::: example ex:sub-none (No solution)
Solve the system $y = 2x + 3$, $4x - 2y = 1$.

Step 1. The first equation gives $y = 2x + 3$.

Step 2. Substitute: $4x - 2(2x + 3) = 1$.

Step 3. Expand: $4x - 4x - 6 = 1$, so $-6 = 1$. This is false for every $x$.

So the system has no solution. Here $p + qm = 4 + (-2) \times 2 = 0$ and $r - qb = 1 - (-2) \times 3 = 7$, which is Case 2. The second equation gives $y = 2x - \frac{1}{2}$, a line parallel to the first.
:::

::: example ex:sub-many (Infinitely many solutions)
Solve the system $y = 2x + 3$, $4x - 2y = -6$.

Step 2. Substitute: $4x - 2(2x + 3) = -6$.

Step 3. Expand: $4x - 4x - 6 = -6$, so $-6 = -6$. This is true for every $x$.

So every pair $(x, 2x + 3)$ is a solution: for example $(0, 3)$, $(1, 5)$ and $(-2, -1)$. Check $(1, 5)$: $4 - 10 = -6$. The second equation is the first one multiplied by $-2$ and rearranged, so the two equations give the same line.
:::

To write the answer in Case 3, give the pairs with a letter: "all pairs $(x, 2x + 3)$". The words "infinitely many" do not say which pairs.

::: example ex:sub-zero-answer (A non-example: x = 0)
Solve the system $y = x + 2$, $3x + y = 2$. Substitution gives $3x + (x + 2) = 2$, so $4x = 0$ and $x = 0$. Then $y = 2$. This system has one solution, $(0, 2)$. The equation $4x = 0$ is not a special case: its coefficient of $x$ is 4, not 0. The number 0 is a solution here, like any other number.
:::

::: pitfall pit:sub-zero (Reading 0 = 0 as x = 0)
Mai solves $y = x - 1$, $2x - 2y = 2$. She gets $2x - 2x + 2 = 2$, that is, $2 = 2$, then $0 = 0$. She writes "$x = 0$, so the solution is $(0, -1)$". But the equation $0 = 0$ does not say that $x$ is 0. It says that every $x$ works. The system has infinitely many solutions, all the pairs $(x, x - 1)$, and $(0, -1)$ is only one of them. Compare $4x = 0$, which says $x = 0$, with $0 \times x = 0$, which says nothing about $x$.
:::

::: check chk:sub-special
1. Solve the system $y = 3x - 1$, $6x - 2y = 2$.
2. Solve the system $y = -x + 4$, $2x + 2y = 5$.
3. Solve the system $y = 5x$, $2x + y = 0$.
4. For which number $r$ does the system $y = x + 3$, $x - y = r$ have infinitely many solutions? What happens for the other values of $r$?
:::
