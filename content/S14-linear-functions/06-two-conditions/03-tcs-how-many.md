---
title: One solution, none, or infinitely many
---

Tuan has 20 and saves 5 each week. Lan has 12 and saves 5 each week too. After $x$ weeks, Tuan has $y = 5x + 20$ and Lan has $y = 5x + 12$. When do they have the same amount? Never: Tuan is always 8 ahead. The system $y = 5x + 20$, $y = 5x + 12$ has no solution, and its two lines are parallel. In this section we prove that a system of two linear equations has exactly one solution, no solution, or infinitely many, and we tell the three cases apart from the equations.

## The three cases

@fig:tcs-three-cases shows the three ways two lines in a plane can lie. They can cross at one point. They can be parallel, with no common point. Or the two equations can give the same line, and then every point of the line is common.

::: figure fig:tcs-three-cases {fig=s14-tcs-three-cases width=0.95}
Three systems. Left: $y = x + 1$ and $y = -x + 3$ cross at $(1, 2)$, one solution. Middle: $y = \tfrac{1}{2}x + 2$ and $y = \tfrac{1}{2}x - 1$ are parallel, no solution. Right: $x + 2y = 2$ and $2x + 4y = 4$ give the same line, infinitely many solutions.
:::

::: theorem thm:tcs-how-many (The number of solutions)
Consider the system $y = m_1 x + b_1$, $y = m_2 x + b_2$.

1. If $m_1 \neq m_2$, the system has exactly one solution. Its first coordinate is $x = \frac{b_2 - b_1}{m_1 - m_2}$.
2. If $m_1 = m_2$ and $b_1 \neq b_2$, the system has no solution.
3. If $m_1 = m_2$ and $b_1 = b_2$, every point of the line $y = m_1 x + b_1$ is a solution, so the system has infinitely many solutions.
:::

::: proof
A pair $(x, y)$ is a solution exactly when $y = m_1 x + b_1$ and $m_1 x + b_1 = m_2 x + b_2$. The second condition is
$$(m_1 - m_2)x = b_2 - b_1.$$

Case 1. If $m_1 \neq m_2$, this equation has exactly one solution, $x = \frac{b_2 - b_1}{m_1 - m_2}$. The first condition then gives exactly one $y$. So the system has exactly one solution.

Case 2. If $m_1 = m_2$ and $b_1 \neq b_2$, the equation reads $0 \times x = b_2 - b_1$. The left side is 0 for every $x$, and the right side is not 0. So no $x$ works, and the system has no solution.

Case 3. If $m_1 = m_2$ and $b_1 = b_2$, the two equations are the same, and the equation reads $0 \times x = 0$, which holds for every $x$. Each number $x$ gives the solution $(x, m_1 x + b_1)$, and different numbers $x$ give different pairs. So there are infinitely many solutions.
:::

Vertical lines fit the same picture. A vertical line $x = k$ and a line $y = mx + b$ meet at exactly one point, $(k, mk + b)$. Two vertical lines $x = k_1$ and $x = k_2$ have no common point when $k_1 \neq k_2$, and they are the same line when $k_1 = k_2$.

## Never exactly two

The theorem leaves no room for a system of two linear equations with exactly two solutions, or with exactly three. We can also see this directly from Chapter 4.

::: proposition prop:tcs-two-solutions (Two solutions give infinitely many)
Suppose that a system of two linear equations in $x$ and $y$ has two different solutions. Then both equations have the same line as their graph, and the system has infinitely many solutions.
:::

::: proof
Let $A$ and $B$ be the two different solutions, as points. By @prop:tcs-meet, both points are on the first line and on the second line. By Chapter 4, through two different points there is exactly one line. So the two lines are the same line. By @prop:tcs-meet again, every point of this line is a solution, and a line has infinitely many points.
:::

In S15 a line meets a parabola, and that system can have exactly two solutions. The proposition says that this never happens for two lines.

## Counting the solutions

To count the solutions of a system, write both equations in slope-intercept form, then compare the slopes and the intercepts.

::: example ex:tcs-count (How many solutions?)
Count the solutions of the system $2x + y = 3$ with each of the equations $4x + 2y = 6$, $4x + 2y = 10$ and $x - y = 3$.

Step 1. Write $2x + y = 3$ as $y = -2x + 3$.

Step 2. The equation $4x + 2y = 6$ gives $2y = -4x + 6$, so $y = -2x + 3$. The slope and the intercept are the same, so the system has infinitely many solutions, one for each point of the line.

Step 3. The equation $4x + 2y = 10$ gives $y = -2x + 5$. The slope is the same, $-2$, but the intercepts 3 and 5 differ. The lines are parallel, and the system has no solution.

Step 4. The equation $x - y = 3$ gives $y = x - 3$. The slopes $-2$ and 1 differ, so the system has exactly one solution. From $-2x + 3 = x - 3$ we get $3x = 6$, so $x = 2$ and $y = -1$. Check: $2 \times 2 + (-1) = 3$ and $2 - (-1) = 3$.
:::

In Step 2, the equation $4x + 2y = 6$ is $2x + y = 3$ with both sides doubled. Such a second equation gives the same line, and it says nothing new. In Step 3 the left sides are doubled but the right sides are not, so the two facts disagree.

::: example ex:tcs-not-none (A non-example: not every pair of rules disagrees)
The equations $y = 2x + 1$ and $y = 2x + 1$ have the same slope, but this system is not the case of no solution. Its intercepts are equal too, so the two equations give one line, and every point of it is a solution. Equal slopes tell us only that the lines do not cross at one point.
:::

::: pitfall pit:tcs-same-slope (Same slope, so no solution?)
Mai sees the slope $-\tfrac{1}{2}$ in both equations of the system $x + 2y = 2$, $2x + 4y = 4$, and she writes "no solution". But both equations give $y = -\tfrac{1}{2}x + 1$, with the same intercept. The system has infinitely many solutions. After equal slopes, always compare the intercepts.
:::

::: check chk:tcs-how-many
1. How many solutions does the system $y = 3x + 1$, $y = 3x - 2$ have?
2. How many solutions does the system $x - 2y = 4$, $-2x + 4y = -8$ have?
3. How many solutions does the system $y = 4x$, $y = -x + 5$ have? Find them.
4. For which number $b$ does the system $y = 2x + b$, $6x - 3y = 9$ have infinitely many solutions? How many solutions does it have for the other values of $b$?
:::
