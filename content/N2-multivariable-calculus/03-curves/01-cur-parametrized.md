---
title: Parametrized curves
---

::: definition def:parametrized-curve (Parametrized curve)
A **parametrized curve** in $\mathbb{R}^n$ is a continuous map $\boldsymbol{\gamma} \colon I \to \mathbb{R}^n$ on an interval $I$ of $\mathbb{R}$. Its coordinates are the functions $\gamma_1, \dots, \gamma_n \colon I \to \mathbb{R}$ with $\boldsymbol{\gamma}(t) = (\gamma_1(t), \dots, \gamma_n(t))$. The set $\boldsymbol{\gamma}(I)$ is the [trace]{.idx} of the curve.
:::

::: lean def:parametrized-curve
:::

When $I = [0, 1]$ a parametrized curve is a path in the sense of @def:path-connected. We say curve for short. The variable $t$ is the parameter; in many examples it is the time.

A curve is more than its trace. The curves $(\cos t, \sin t)$ and $(\cos 2t, \sin 2t)$ for $0 \le t \le 2\pi$ have the same trace, the unit circle, but the second goes around twice and twice as fast. The curve $(\cos t, -\sin t)$ goes around in the other direction.

## Velocity

By @prop:coordinatewise-convergence, a limit of points of $\mathbb{R}^n$ is taken coordinate by coordinate. So the derivative of a curve is the derivative of N1 (@def:derivative) in each coordinate.

::: definition def:cur-velocity (Velocity)
The curve $\boldsymbol{\gamma}$ is differentiable at $t \in I$ if each coordinate $\gamma_i$ is differentiable at $t$. Then the **velocity** of $\boldsymbol{\gamma}$ at $t$ is the vector
$$ \boldsymbol{\gamma}'(t) = \lim_{h \to 0} \frac{\boldsymbol{\gamma}(t + h) - \boldsymbol{\gamma}(t)}{h} = \big( \gamma_1'(t), \dots, \gamma_n'(t) \big) , $$
and its norm $\lVert \boldsymbol{\gamma}'(t) \rVert$ is the speed. The curve is of class $C^k$ if each coordinate is of class $C^k$ (@def:class-ck).
:::

::: lean def:cur-velocity
:::

The quotient $(\boldsymbol{\gamma}(t + h) - \boldsymbol{\gamma}(t))/h$ is the vector of a chord divided by the time between its ends. So the velocity points along the curve, in the direction of motion, and its length is the rate at which the point moves. The rules of N1 hold coordinate by coordinate: $(\boldsymbol{\gamma} + \boldsymbol{\delta})' = \boldsymbol{\gamma}' + \boldsymbol{\delta}'$, $(c\boldsymbol{\gamma})' = c\boldsymbol{\gamma}'$, and the chain rule $(\boldsymbol{\gamma} \circ \varphi)'(u) = \varphi'(u) \, \boldsymbol{\gamma}'(\varphi(u))$ for a differentiable real function $\varphi$. The product rule holds for the dot product and the cross product:
$$ (\boldsymbol{\gamma} \cdot \boldsymbol{\delta})' = \boldsymbol{\gamma}' \cdot \boldsymbol{\delta} + \boldsymbol{\gamma} \cdot \boldsymbol{\delta}' , \qquad (\boldsymbol{\gamma} \times \boldsymbol{\delta})' = \boldsymbol{\gamma}' \times \boldsymbol{\delta} + \boldsymbol{\gamma} \times \boldsymbol{\delta}' . $$ {#eq:cur-product-rules}
Each coordinate of the two products is a sum of products of coordinates, and the product rule of N1 (@thm:derivative-rules) applies to each term.

A first use: if $\lVert \boldsymbol{\gamma}(t) \rVert$ is constant, then $\boldsymbol{\gamma} \cdot \boldsymbol{\gamma}$ is constant, so $2\boldsymbol{\gamma} \cdot \boldsymbol{\gamma}' = 0$. A point that moves on a sphere around the origin has a velocity orthogonal to its position.

::: example ex:cur-examples (Lines, circles and helices)
1. The line $\boldsymbol{\gamma}(t) = \mathbf{a} + t\mathbf{v}$ has the constant velocity $\mathbf{v}$.
2. The circle $\boldsymbol{\gamma}(t) = (r\cos t, r\sin t)$ has the velocity $(-r\sin t, r\cos t)$ and the constant speed $r$. The velocity is orthogonal to the position, as on each sphere.
3. The helix $\boldsymbol{\gamma}(t) = (r\cos t, r\sin t, ct)$ winds around the $z$-axis and climbs the height $2\pi c$ in each turn. Its velocity is $(-r\sin t, r\cos t, c)$ and its speed is $\sqrt{r^2 + c^2}$.
4. The graph of a differentiable function $f \colon I \to \mathbb{R}$ is the trace of $\boldsymbol{\gamma}(t) = (t, f(t))$, with velocity $(1, f'(t))$.
:::

::: definition def:regular-curve (Regular curve)
A curve $\boldsymbol{\gamma} \colon I \to \mathbb{R}^n$ of class $C^1$ is **regular** if $\boldsymbol{\gamma}'(t) \ne \mathbf{0}$ for each $t \in I$. Then the tangent line of $\boldsymbol{\gamma}$ at $t$ is the line $\{\boldsymbol{\gamma}(t) + u\boldsymbol{\gamma}'(t) : u \in \mathbb{R}\}$, and $\mathbf{T}(t) = \boldsymbol{\gamma}'(t) / \lVert \boldsymbol{\gamma}'(t) \rVert$ is the [unit tangent]{.idx} vector.
:::

::: lean def:regular-curve
:::

For the graph of a function the tangent line is the tangent line of N1 (@def:tangent-line), since its direction $(1, f'(t))$ has the slope $f'(t)$. Graphs, lines, circles and helices are regular curves. A curve whose velocity is $\mathbf{0}$ at some time can stop there and turn.

::: example ex:cur-cycloid (The cycloid)
A wheel of radius 1 rolls along the $x$-axis without slipping. A point on its rim starts at the origin. When the wheel has turned by the angle $t$, its centre is at $(t, 1)$, and the point is at
$$ \boldsymbol{\gamma}(t) = (t - \sin t, \ 1 - \cos t) . $$ {#eq:cur-cycloid}
This curve is the [cycloid]{.idx}, drawn in @fig:cur-cycloid. Its velocity is $(1 - \cos t, \sin t)$, and its speed is
$$ \lVert \boldsymbol{\gamma}'(t) \rVert = \sqrt{2 - 2\cos t} = 2 \left| \sin \tfrac{t}{2} \right| , $$
by $1 - \cos t = 2\sin^2(t/2)$. The speed is 0 at $t = 0, 2\pi, 4\pi, \dots$, when the point touches the ground. There the trace has a cusp, a sharp point, and the cycloid is not regular. The speed is largest, 2, at the top, where the point moves forward at twice the speed of the centre.
:::

::: figure fig:cur-cycloid {fig=n2-cycloid width=0.9}
The cycloid @eq:cur-cycloid for $0 \le t \le 4\pi$: two arches with cusps on the $x$-axis. The wheel is drawn at $t = 2.2$ with its centre $(2.2, 1)$, the point $\boldsymbol{\gamma}(2.2)$ on its rim, and the velocity at that point.
:::

::: pitfall pit:cur-smooth-corner (A smooth curve can have a corner)
The curve $\boldsymbol{\gamma}(t) = (t^2, t^3)$ is a polynomial in each coordinate, so it is of class $C^k$ for each $k$. Its trace is the set $y^2 = x^3$, which has a cusp at the origin. There is no contradiction: the velocity $(2t, 3t^2)$ is $\mathbf{0}$ at $t = 0$, so the curve is not regular. A regular curve has a tangent line at each point, and @exr:cur-regular-graph shows that near each time its trace is the graph of a $C^1$ function of one of the coordinates.
:::

::: check chk:cur-parametrized
1. Find the velocity and the speed of $\boldsymbol{\gamma}(t) = (e^t \cos t, e^t \sin t)$. Is the curve regular?
2. Find the tangent line of the helix $(\cos t, \sin t, t)$ at $t = \pi/2$.
:::
