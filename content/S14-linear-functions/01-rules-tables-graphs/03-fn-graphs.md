---
title: The graph of a rule
---

A table shows a few pairs of an input and its output. Each pair is two numbers in order, so it is a point of the [[coordinate-plane|coordinate plane]]: the input across and the output up. When we plot the points of a table, we see the shape of the rule. @fig:fn-plot shows two tables as points. The first is the linear function $y = 3x + 1$. The second is the area $y = x^{2}$ of a square with the side $x$.

::: figure fig:fn-plot {fig=s14-fn-plot width=0.95}
(a) The points of $y = 3x + 1$ for $x = 0$ to 4. Each dashed step goes 1 across and 3 up. (b) The points of the area $y = x^{2}$ for $x = 0$ to 4. The steps go 1 across and 1, 3, 5 and 7 up.
:::

In picture (a) the points climb in a staircase with equal steps, and they look like a straight row. In picture (b) the steps get taller, and the row of points bends upwards. The difference in the pictures is the difference in the tables that we saw in @sec:fn-steps.

## Points on the graph

The graph of a rule is the set of all the points (input, output) of the rule. S17 calls it the [[function-graph>|graph of a function]]. For the rule $y = 3x + 1$, the graph holds the points $(0, 1)$, $(1, 4)$ and $(2, 7)$ of the table. It also holds a point for every other input, such as $(\tfrac{1}{3}, 2)$ and $(-2, -5)$. A table shows a few of the points. The graph has all of them.

::: proposition prop:fn-on-graph (A point on the graph)
The point $(p, q)$ is on the graph of the linear function $y = mx + b$ exactly when $q = mp + b$.
:::

::: proof
The point $(p, q)$ is on the graph when $q$ is the output of the rule for the input $p$. The rule gives the output $mp + b$ for the input $p$. So the point is on the graph when $q = mp + b$, and only then. If $q$ is a different number, the point is above or below the graph, at the input $p$.
:::

So to test a point, we [[substitution|substitute]] its first coordinate into the formula and compare the result with its second coordinate. This is the same test as for a solution of an equation in S11. The graph of $y = mx + b$ is the set of the solutions $(x, y)$ of the equation with two unknowns.

::: example ex:fn-on-graph (Testing points)
Which of these points are on the graph of $y = -2x + 5$?

1. $(1, 3)$: $-2 \times 1 + 5 = 3$. Yes.
2. $(4, -3)$: $-2 \times 4 + 5 = -3$. Yes.
3. $(-1, 3)$: $-2 \times (-1) + 5 = 7$, and $7 \ne 3$. No. The point $(-1, 7)$ is on the graph, 4 units above $(-1, 3)$.
4. $(0, 5)$: $-2 \times 0 + 5 = 5$. Yes. This is the point where the graph crosses the $y$-axis.
:::

## The staircase of a linear function

The staircase in @fig:fn-plot (a) has equal steps. This is true for every linear function, and @prop:fn-equal-steps gives the reason.

::: proposition prop:fn-staircase (Equal steps on the graph)
Take the points of a linear function $y = mx + b$ at the inputs $x_1$, $x_1 + h$, $x_1 + 2h$, and so on, with a fixed step $h$. From each point to the next, the graph goes $h$ across and $m \times h$ up. When $m \times h$ is negative, it goes down by the opposite number.
:::

::: proof
From one input to the next, the input grows by $h$. By @prop:fn-equal-steps the output grows by $m \times h$, at every place. The input is the move across, and the output is the move up. So each step of the staircase is $h$ across and $m \times h$ up.
:::

The steps of the staircase have the same width and the same height everywhere. Chapter 2 shows with similar triangles that such points lie on one straight line, and that every point of the graph between them lies on the same line. For now, we draw the graph of a linear function through its points with a ruler, and we check the line with a third point.

::: example ex:fn-method-graph (Drawing the graph of a linear function)
Draw the graph of $y = -2x + 3$ for the inputs from $-1$ to 3.

Step 1. Make a table for the inputs $-1$, 0, 1, 2 and 3. The outputs are $5$, $3$, $1$, $-1$ and $-3$.

Step 2. Draw the axes. The inputs go from $-1$ to 3, and the outputs go from $-3$ to 5. So mark the $x$-axis from $-2$ to 4 and the $y$-axis from $-4$ to 6.

Step 3. Plot the five points $(-1, 5)$, $(0, 3)$, $(1, 1)$, $(2, -1)$ and $(3, -3)$. Each step goes 1 across and 2 down, because $m = -2$.

Step 4. The points make a straight row. Draw a line through them with a ruler.

Step 5. Check: the input $\tfrac{1}{2}$ gives $-1 + 3 = 2$. The point $(\tfrac{1}{2}, 2)$ is on your line, half way between $(0, 3)$ and $(1, 1)$.
:::

## Dots or a line?

A graph of a story may be a row of dots, or a whole line. It depends on the inputs that make sense. @fig:fn-dots-or-line shows the two cases.

::: figure fig:fn-dots-or-line {fig=s14-fn-dots-or-line width=0.95}
(a) The cost of tickets at 5 each. You can buy 0, 1, 2 or more tickets, but not $2\tfrac{1}{2}$ tickets, so the graph is a row of dots. (b) The water in a tank: 10 litres at the start and 4 litres more each minute. Every time makes sense, so the graph is a whole line. After 2.5 minutes the tank holds 20 litres.
:::

The tickets have the rule $y = 5x$, and the water has the rule $y = 4t + 10$. Both are linear functions. For the tickets, only the whole numbers 0, 1, 2, ... are inputs, so the graph is the separate points. For the water, every time from the start to the moment when the tank is full is an input, so the graph is the whole piece of a line. The formula by itself does not decide the shape of the graph. The story decides which inputs the rule accepts.

::: example ex:fn-join (A non-example)
Mai draws the graph of the number of wheels on $x$ bicycles, $y = 2x$, for $x = 0$ to 5. She joins the points with a line. But the line passes through the point $(2\tfrac{1}{2}, 5)$, and two and a half bicycles make no sense. The graph of this rule is the six dots $(0, 0)$, $(1, 2)$, ..., $(5, 10)$, with no line between them. A dashed line through the dots can help the eye. It is not part of the graph.
:::

::: pitfall pit:fn-scale (Uneven marks on an axis)
When Leo draws a graph, he writes the outputs 1, 4, 7, 10 at equal distances on the $y$-axis, one number on each line of his squared paper. Then the points of $y = 3x + 1$ look like the points of $y = x + 1$. The marks on an axis must have equal steps of number for equal steps of length. Choose a step for each axis, such as 1 or 2 or 5 for each square, and keep it along the whole axis.
:::

::: check chk:fn-graphs
1. Which of the points $(2, 1)$, $(-1, -8)$ and $(0, -5)$ are on the graph of $y = 3x - 5$?
2. Draw the graph of $y = x - 2$ for the inputs from $-2$ to 4.
3. A bus ticket costs 2, and the cost of $n$ tickets is $2n$. Should the points of its graph be joined? Say why.
4. On the graph of $y = 4x - 1$, the points have the inputs 1, 3, 5 and 7. How far across and how far up is each step from one point to the next?
:::
