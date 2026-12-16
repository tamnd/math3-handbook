---
title: "From parametric equations to one equation"
---

Parametric equations say where the point is at each time. Often we also want the path as a curve of the familiar kind, given by one equation in $x$ and $y$. To find it, we remove $t$.

::: definition def:pmc-eliminate (Eliminating the parameter)
**Eliminating the parameter** of a parametric curve $x = f(t)$, $y = g(t)$ means finding an equation in $x$ and $y$, without $t$, that every point of the curve satisfies.
:::

There are two common ways. If one of the equations can be solved for $t$, substitute it into the other. If $t$ appears inside a sine and a cosine, use an identity such as $\cos^2 t + \sin^2 t = 1$.

## Solving for the parameter

::: example ex:pmc-line (A line)
For $x = 1 + 2t$, $y = 3 - t$, the second equation gives $t = 3 - y$. Then $x = 1 + 2(3 - y) = 7 - 2y$, that is,
$$ x + 2y = 7. $$
This is the line of @sec:pmc-motion. Every point of the line is reached, since every real $y$ comes from $t = 3 - y$.
:::

::: example ex:pmc-sideways (A parabola on its side)
For $x = t^2$, $y = 2t$, the second equation gives $t = \frac{y}{2}$, so
$$ x = \frac{y^2}{4}, \qquad\text{or}\qquad y^2 = 4x. $$
This is a parabola that opens to the right, with its vertex at the origin. It is not the graph of a function of $x$, but it is the graph of a function of $y$. Every point of it is reached, since every real $y$ is $2t$ for $t = \frac{y}{2}$.
:::

## Using an identity

For $x = 3\cos t$, $y = 2\sin t$ we have $\cos t = \frac{x}{3}$ and $\sin t = \frac{y}{2}$. The identity $\cos^2 t + \sin^2 t = 1$ removes $t$ and gives the ellipse $\frac{x^2}{9} + \frac{y^2}{4} = 1$, as in @sec:pmc-motion. In the same way, a shift of the centre gives every circle and every ellipse with horizontal and vertical axes.

::: proposition prop:pmc-standard (Standard parametrizations)
(a) The segment from $P = (p_1, p_2)$ to $Q = (q_1, q_2)$ is the path of
$$ x = (1 - t)p_1 + tq_1, \qquad y = (1 - t)p_2 + tq_2, \qquad 0 \le t \le 1. $$
(b) The circle with the centre $(h, k)$ and the radius $r$ is the path of $x = h + r\cos t$, $y = k + r\sin t$, $0 \le t < 2\pi$.

(c) The ellipse $\frac{(x - h)^2}{a^2} + \frac{(y - k)^2}{b^2} = 1$ is the path of $x = h + a\cos t$, $y = k + b\sin t$, $0 \le t < 2\pi$.
:::

::: proof
(a) In vectors, the point is $(1 - t)\mathbf{p} + t\mathbf{q} = \mathbf{p} + t(\mathbf{q} - \mathbf{p})$. This is the line through $P$ with the direction vector $\mathbf{q} - \mathbf{p}$, and $0 \le t \le 1$ gives the part from $P$ (at $t = 0$) to $Q$ (at $t = 1$).

(c) The point satisfies $\frac{(x - h)^2}{a^2} + \frac{(y - k)^2}{b^2} = \cos^2 t + \sin^2 t = 1$. Conversely, if $(x, y)$ is on the ellipse, then the point $\left(\frac{x - h}{a}, \frac{y - k}{b}\right)$ is on the unit circle, so it is $(\cos t, \sin t)$ for exactly one $t$ with $0 \le t < 2\pi$. Part (b) is part (c) with $a = b = r$.
:::

At $t = \frac{1}{2}$, part (a) gives the midpoint $\left(\frac{p_1 + q_1}{2}, \frac{p_2 + q_2}{2}\right)$, and at $t = \frac{1}{3}$ the point one third of the way from $P$ to $Q$.

The hyperbola needs another identity. Divide $\cos^2 t + \sin^2 t = 1$ by $\cos^2 t$ to get $1 + \tan^2 t = \frac{1}{\cos^2 t}$. So the point
$$ x = \frac{1}{\cos t}, \qquad y = \tan t, \qquad -\frac{\pi}{2} < t < \frac{\pi}{2} $$
satisfies $x^2 - y^2 = 1$. On this interval $\cos t > 0$, so $x \ge 1$, and the point runs along the right branch of the hyperbola of @sec:con-hyperbola, from the bottom to the top. @exr:con-hyperbola-param gave another way to run along the same branch.

## What elimination can lose

::: pitfall pit:pmc-lost (Check the range of $x$ and $y$)
Eliminating $t$ gives an equation that the curve satisfies, but the curve may cover only a part of its path. Take $x = \sin^2 t$, $y = \cos^2 t$. Adding gives $x + y = 1$, a line. But $x = \sin^2 t$ is always between 0 and 1, so the point never leaves the segment from $(0, 1)$ to $(1, 0)$; it moves back and forth along it, as @fig:pmc-lost shows. In the same way $x = t^2$, $y = t^4$ gives $y = x^2$, but $x = t^2 \ge 0$, so only the right half of the parabola is traced. After eliminating, always find the values that $x$ and $y$ can take.
:::

::: figure fig:pmc-lost {fig=s24-pmc-lost width=0.85}
Two curves that trace only a part of the curve found by eliminating $t$ (dashed). (a) $x = \sin^2 t$, $y = \cos^2 t$ stays on the segment of $x + y = 1$ between the axes. (b) $x = t^2$, $y = t^4$ traces only the right half of $y = x^2$.
:::

Here is one more example, which we meet again in @sec:pmc-lissajous.

::: example ex:pmc-double (A parabola from a double angle)
Eliminate $t$ from $x = \cos t$, $y = \cos 2t$. The double-angle formula $\cos 2t = 2\cos^2 t - 1$ gives
$$ y = 2x^2 - 1. $$
Since $x = \cos t$ lies between $-1$ and 1, the curve traces only the arc of this parabola with $-1 \le x \le 1$. It runs from $(1, 1)$ down to the vertex $(0, -1)$ and up to $(-1, 1)$ as $t$ runs from 0 to $\pi$. Then it goes back the same way.
:::

::: check chk:pmc-eliminate
1. Eliminate $t$ from $x = 2t + 1$, $y = 4t - 3$.
2. Eliminate $t$ from $x = \sqrt{t}$, $y = t + 1$, and say which part of the curve is traced.
3. Which curve is $x = 2 + 3\cos t$, $y = -1 + 3\sin t$?
4. Write parametric equations for the segment from $(1, 2)$ to $(4, 8)$. Which point is one third of the way along?
:::
