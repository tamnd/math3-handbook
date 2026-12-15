---
title: The graph of a linear function is a line
---

In Chapter 1 we drew the points of $y = 3x + 1$ for the inputs 0, 1, 2, 3 and 4. They made a staircase with equal steps, and a ruler passed through all of them. But a ruler is not a proof. Perhaps the points bend a little, by less than the width of a pencil. And what about the inputs between the whole numbers, such as $\tfrac{1}{3}$ or $2.5$? In this section we prove that all the points of the graph of a [[linear-function|linear function]] lie on one straight line, and that the line has the slope $m$.

## The slope between two points of the graph

We start with the algebra. Take two points of the graph of $y = mx + b$ and find the slope between them.

::: proposition prop:slp-graph-slope (Slope between two points of a graph)
Let $y = mx + b$ be a linear function, and let $(x_1, y_1)$ and $(x_2, y_2)$ be two points of its graph with $x_1 \neq x_2$. Then the slope between them is $m$.
:::

::: proof
The points are on the graph, so $y_1 = mx_1 + b$ and $y_2 = mx_2 + b$. The rise is
$$y_2 - y_1 = (mx_2 + b) - (mx_1 + b) = mx_2 - mx_1 = m \times (x_2 - x_1).$$
The run is $x_2 - x_1$, and it is not 0. So the slope is $\frac{m \times (x_2 - x_1)}{x_2 - x_1} = m$.
:::

This is the equal-steps property of Chapter 1 in a new form. There, an increase of $h$ in the input gave an increase of $m \times h$ in the output. Here the run is the increase of the input, and the rise is the increase of the output.

## The graph is a line

Now we join the algebra and the geometry. The proof uses the test for a point on a line, @prop:slp-test, from the previous section.

::: theorem thm:slp-graph-line (The graph of a linear function is a line)
The graph of $y = mx + b$ is a straight line with the slope $m$. It is the line through the points $(0, b)$ and $(1, m + b)$.
:::

::: proof
The points $A = (0, b)$ and $B = (1, m + b)$ are on the graph, because $m \times 0 + b = b$ and $m \times 1 + b = m + b$. Let $L$ be the line through $A$ and $B$. The run from $A$ to $B$ is 1, so $L$ is not vertical, and its slope is $\frac{(m + b) - b}{1} = m$.

First we show that each point of the graph is on $L$. The point $A$ is on $L$. Let $C = (x, mx + b)$ be a point of the graph with $x \neq 0$. By @prop:slp-graph-slope the slope from $A$ to $C$ is $m$. By @prop:slp-test, $C$ is on $L$.

Next we show that each point of $L$ is on the graph. Let $D = (x, y)$ be a point of $L$. If $x = 0$, then $D$ is the point where $L$ meets the vertical axis, and that point is $A$. So $D$ is on the graph. If $x \neq 0$, the slope from $A$ to $D$ is $m$ by @thm:slp-same. So $\frac{y - b}{x - 0} = m$, which gives $y - b = mx$ and $y = mx + b$. So $D$ is on the graph.

So the graph and the line $L$ have the same points.
:::

@fig:slp-graph-line shows the proof for $y = \tfrac{1}{2}x + 1$. The two tinted triangles start at $A = (0, 1)$. Each one has a rise that is $\tfrac{1}{2}$ of its run.

::: figure fig:slp-graph-line {fig=s14-slp-graph-line width=0.65}
The graph of $y = \tfrac{1}{2}x + 1$. From $A = (0, 1)$ to $B = (1, \tfrac{3}{2})$ the run is 1 and the rise is $\tfrac{1}{2}$. From $A$ to $C = (4, 3)$ the run is 4 and the rise is 2. Every point of the graph gives the slope $\tfrac{1}{2}$ with $A$, so it is on the line $AB$.
:::

The theorem has two parts, and both matter. The first part says that the points of the graph do not bend away from the line, even at inputs such as $\tfrac{1}{3}$. The second part says that the line has no extra points that are not on the graph. So when we draw the line through two points of the graph, the whole line is the graph, and every point of it solves $y = mx + b$.

From now on we call $m$ the slope of the linear function $y = mx + b$, and we speak of "the line $y = mx + b$". Chapter 3 studies the second number, $b$.

::: example ex:slp-draw-graph (Drawing a graph with two points)
Draw the graph of $y = -2x + 3$.

Step 1. Choose two inputs that are far apart, for a precise drawing: $x = -1$ and $x = 3$.

Step 2. Find the outputs: $(-2) \times (-1) + 3 = 5$ and $(-2) \times 3 + 3 = -3$. The points are $(-1, 5)$ and $(3, -3)$.

Step 3. Draw the line through the two points.

Step 4. Check with a third point. For $x = 1$ the output is $(-2) \times 1 + 3 = 1$, and the line passes through $(1, 1)$. The slope of the line is $\frac{(-3) - 5}{3 - (-1)} = \frac{-8}{4} = -2$, which is $m$.
:::

## Proportional relationships

A [[proportional-relationship|proportional relationship]] $y = kx$ from S9 is a linear function with $m = k$ and $b = 0$. So the theorem says that its graph is the line through the origin with the slope $k$. The [[constant-of-proportionality|constant of proportionality]] is the slope.

For example, apples cost 3 for each kilogram. The cost of $x$ kg is $y = 3x$. The graph is the line through $(0, 0)$ and $(1, 3)$, with the slope 3. The slope is the [[unit-rate|unit rate]], the price of 1 kg. In S9 we saw that the graph of a proportional relationship is a line through the origin. Now we have a proof, and we know that its steepness is the unit rate.

::: example ex:slp-not-line (A non-example)
The graph of $y = x^{2}$ is not a line. Take the points $(0, 0)$, $(1, 1)$ and $(2, 4)$ of the graph. The slope from $(0, 0)$ to $(1, 1)$ is 1. The slope from $(0, 0)$ to $(2, 4)$ is $\tfrac{4}{2} = 2$. By @thm:slp-same, two pairs of points on one line give the same slope. So the three points are not on one line. The graph bends, and S15 draws it.
:::

::: pitfall pit:slp-first-number (The slope is the number in front of x)
Mai reads the slope of $y = 5 - 2x$ as 5, because 5 is the first number in the formula. But the slope is the number that multiplies $x$. Write the formula as $y = -2x + 5$: the slope is $-2$. A check with two points confirms it. For $x = 0$ and $x = 1$ the outputs are 5 and 3, so the line falls 2 for each unit to the right.
:::

::: check chk:slp-graph-line
1. Find the slope of each line: $y = 4x - 7$, $y = 6 - x$, $y = \tfrac{2}{3}x$, $y = 8$.
2. Find two points of the line $y = 3x - 2$, and use them to check that its slope is 3.
3. Is the point $(5, 13)$ on the line $y = 3x - 2$? Is the point $(-1, -4)$?
4. A car uses 6 litres of fuel for each 100 km. Write the rule for the fuel $f$ in litres for $d$ km, and give the slope of its graph.
:::
