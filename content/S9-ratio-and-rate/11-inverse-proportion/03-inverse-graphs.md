---
title: Graphs of inverse proportion
---

In Chapter 9 the graph of a proportional relationship was a straight line through the point $(0, 0)$. What does the graph of the painters look like? Make a table first. The fence needs 24 hours of painting, so for each number of painters the hours are $24 \div$ (painters).

| Painters $x$ | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Hours $y$ | 24 | 12 | 8 | 6 | 4 | 3 | 2 | 1 |

Each column is a point $(x, y)$ on a grid: the painters on the horizontal axis and the hours on the vertical axis. @fig:ivp-graph shows the eight points.

::: figure fig:ivp-graph {fig=s9-ivp-graph width=0.85}
The points of the painters' table, with $x \times y = 24$ for each point. A smooth curve goes through them. It comes down steeply on the left and gets flat on the right, and it does not touch either axis.
:::

## Plot from a table

::: example ex:ivp-plot-steps (Plot an inverse proportion)
The quantities $x$ and $y$ are inversely proportional with $x \times y = 12$. Draw the graph for $x$ from 1 to 12.

Step 1. Choose values of $x$ that divide 12: 1, 2, 3, 4, 6 and 12.

Step 2. Find each $y$ with $y = 12 \div x$: 12, 6, 4, 3, 2 and 1.

Step 3. Check each pair: $1 \times 12$, $2 \times 6$, $3 \times 4$, $4 \times 3$, $6 \times 2$ and $12 \times 1$ are all 12.

Step 4. Draw the axes. The largest value on each axis is 12, so mark both axes from 0 to 12.

Step 5. Plot the six points $(1, 12)$, $(2, 6)$, $(3, 4)$, $(4, 3)$, $(6, 2)$ and $(12, 1)$.

Step 6. If the quantities can take values between the points, join the points with a smooth curve. Do not use a ruler.
:::

In Step 6, think about the story. A time or a speed can be 2.5 or 7.2, so the curve has a meaning between the points. The number of painters must be a whole number. For the painters, the points tell the story, and the curve only helps the eye.

## Rectangles under the curve

Each point $(x, y)$ of the graph is the corner of a rectangle with one corner at $(0, 0)$. Its width is $x$ and its height is $y$. So its area is $x \times y$, which is the constant product. @fig:ivp-rects shows three of these rectangles for the painters.

::: figure fig:ivp-rects {fig=s9-ivp-rects width=1}
Three points on the curve $x \times y = 24$, each with its rectangle from $(0, 0)$. (a) 2 by 12. (b) 4 by 6. (c) 8 by 3. The rectangles have different shapes and the same area, 24.
:::

This is the area model of @sec:constant-product again, drawn on the grid. A tall thin rectangle and a wide flat rectangle can have the same area. As the corner moves to the right along the curve, the rectangle gets wider and flatter, and its area stays 24.

## The curve never meets the axes

::: proposition prop:ivp-no-axis (The graph stays away from the axes)
Let $x$ and $y$ be inversely proportional with constant product $c$. Then no point of the graph lies on an axis, and the graph is not a straight line.
:::

::: proof
A point on the vertical axis has $x = 0$. Then $x \times y = 0 \times y = 0$, whatever $y$ is. But the product must be $c$, and $c$ is larger than 0, because $x$ and $y$ are larger than 0. So no point of the graph has $x = 0$. In the same way, a point with $y = 0$ has the product 0, so no point of the graph lies on the horizontal axis.

Now take the three points $(1, c)$, $(2, c \div 2)$ and $(4, c \div 4)$ of the graph. From the first point to the second, $x$ grows by 1 and $y$ goes down by $c \div 2$. From the second point to the third, $x$ grows by 2, twice as much, so on a line $y$ would go down by $2 \times (c \div 2) = c$. But $y$ goes down only by $c \div 2 - c \div 4 = c \div 4$. So the three points are not on one line.
:::

You can also see the first part in the story. Zero painters never paint the fence, so there is no point for $x = 0$. And no team of painters finishes in 0 hours. As the number of painters grows, the time gets smaller and smaller, but it is never 0. The curve comes closer and closer to the horizontal axis and never touches it.

## Direct and inverse side by side

@fig:ivp-two-graphs shows the two kinds of graph next to each other. The table below gives the differences.

::: figure fig:ivp-two-graphs {fig=s9-ivp-two-graphs width=1}
Two graphs. (a) A direct proportion, $y = 2 \times x$: a straight line through $(0, 0)$ that goes up. (b) An inverse proportion, $y = 12 \div x$: a curve that goes down and does not meet the axes.
:::

| | Direct proportion | Inverse proportion |
| --- | --- | --- |
| What stays the same | $y \div x$ | $x \times y$ |
| As $x$ grows, $y$ | grows | gets smaller |
| Shape of the graph | a straight line | a curve |
| Through $(0, 0)$? | yes | no, it never meets an axis |

::: example ex:ivp-line-down (A non-example: a line that goes down)
The water left in the tank of @fig:ivp-tank also goes down as the time grows. But its points lie on a straight line, and the line meets both axes: at $(0, 60)$ when the tap opens, and at $(6, 0)$ when the tank is empty. A graph that goes down is not always an inverse proportion. If the points lie on a line, or if the graph meets an axis, the quantities are not inversely proportional.
:::

::: pitfall pit:ivp-ruler (Joining the points with a ruler)
Kim plots the points $(1, 12)$, $(2, 6)$ and $(4, 3)$ and joins $(1, 12)$ to $(4, 3)$ with one straight line. Then she reads the value at $x = 2$ from her line and gets 9, not 6. The graph of an inverse proportion bends. Between two far points the curve lies below the straight line. Plot more points and draw a smooth curve.
:::

::: check chk:ivp-graphs
1. The quantities $x$ and $y$ are inversely proportional with $x \times y = 36$. Make a table for $x = 1, 2, 3, 4, 6, 9, 12, 18$ and $36$, and plot the points.
2. Sam says: "My graph of an inverse proportion goes through $(0, 10)$." Explain why this cannot be right.
3. Which of these points lie on the curve $x \times y = 18$: $(2, 9)$, $(3, 5)$, $(6, 3)$, $(9, 2)$, $(18, 0)$?
:::
