---
title: Vector fields and flow lines
---

A weather map shows the wind with small arrows. At each place the arrow points where the wind blows, and its length shows the speed. The map is a function that gives a vector at each point of a region. Forces of gravity, the flow of water in a pipe and the gradient of a temperature are functions of the same kind.

## Vector fields

::: definition def:vector-field (Vector field)
Let $U$ be an open set of $\mathbb{R}^n$. A **vector field** on $U$ is a map $\mathbf{F} \colon U \to \mathbb{R}^n$. It is continuous, or of class $C^1$, if the map $\mathbf{F}$ is continuous, or of class $C^1$.
:::

::: lean def:vector-field
:::

We draw a vector field by its arrows: at a point $\mathbf{p}$ we draw the vector $\mathbf{F}(\mathbf{p})$ with its tail at $\mathbf{p}$. The arrows of a real field are often too long for the picture, so we draw $c \, \mathbf{F}(\mathbf{p})$ with one fixed factor $c > 0$ for the whole picture. In the plane we write $\mathbf{F} = (P, Q)$, with two functions $P, Q \colon U \to \mathbb{R}$, and in space $\mathbf{F} = (P, Q, R)$.

A vector field and a map $U \to \mathbb{R}^n$ are the same thing. The words show how we think of the map: a map sends a point to a point, and a vector field attaches an arrow to each point.

::: example ex:li-gallery (Four fields of the plane)
@fig:li-gallery shows four fields on $\mathbb{R}^2$.

1. The constant field $\mathbf{F} = (1, \frac12)$ has the same arrow at each point, as a steady wind.
2. The radial field $\mathbf{F}(x, y) = (x, y)$ points away from the origin, and its length is the distance to the origin.
3. The rotation field $\mathbf{F}(x, y) = (-y, x)$ is orthogonal to the radial field, since $(-y, x) \cdot (x, y) = 0$, and has the same length. Its arrows turn counterclockwise around the origin, as the velocity of the points of a turning wheel.
4. The field $\mathbf{F}(x, y) = (x, -y)$ pushes out along the $x$-axis and in along the $y$-axis. It is the gradient of $f(x, y) = \frac12 (x^2 - y^2)$.
:::

::: figure fig:li-gallery {fig=n2-vector-field-gallery width=1}
Four vector fields of the plane, each drawn as the arrows $0.18 \, \mathbf{F}(\mathbf{p})$ on a grid of points $\mathbf{p}$. (a) A constant field. (b) The radial field $(x, y)$. (c) The rotation field $(-y, x)$. (d) The field $(x, -y)$. At the origin the fields (b), (c) and (d) are 0, shown by a dot.
:::

The gradient of a differentiable function $f \colon U \to \mathbb{R}$ is a vector field $\nabla f$ on $U$. By @thm:gradient-steepest its arrows point in the direction in which $f$ grows fastest, and by @prop:chain-gradient-level-set they are orthogonal to the level sets of $f$. Gradient fields are the main subject of @sec:li-gradient and @sec:li-conservative.

::: example ex:li-gravity (The field of gravity)
A mass $M$ at the origin of space pulls a mass $m$ at the point $\mathbf{x} \ne \mathbf{0}$ with the force
$$ \mathbf{F}(\mathbf{x}) = -\frac{G M m}{\lVert \mathbf{x} \rVert^3} \, \mathbf{x} , $$ {#eq:li-gravity}
where $G$ is the constant of gravitation. This is a vector field on the open set $\mathbb{R}^3 \setminus \{ \mathbf{0} \}$ of class $C^1$. Its arrows point to the origin, and their length $GMm / \lVert \mathbf{x} \rVert^2$ falls with the square of the distance. A field of the form $\mathbf{F}(\mathbf{x}) = g(\lVert \mathbf{x} \rVert) \, \mathbf{x} / \lVert \mathbf{x} \rVert$ is a central field. Here $g(r) = -GMm/r^2$.
:::

Not every rule that gives vectors is a vector field in the sense of @def:vector-field. The unit tangent of the unit circle gives a vector at each point of the circle, but the circle is not an open set, and the rule says nothing at the other points of the plane. The rotation field extends it: on the circle, $(-y, x)$ is the unit tangent.

## Flow lines

Drop a small cork into the river. It moves with the current, so at each time its velocity is the vector of the field at its position.

::: definition def:flow-line (Flow line)
Let $\mathbf{F}$ be a vector field on $U$. A **flow line** of $\mathbf{F}$ is a curve $\boldsymbol{\gamma} \colon I \to U$ of class $C^1$ on an open interval $I$ with
$$ \boldsymbol{\gamma}'(t) = \mathbf{F}(\boldsymbol{\gamma}(t)) \quad \text{for all } t \in I . $$ {#eq:li-flow-line}
Flow lines are also called integral curves.
:::

So a flow line is a solution of a system of differential equations. In the plane, with $\boldsymbol{\gamma} = (x, y)$, the system is $x' = P(x, y)$, $y' = Q(x, y)$.

::: example ex:li-flow-rotation (Flow lines of the rotation field)
For $\mathbf{F} = (-y, x)$ the system is $x' = -y$, $y' = x$. The curve $\boldsymbol{\gamma}(t) = (r\cos(t + t_0), \, r\sin(t + t_0))$ solves it, because $x' = -r\sin(t + t_0) = -y$ and $y' = r\cos(t + t_0) = x$. So the flow lines are the circles about the origin, run counterclockwise with the angular speed 1, as in @fig:li-flow-lines (a). For $r = 0$ the flow line stays at the origin, where the field is 0.
:::

::: example ex:li-flow-saddle (Flow lines of a saddle field)
For $\mathbf{F} = (x, -y)$ the system is $x' = x$, $y' = -y$, with the solutions $x(t) = x_0 e^t$ and $y(t) = y_0 e^{-t}$. The product $x(t) \, y(t) = x_0 y_0$ is constant, so each flow line runs along a branch of a hyperbola $xy = c$, or along a half axis when $c = 0$. Points come in along the $y$-axis and go out along the $x$-axis (@fig:li-flow-lines (b)).
:::

::: figure fig:li-flow-lines {fig=n2-flow-lines width=1}
Flow lines of two fields, with the arrows of the field in grey. (a) For the rotation field the flow lines are circles, run counterclockwise. (b) For the field $(x, -y)$ they are parts of the hyperbolas $xy = c$ and the four half axes. The arrow heads show the direction of the motion. At the origin both fields are 0, and the flow line through it stays there.
:::

The flow lines of a gradient field $\nabla f$ are the curves of steepest ascent of $f$. Along such a curve, $(f \circ \boldsymbol{\gamma})'(t) = \nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) = \lVert \nabla f(\boldsymbol{\gamma}(t)) \rVert^2 \ge 0$ by the chain rule, so $f$ grows along the flow line. Rain runs down a hill along the flow lines of $-\nabla h$, where $h$ is the height.

::: remark rem:li-flow-existence (Do flow lines exist?)
For a field of class $C^1$ there is a flow line through each point, and two flow lines through the same point at the same time agree. This is the theorem of Picard and Lindelöf on differential equations, which is outside this chapter. We do not use it: in this chapter flow lines help us to see a field, and in each example we find them by a formula.
:::

::: pitfall pit:li-flow-speed
A flow line has the trace and the speed of the field. The field $2\mathbf{F}$ has the same flow lines as $\mathbf{F}$ as sets, but they are run twice as fast. So a picture of the traces shows the direction of the field, but not its length. In @fig:li-flow-lines the arrows of the field show the length.
:::

::: check chk:li-fields
1. Sketch the field $\mathbf{F}(x, y) = (y, 0)$ and find its flow lines.
2. Show that $\boldsymbol{\gamma}(t) = (e^t, e^{2t})$ is a flow line of $\mathbf{F}(x, y) = (x, 2y)$. On which curve does its trace lie?
3. Three of the four fields of @ex:li-gallery are gradients. Find a function for each of them.
:::
