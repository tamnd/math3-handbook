---
title: Through the origin
---

A pair of values $(x, y)$ is a point on a grid: go $x$ across and $y$ up. The point $(0, 0)$, where the two axes meet, is called the origin of the grid. In Chapter 4 the points of a steady speed lay on a straight line through the origin. This is true for every proportional relationship.

## A straight line through 0

::: proposition prop:prp-line (The graph is a straight line through the origin)
Let $y = k \times x$, with $k$ larger than 0. Then the points $(x, y)$ lie on a straight line through the origin. For each step of 1 across, the line goes $k$ up. The line goes through the point $(1, k)$.
:::

::: proof
For $x = 0$, $y = k \times 0 = 0$, so the origin is on the graph. For $x = 1$, $y = k$, so $(1, k)$ is on the graph. Take any two values $x$ and $x + 1$. Their values of $y$ are $k \times x$ and $k \times x + k$, so a step of 1 across goes up by $k$, wherever the step starts. In the same way, a step of $\tfrac{1}{2}$ across goes up by $\tfrac{k}{2}$, and a step of $h$ across goes up by $k \times h$. Every step of the same size across goes the same amount up, so the graph never bends: it is a straight line.
:::

@fig:prp-steps shows the steps for $y = 1.5 \times x$. Each step goes 1 across and 1.5 up, and the steps make a staircase under the line.

::: figure fig:prp-steps {fig=s9-prp-steps width=1}
The graph of $y = 1.5 \times x$. Each step of 1 across goes 1.5 up. All the steps are the same, so the points lie on one straight line through the origin and through $(1, 1.5)$.
:::

## Reading $k$ from a graph

The point of the line above $x = 1$ is $(1, k)$. So you can read $k$ at $x = 1$. When that point is hard to read, take any point $(x, y)$ of the line with $x$ not 0, and divide: $k = y \div x$.

The larger $k$ is, the more the line goes up for each step across. So a larger $k$ gives a steeper line. @fig:prp-steep shows three lines.

::: figure fig:prp-steep {fig=s9-prp-steep width=1}
Three proportional relationships on one grid: $y = 0.5 \times x$, $y = x$ and $y = 2 \times x$. All three go through the origin. Above $x = 1$ they are at 0.5, 1 and 2, the three constants. The larger the constant, the steeper the line.
:::

::: example ex:prp-two-cars (Two cars on one graph)
@fig:prp-compare shows the distances of two cars at steady speeds. Which car is faster, and by how much?

Car A goes through the point $(2, 160)$, so its constant is $160 \div 2 = 80$: it goes 80 km each hour. Car B goes through $(3, 180)$, so its constant is $180 \div 3 = 60$. Car A is faster by $80 - 60 = 20$ km/h. Its line is the steeper one.
:::

::: figure fig:prp-compare {fig=s9-prp-compare width=1}
The distance against the time for two cars at steady speeds. Car A passes $(2, 160)$, and car B passes $(3, 180)$. The line of car A is steeper, so car A is faster.
:::

## Every straight line through the origin

The converse is also true: a straight line through the origin is always the graph of a proportional relationship.

::: proposition prop:prp-line-converse (A line through the origin is proportional)
Let the points $(x, y)$ of a relationship lie on a straight line through the origin, and let the line not be the vertical axis. Then $y$ is proportional to $x$.
:::

::: proof
The line is not the vertical axis, so it meets the vertical line through $x = 1$ at one point. Call that point $(1, k)$. By @prop:prp-line, the graph of $y = k \times x$ is a straight line through $(0, 0)$ and $(1, k)$. Only one straight line goes through two given points. So the line of the relationship is the graph of $y = k \times x$, and every pair has $y = k \times x$. By @prop:prp-equation, $y$ is proportional to $x$.
:::

::: pitfall pit:prp-straight-not-enough (A straight line is not enough)
A straight line that does not go through the origin is not the graph of a proportional relationship. The taxi of @sec:same-ratio-every-time has the points $(1, 7)$, $(2, 9)$ and $(3, 11)$. They lie on a straight line, but the line meets the vertical axis at 5, not at 0. Check both: a straight line, and the origin.
:::

::: check chk:prp-graph
1. The line of a proportional relationship goes through $(4, 10)$. Find $k$, and the value of $y$ at $x = 6$.
2. Which line is steeper, $y = 3 \times x$ or $y = 2.5 \times x$? Give a reason.
3. A line goes through $(0, 0)$ and $(5, 3)$. Write its equation.
:::
