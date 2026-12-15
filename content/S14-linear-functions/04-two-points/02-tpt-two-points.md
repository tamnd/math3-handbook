---
title: Two points
---

Through two points we can draw one straight line with a ruler, and only one. So two points tell us everything about a line. But how do we get from the two points to the equation of the line? And if we take two other points of the same line, do we get the same equation? In this section we answer both questions. The answer to the second one is "yes", and we prove it with algebra.

## The slope first, then the equation

Take the points $(1, 2)$ and $(3, 8)$. A line through them that is not vertical has an equation $y = mx + b$. We find $m$ first, and then $b$.

::: example ex:tpt-two (The line through two points)
Write the equation of the line through $(1, 2)$ and $(3, 8)$. @fig:tpt-two-points shows the line.

Step 1. Find the slope from the first point to the second: $m = \frac{8 - 2}{3 - 1} = \frac{6}{2} = 3$.

Step 2. Use one point and the slope in point-slope form: $y - 2 = 3(x - 1)$.

Step 3. Expand and solve for $y$: $y - 2 = 3x - 3$, so $y = 3x - 1$.

Step 4. Check with the other point: $3 \times 3 - 1 = 9 - 1 = 8$. The point $(3, 8)$ is on the line.
:::

::: figure fig:tpt-two-points {fig=s14-tpt-two-points width=0.55}
The line through $(1, 2)$ and $(3, 8)$. The run is 2 and the rise is 6, so the slope is 3. The line crosses the vertical axis at $-1$, and its equation is $y = 3x - 1$.
:::

In Step 2 we could also use the point $(3, 8)$: $y - 8 = 3(x - 3)$, so $y = 3x - 9 + 8 = 3x - 1$. The answer is the same. In Step 4 we checked the point that we did not use in Step 2. This check costs little, and it finds most errors of sign.

Instead of the point-slope form, we can find $b$ directly. Put one point in $y = 3x + b$: $2 = 3 \times 1 + b$, so $b = -1$. This is the same work in another order.

## The theorem

Now we do the same work with letters. This shows that the method always works, and that it gives only one answer.

::: theorem thm:tpt-two-points (The line through two points)
Let $P = (x_1, y_1)$ and $Q = (x_2, y_2)$ be two points with $x_1 \neq x_2$. There is exactly one equation $y = mx + b$ whose graph passes through both points. Its numbers are
$$m = \frac{y_2 - y_1}{x_2 - x_1} \quad \text{and} \quad b = y_1 - m x_1.$$
Its graph is the line through $P$ and $Q$.
:::

::: proof
First we show that there is at most one such equation. Suppose that the graph of $y = mx + b$ passes through $P$ and $Q$. Then
$$y_1 = m x_1 + b \quad \text{and} \quad y_2 = m x_2 + b.$$
We subtract the first equation from the second. The number $b$ goes away:
$$y_2 - y_1 = m x_2 - m x_1 = m(x_2 - x_1).$$
Since $x_2 - x_1 \neq 0$, we can divide by it: $m = \frac{y_2 - y_1}{x_2 - x_1}$. Then the first equation gives $b = y_1 - m x_1$. So $m$ and $b$ can only be these two numbers.

Next we show that these numbers work. Let $m$ and $b$ be the two numbers of the theorem. Then $m x_1 + b = m x_1 + y_1 - m x_1 = y_1$, so $P$ is on the graph. And
$$m x_2 + b = m x_2 + y_1 - m x_1 = y_1 + m(x_2 - x_1) = y_1 + (y_2 - y_1) = y_2,$$
so $Q$ is on the graph too.

Last, by Chapter 2 the graph of $y = mx + b$ is a line. It passes through $P$ and $Q$, so it is the line through $P$ and $Q$.
:::

The number $m$ of the theorem is the slope from $P$ to $Q$, as Chapter 2 defined it.

## Any two points give the same equation

A line has many points. If we take two other points of the same line, the steps give the same equation.

::: proposition prop:tpt-any-two (The choice of the two points does not matter)
Let $L$ be a line that is not vertical, and let $R$ and $S$ be two different points of $L$. The method of @thm:tpt-two-points, used with $R$ and $S$, gives the equation $y = mx + b$ of $L$ from Chapter 3, whichever points $R$ and $S$ we choose.
:::

::: proof
By the theorem of Chapter 3, $L$ is the graph of one equation $y = mx + b$. The line $L$ is not vertical, so $R$ and $S$ have different first coordinates. Both points are on $L$, so the graph of $y = mx + b$ passes through both. By @thm:tpt-two-points there is only one equation with this property. So the method, used with $R$ and $S$, gives $y = mx + b$.
:::

So we may speak of "the" equation of the line through two points. Two learners who pick different points of the line get the same answer.

## A second example with fractions

::: example ex:tpt-fractions (Negative numbers and fractions)
Write the equation of the line through $(-4, 5)$ and $(2, 1)$.

Step 1. The slope is $m = \frac{1 - 5}{2 - (-4)} = \frac{-4}{6} = -\tfrac{2}{3}$.

Step 2. Use the point $(2, 1)$: $y - 1 = -\tfrac{2}{3}(x - 2)$.

Step 3. Expand: $y - 1 = -\tfrac{2}{3}x + \tfrac{4}{3}$, so $y = -\tfrac{2}{3}x + \tfrac{7}{3}$.

Step 4. Check with $(-4, 5)$: $(-\tfrac{2}{3}) \times (-4) + \tfrac{7}{3} = \tfrac{8}{3} + \tfrac{7}{3} = \tfrac{15}{3} = 5$.
:::

## Two points one above the other

What happens when the two points have the same first coordinate? Then the run is 0, and the slope is not defined. @fig:tpt-vertical shows this case on the left.

::: proposition prop:tpt-vertical (Two points one above the other)
Let $P = (k, y_1)$ and $Q = (k, y_2)$ be two different points with the same first coordinate $k$. Then the line through $P$ and $Q$ is the vertical line $x = k$. No equation $y = mx + b$ has both points on its graph.
:::

::: proof
The two points are different and have the same first coordinate, so $y_1 \neq y_2$. Both points satisfy $x = k$, and the graph of $x = k$ is a line by Chapter 3. So it is the line through $P$ and $Q$.

Suppose that the graph of $y = mx + b$ passed through both points. Then $y_1 = mk + b$ and $y_2 = mk + b$, so $y_1 = y_2$. This is false. So there is no such equation.
:::

::: figure fig:tpt-vertical {fig=s14-tpt-vertical width=0.8}
Left: the points $(3, -1)$ and $(3, 4)$ have the same first coordinate. The line through them is the vertical line $x = 3$, and it has no slope. Right: the points $(-2, 3)$ and $(4, 3)$ have the same second coordinate. The line through them is the horizontal line $y = 3$, with the slope 0.
:::

The other special case is on the right of @fig:tpt-vertical. Two points with the same second coordinate, such as $(-2, 3)$ and $(4, 3)$, give the slope $\frac{3 - 3}{4 - (-2)} = 0$. The method of @thm:tpt-two-points works as usual: $b = 3 - 0 \times (-2) = 3$, and the line is $y = 3$.

::: example ex:tpt-same-point (A non-example)
The "two points" $(2, 5)$ and $(2, 5)$ are one point. The method breaks down: the run and the rise are both 0, and $\frac{0}{0}$ is not a number. And there is no single line: every line through $(2, 5)$ passes through both "points". To fix a line we need two different points.
:::

::: pitfall pit:tpt-order (Mixed order in the slope)
Lan computes the slope through $(1, 2)$ and $(3, 8)$ as $\frac{8 - 2}{1 - 3} = -3$. She took the rise from the first point to the second, but the run from the second point to the first. The sign of the answer is wrong. Take both differences in the same order: $\frac{8 - 2}{3 - 1}$, or $\frac{2 - 8}{1 - 3}$. Both give 3. A look at the picture helps too: the line goes up to the right, so its slope must be positive.
:::

::: check chk:tpt-two-points
1. Write the equation of the line through $(2, 3)$ and $(5, 9)$.
2. Write the equation of the line through $(-1, 4)$ and $(3, -2)$.
3. Write the equations of the line through $(-5, 2)$ and $(-5, 7)$, and of the line through $(-5, 2)$ and $(1, 2)$.
4. Bao finds the line through $(0, 1)$ and $(4, 3)$, and Thu finds the line through $(2, 2)$ and $(6, 4)$. Thu says they found the same line. Is she right?
:::
