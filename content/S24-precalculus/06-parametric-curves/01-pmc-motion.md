---
title: "Points that move"
---

A ship on a chart, a ball in the air and a reflector on a wheel are points that move. At each moment the point has two coordinates, and each coordinate is a number that changes with time. So the motion is described by two functions of time, one for $x$ and one for $y$. This is the idea of the whole chapter.

## The definition

::: definition def:pmc-curve (Parametric curve)
Let $I$ be an interval, and let $f$ and $g$ be functions defined on $I$. The **parametric curve** given by
$$ x = f(t), \qquad y = g(t), \qquad t \in I, $$
assigns to each number $t$ of $I$ the point $P(t) = \big(f(t), g(t)\big)$. The variable $t$ is the parameter, and the two equations are parametric equations of the curve. The set of all the points $P(t)$ is the path of the curve.
:::

We often think of $t$ as time, and of $P(t)$ as the position of a moving point at the time $t$. Then the path is the trace that the point leaves behind, as on the photograph of the reflector. As $t$ increases, the point moves along the path in a definite direction, which we mark with arrows.

You met the first example in S23. The line through the point $A$ with the direction vector $\mathbf{d}$ is the set of points $\mathbf{r} = \mathbf{a} + t\mathbf{d}$, by @def:line-vector-equation. With $A = (1, 3)$ and $\mathbf{d} = (2, -1)$ the parametric equations are
$$ x = 1 + 2t, \qquad y = 3 - t. $$
At $t = 0$ the point is at $A$, and each unit of time moves it by the vector $(2, -1)$.

The second example is the unit circle. By @prop:uci-point, the point at the angle $t$ on the unit circle is $(\cos t, \sin t)$. So
$$ x = \cos t, \qquad y = \sin t, \qquad 0 \le t < 2\pi $$
runs once around the unit circle, counterclockwise, starting at $(1, 0)$. Here $t$ is both a time and an angle, measured in radians. The circle of radius $r$ about the origin is $x = r\cos t$, $y = r\sin t$.

Stretching the circle gives an ellipse. The point $x = 3\cos t$, $y = 2\sin t$ satisfies
$$ \frac{x^2}{9} + \frac{y^2}{4} = \cos^2 t + \sin^2 t = 1, $$
so it lies on the ellipse with the semi-axes 3 and 2 of @sec:con-ellipse. @fig:pmc-circle-ellipse compares the two curves. Each point of the ellipse lies straight above or below a point of the circle of radius 3, at two thirds of its height.

::: figure fig:pmc-circle-ellipse {fig=s24-pmc-circle-ellipse width=0.9}
(a) The unit circle $x = \cos t$, $y = \sin t$, with the points for $t = 0, \frac{\pi}{6}, \frac{2\pi}{6}, \dots$; the arrow shows the direction. (b) The ellipse $x = 3\cos t$, $y = 2\sin t$. Each of its points lies on a dashed vertical segment to the point $(3\cos t, 3\sin t)$ of the dashed circle of radius 3.
:::

Every graph is a parametric curve as well. The graph of $y = h(x)$ is the curve $x = t$, $y = h(t)$: the point moves to the right at a steady speed, and its height is given by $h$. So parametric curves include all the graphs of the earlier chapters, and many more.

## Plotting from a table

To draw a parametric curve without a computer, make a table of $t$, $x$ and $y$, plot the points, and join them in the order of $t$.

::: example ex:pmc-table (A curve that crosses itself)
Plot $x = t^2$, $y = t^3 - 3t$ for $-2 \le t \le 2$. The table is
$$ \begin{array}{c|ccccc} t & -2 & -1 & 0 & 1 & 2 \\ \hline x & 4 & 1 & 0 & 1 & 4 \\ y & -2 & 2 & 0 & -2 & 2 \end{array} $$
The point starts at $(4, -2)$, moves up and to the left through $(1, 2)$ to the origin, then down through $(1, -2)$, and up again to $(4, 2)$. @fig:pmc-plot shows the result. Replacing $t$ by $-t$ keeps $x$ and changes the sign of $y$, so the path is symmetric in the $x$-axis.

The path crosses itself on the $x$-axis. There $y = t^3 - 3t = t(t^2 - 3) = 0$, so $t = 0$ or $t = \pm\sqrt{3}$. Both $t = -\sqrt{3}$ and $t = \sqrt{3}$ give the point $(3, 0)$: the moving point passes there twice, at two different times.
:::

::: figure fig:pmc-plot {fig=s24-pmc-plot width=0.5}
The curve $x = t^2$, $y = t^3 - 3t$ with the points of the table. The arrows show the direction as $t$ increases. The point $(3, 0)$ is passed twice, at $t = -\sqrt{3}$ and at $t = \sqrt{3}$.
:::

The curve of @ex:pmc-table is not the graph of a function of $x$: above $x = 1$ it has two points, $(1, 2)$ and $(1, -2)$. Parametric equations draw such curves with no trouble, because they never ask for $y$ as a function of $x$.

To find when the curve passes a given point, solve both equations. For the point $(1, 2)$, the equation $t^2 = 1$ gives $t = 1$ or $t = -1$. Only $t = -1$ also gives $y = 2$, so the point is passed once, at $t = -1$.

## One path, many curves

Different parametric curves can have the same path. The curves
$$ x = \cos t,\ y = \sin t \qquad\text{and}\qquad x = \cos 2t,\ y = \sin 2t \qquad (0 \le t < 2\pi) $$
both have the unit circle as their path. The first goes around it once, and the second twice as fast, so it goes around twice. The curve $x = \cos t$, $y = -\sin t$ goes around once in the opposite direction, clockwise. And $x = \cos t$, $y = \sin t$ for $0 \le t \le \pi$ covers only the upper half.

::: pitfall pit:pmc-path (A curve is more than its path)
The path is the set of points, and it forgets the time. Two curves with the same path can start at different points, go in different directions, move at different speeds, or go around several times. When a question asks where the point is at a given time, or how fast it moves, the path by itself cannot answer it. Keep the parametric equations.
:::

::: check chk:pmc-motion
1. Plot $x = t - 1$, $y = t^2$ for $t = -2, -1, 0, 1, 2$. Which curve is it?
2. Where is the point of @ex:pmc-table at $t = 3$?
3. For which $t$ does the point of @ex:pmc-table pass $(4, -2)$?
4. Write parametric equations for the circle of radius 2 about the origin, run once clockwise from $(2, 0)$.
:::
