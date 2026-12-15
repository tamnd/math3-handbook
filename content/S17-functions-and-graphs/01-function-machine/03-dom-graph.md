---
title: "The graph of a function"
---

A table shows a few values of a function. A graph shows all of them at once. In S14, Chapter 1, and in S15, Chapter 9, we drew graphs of lines and of parabolas. Now we define the graph of any function, and we find which curves in the plane are graphs.

## Points of the graph

::: definition def:dom-graph (Graph of a function)
Let $f$ be a function whose domain and codomain are sets of real numbers. The **graph of a function** $f$ is the set of all points $(x, f(x))$ of the coordinate plane, for $x$ in the domain of $f$.
:::

So a point $(a, b)$ lies on the graph of $f$ exactly when two conditions hold: $a$ is in the domain, and $b = f(a)$. The first coordinate is the input, and the second coordinate is the output. We also say that the graph of $f$ is the curve with the equation $y = f(x)$.

::: example ex:dom-on-graph
Let $f(x) = x^2 + 1$. Is the point $(2, 5)$ on the graph? Yes, because $f(2) = 4 + 1 = 5$. Is the point $(-3, 8)$ on the graph? No, because $f(-3) = 10 \ne 8$. Is the point $(5, 2)$ on the graph? No: $f(5) = 26$. The point $(2, 5)$ is on the graph, but with the coordinates in the other order it is not.
:::

A graph of a function with a finite domain is a finite set of points, as in @fig:dom-temperature. When the domain is an interval, the graph is usually a curve. A drawing shows only a part of it, and only with the accuracy of the pencil. The definition, not the drawing, decides which points belong to the graph.

## The vertical line test

Which sets of points are graphs of functions? Look at a vertical line $x = a$. Its points have the first coordinate $a$. A point of the graph of $f$ with the first coordinate $a$ must be the point $(a, f(a))$. There is only one such point, and only when $a$ is in the domain.

::: theorem thm:dom-vertical-line (The vertical line test)
Let $G$ be a set of points of the coordinate plane. Then $G$ is the graph of a function exactly when every vertical line meets $G$ in at most one point. In that case the domain of the function is the set of the numbers $a$ for which the line $x = a$ meets $G$.
:::

This condition is the **vertical line test**.

::: proof
First let $G$ be the graph of a function $f$ with the domain $A$. Take a vertical line $x = a$. If the line meets $G$ at a point $(a, b)$, then $a$ is in $A$ and $b = f(a)$, by the definition of the graph. So every common point of the line and $G$ is the point $(a, f(a))$. There is at most one such point.

Now let every vertical line meet $G$ in at most one point. Let $A$ be the set of the numbers $a$ for which the line $x = a$ meets $G$. For $a$ in $A$, the line $x = a$ meets $G$ in exactly one point $(a, b)$. Define $f(a) = b$. This gives each element of $A$ exactly one output, so $f$ is a function with the domain $A$. Its graph is the set of the points $(a, f(a))$, and these are all the points of $G$. So $G$ is the graph of $f$.
:::

::: example ex:dom-circle
The circle $x^2 + y^2 = 25$ fails the test (@fig:dom-vlt, panel (b)). The line $x = 3$ meets it at $(3, 4)$ and at $(3, -4)$, because $9 + 16 = 25$. So the circle is not the graph of a function: the input 3 would need two outputs.

The upper half of the circle passes the test. On it $y \ge 0$, so $y = \sqrt{25 - x^2}$. For each $a$ with $-5 \le a \le 5$, the line $x = a$ meets the upper half in exactly one point, and for other $a$ in no point. So the upper half is the graph of the function $x \mapsto \sqrt{25 - x^2}$ with the domain of the numbers from $-5$ to $5$.
:::

::: figure fig:dom-vlt {fig=s17-dom-vlt width=1}
The vertical line test. (a) The parabola $y = x^2 - 2$ meets each vertical line once: it is a graph. (b) The line $x = 3$ meets the circle $x^2 + y^2 = 25$ twice: it is not a graph. (c) The line $x = 4$ meets the curve $x = y^2$ at $(4, 2)$ and $(4, -2)$: it is not a graph.
:::

::: pitfall pit:dom-horizontal-test (The wrong direction)
The test uses vertical lines, not horizontal ones. The parabola $y = x^2$ meets the horizontal line $y = 4$ twice, at $x = 2$ and $x = -2$, and it is still the graph of a function. A horizontal line that meets a graph twice shows two inputs with one output, and this is allowed. Chapter 6 uses horizontal lines for another question.
:::

## Reading a graph

A graph answers questions about the function without a formula.

1. The value $f(a)$: go from $a$ on the $x$-axis vertically to the graph, then horizontally to the $y$-axis.
2. The domain: the set of the points of the $x$-axis that lie under or over the graph. It is the shadow of the graph on the $x$-axis.
3. The range: the shadow of the graph on the $y$-axis.
4. The solutions of $f(x) = c$: the first coordinates of the points where the horizontal line $y = c$ meets the graph.

A reading from a drawing is approximate. The formula then gives the exact answer.

::: example ex:dom-read
Let $f(x) = \frac12 (x + 1)(x - 1)(x - 3)$ for all real $x$ (@fig:dom-read). The graph meets the $x$-axis at $-1$, $1$ and $3$, so these are the solutions of $f(x) = 0$. The graph meets the $y$-axis at $f(0) = \frac12 \cdot 1 \cdot (-1) \cdot (-3) = \frac32$.

Which inputs give the value $\frac32$? The horizontal line $y = \frac32$ meets the graph three times, at about $x = -0.3$, $x = 0$ and $x = 3.3$. Now the algebra. Expand: $f(x) = \frac12 (x^3 - 3x^2 - x + 3)$. The equation $f(x) = \frac32$ becomes $x^3 - 3x^2 - x + 3 = 3$, that is, $x(x^2 - 3x - 1) = 0$. So $x = 0$ or $x^2 - 3x - 1 = 0$. The quadratic formula gives
$$ x = \frac{3 + \sqrt{13}}{2} \approx 3.30, \qquad x = \frac{3 - \sqrt{13}}{2} \approx -0.30. $$
The reading from the graph was good to one decimal place.
:::

::: figure fig:dom-read {fig=s17-dom-read width=0.8}
The graph of $f(x) = \frac12 (x + 1)(x - 1)(x - 3)$ and the horizontal line $y = \frac32$. The line meets the graph at $x = 0$ and at $x = \frac{3 \pm \sqrt{13}}{2}$, about $-0.30$ and $3.30$.
:::

::: example ex:dom-two-graphs
Where is $x^2 - 2x$ larger than $x + 4$? Draw the graphs of $f(x) = x^2 - 2x$ and $g(x) = x + 4$. The graphs meet where $x^2 - 2x = x + 4$, that is, $x^2 - 3x - 4 = (x - 4)(x + 1) = 0$, at $x = -1$ and $x = 4$. The parabola lies above the line to the left of $-1$ and to the right of $4$. So $f(x) > g(x)$ exactly for $x < -1$ and for $x > 4$. Chapter 12 proves such answers with a sign chart.
:::

::: check chk:dom-graph
1. Let $f(x) = 2x^2 - 3$. Which of the points $(1, -1)$, $(-2, 5)$, $(0, 3)$ and $(-1, -1)$ lie on its graph?
2. Is the line $x = 2$ the graph of a function? Is the line $y = 2$?
3. Is the curve $y^2 = x + 1$ the graph of a function? Is its lower half $y = -\sqrt{x + 1}$?
4. In @ex:dom-read, how many solutions does $f(x) = 5$ have? Use the graph.
:::
