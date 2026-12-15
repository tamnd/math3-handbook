---
title: Why partial derivatives are not enough
---

In N1 a function with a derivative at a point is continuous there (@thm:differentiable-continuous), and its graph has a tangent line there. We would like the same from a derivative in $\mathbb{R}^n$. The partial derivatives fail this test.

::: example ex:tot-bad-function (Partial derivatives without continuity)
Let
$$ f(x, y) = \frac{xy}{x^2 + y^2} \quad \text{for } (x, y) \ne (0, 0) , \qquad f(0, 0) = 0 . $$ {#eq:tot-bad-function}
On both axes $f$ is zero, so the difference quotients of @eq:tot-partial at the origin are all zero. Thus $f_x(0, 0) = f_y(0, 0) = 0$.

Now write a point other than the origin as $(r\cos\theta, r\sin\theta)$ with $r > 0$. Then
$$ f(r\cos\theta, r\sin\theta) = \cos\theta \sin\theta = \tfrac{1}{2}\sin 2\theta . $$
So $f$ is constant on each ray from the origin, and its value depends on the angle of the ray. On the line $y = x$ it is $1/2$, so $f(t, t) \to 1/2 \ne f(0, 0)$ as $t \to 0$, and $f$ is not continuous at the origin. @fig:tot-bad-function shows the graph.

For a unit vector $\mathbf{u} = (\cos\theta, \sin\theta)$ and $t \ne 0$, the difference quotient is $f(t\mathbf{u})/t = \sin(2\theta)/(2t)$. It has no limit when $\sin 2\theta \ne 0$. So $f$ has a directional derivative at the origin only along the axes.
:::

::: figure fig:tot-bad-function {fig=n2-bad-function width=0.75}
The graph of $f(x, y) = xy/(x^2 + y^2)$ over the disc of radius 1, drawn by segments over 32 rays from the origin and by its curve over the unit circle. Over each ray from the origin the graph is a horizontal segment at the height $\tfrac{1}{2}\sin 2\theta$. The heights run from $-1/2$ to $1/2$, so near the origin $f$ takes all values in $[-1/2, 1/2]$. Along the axes the height is 0, which gives the partial derivatives 0.
:::

The partial derivatives look at $f$ only along two lines through the origin. Off these lines $f$ can do anything. So it is natural to ask for the directional derivatives along all lines. The next example shows that this is still not enough.

::: example ex:tot-all-directions (All directional derivatives without continuity)
Let
$$ g(x, y) = \frac{x^2 y}{x^4 + y^2} \quad \text{for } (x, y) \ne (0, 0) , \qquad g(0, 0) = 0 . $$ {#eq:tot-all-directions}
Let $\mathbf{u} = (u_1, u_2)$ be a vector. If $u_2 = 0$, then $g(t\mathbf{u}) = 0$ for each $t$, so $D_{\mathbf{u}} g(0, 0) = 0$. If $u_2 \ne 0$, then for $t \ne 0$
$$ \frac{g(t\mathbf{u}) - g(0, 0)}{t} = \frac{t^3 u_1^2 u_2}{t \, (t^4 u_1^4 + t^2 u_2^2)} = \frac{u_1^2 u_2}{t^2 u_1^4 + u_2^2} \to \frac{u_1^2}{u_2} \quad (t \to 0) . $$
So $g$ has a directional derivative at the origin along each vector. On each line through the origin, $g$ is a differentiable function of one variable.

But on the parabola $y = x^2$ with $x \ne 0$ we get $g(x, x^2) = x^4/(2x^4) = 1/2$. The parabola passes through the origin, so $g$ is not continuous there. The parabola meets each line through the origin at the origin and at most one more point, so no line notices the jump.
:::

The map $\mathbf{u} \mapsto D_{\mathbf{u}} g(0, 0)$ also has a defect. It is $u_1^2/u_2$ for $u_2 \ne 0$, and this is not a linear function of $\mathbf{u}$. For example, $D_{(1, 1)} g = 1$ and $D_{(0, 1)} g = 0$, while $D_{(1, 2)} g = 1/2$. In @sec:tot-derivative we see that a good derivative gives a linear function of the direction.

::: pitfall pit:tot-partials-not-enough (Partial derivatives do not give continuity)
Do not conclude from the existence of the partial derivatives at $\mathbf{a}$ that $f$ is continuous at $\mathbf{a}$. Do not conclude either that $f(\mathbf{a} + \mathbf{h}) \approx f(\mathbf{a}) + \sum_i \partial_i f(\mathbf{a}) h_i$ for small $\mathbf{h}$. For the function $f$ of @ex:tot-bad-function the right side is 0 for each $\mathbf{h}$, while $f(t, t) = 1/2$ for each $t \ne 0$.
:::

What is missing? Each directional derivative gives an approximation along one line, and the quality of the approximation can be worse on each new line. We need one approximation that is good for all small $\mathbf{h}$ at once, whatever their direction. This is the total derivative of the next section.

::: check chk:tot-not-enough
For the function $g$ of @ex:tot-all-directions, compute $D_{\mathbf{u}} g(0, 0)$ for $\mathbf{u} = (1, -1)$ and for $\mathbf{u} = (2, 1)$. Is $g$ continuous on the line $y = 0$?
:::
