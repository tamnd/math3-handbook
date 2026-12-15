---
title: Solving with a graph
---

Two friends walk toward each other on a straight road. Each one has a rule for the place at each minute, and each rule has a line as its graph. They meet at the place and the minute that fit both rules. In the picture, this is the point where the two lines cross. In this section we prove that the solutions of a system are the common points of the two graphs, and we solve systems by drawing.

## Solutions are common points

The graph of an equation in $x$ and $y$ is the set of the points $(x, y)$ whose coordinates make the equation true. By Chapter 3, the graph of a linear equation in two variables is a line.

::: proposition prop:tcs-meet (Solutions and common points)
A pair $(x, y)$ is a solution of a system of two equations in $x$ and $y$ exactly when the point $(x, y)$ is on the graph of each equation. For two linear equations, the solutions of the system are the points where the two lines meet.
:::

::: proof
The pair $(x, y)$ is a solution of the system exactly when it makes the first equation true and it makes the second equation true. The first holds exactly when the point $(x, y)$ is on the first graph, and the second holds exactly when the point is on the second graph. So the pair is a solution exactly when the point is on both graphs. For linear equations both graphs are lines, by Chapter 3, and the points on both lines are the points where they meet.
:::

## The method

To solve a system with a graph, follow four steps.

1. Write each equation in the form $y = mx + b$, or $x = k$ for a vertical line.
2. Draw both lines on squared paper, with two points of each line.
3. Read the coordinates of the point where the lines meet.
4. Check the pair in both equations of the system.

Step 4 is part of the method, not an extra. A drawing is never exact, so only the check proves that the point is a solution.

::: example ex:tcs-graph (A system solved by a graph)
Solve the system $x + y = 6$, $x - y = 2$.

Step 1. The first equation gives $y = -x + 6$, and the second gives $y = x - 2$.

Step 2. The first line passes through $(0, 6)$ and $(6, 0)$. The second line passes through $(0, -2)$ and $(2, 0)$. @fig:tcs-graph shows both lines.

Step 3. The lines meet at the point $(4, 2)$.

Step 4. Check: $4 + 2 = 6$ and $4 - 2 = 2$. Both are true, so $(4, 2)$ is a solution.

The slopes $-1$ and 1 differ, so by Chapter 5 the lines are not parallel, and they meet at one point only. So $(4, 2)$ is the only solution.
:::

::: figure fig:tcs-graph {fig=s14-tcs-graph width=0.55}
The lines $y = -x + 6$ and $y = x - 2$ meet at $(4, 2)$. The pair $(4, 2)$ is the solution of the system $x + y = 6$, $x - y = 2$.
:::

A vertical line works in the same way. The line $x = 3$ and the line $y = 2x - 1$ meet where $x = 3$ and $y = 2 \times 3 - 1 = 5$. So the system $x = 3$, $y = 2x - 1$ has the solution $(3, 5)$.

## When the graph gives only an estimate

The graph shows the meeting point well when its coordinates are whole numbers. When they are fractions, the point falls between the lines of the grid, and we can only estimate it.

::: example ex:tcs-estimate (A non-example: reading is not solving)
Solve the system $y = 2x - 1$, $y = -x + 3$. @fig:tcs-estimate shows the two lines. They seem to meet near $(1, 2)$. But check the pair: $2 \times 1 - 1 = 1$, not 2. The second equation holds, since $-1 + 3 = 2$, but the first fails. So $(1, 2)$ is not a solution.

The exact point comes from the proof of Chapter 5. On both lines $y$ is the same, so $2x - 1 = -x + 3$. Then $3x = 4$, and $x = \tfrac{4}{3}$. Put this into the first equation: $y = \tfrac{8}{3} - 1 = \tfrac{5}{3}$. Check the second: $-\tfrac{4}{3} + 3 = \tfrac{5}{3}$. The solution is $(\tfrac{4}{3}, \tfrac{5}{3})$, a point between the lines of the grid.
:::

::: figure fig:tcs-estimate {fig=s14-tcs-estimate width=0.55}
The lines $y = 2x - 1$ and $y = -x + 3$ meet at $(\tfrac{4}{3}, \tfrac{5}{3})$, between the lines of the grid. The nearest point of the grid, $(1, 2)$, is not on the first line.
:::

So a graph shows how many solutions there are, and it gives a good estimate of each one. For the exact values we need the algebra of Chapters 7 and 8. The graph then remains a useful check: an exact answer far from the meeting point of the drawing has an error.

::: pitfall pit:tcs-read-off (A point read from a graph)
Bao draws $y = 3x - 5$ and $y = -x + 2$, and he reads the meeting point $(2, 1)$. He writes it as the answer without a check. The first equation holds, since $6 - 5 = 1$, but the second gives $-2 + 2 = 0$, not 1. The exact point is $(\tfrac{7}{4}, \tfrac{1}{4})$. Put every pair read from a graph into both equations. If a check fails, the pair is only an estimate.
:::

::: check chk:tcs-graph
1. Solve the system $y = x + 1$, $y = -x + 5$ with a graph, and check your answer.
2. Solve the system $2x + y = 4$, $x - y = -1$ with a graph, and check your answer.
3. Lan reads the point $(1, 3)$ from her graph of $y = 4x - 1$ and $y = x + 2$. Is it a solution of the system? Find the exact solution.
4. Where do the lines $x = -2$ and $y = 3x + 4$ meet?
:::
