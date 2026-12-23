---
title: Partial and directional derivatives
---

In this chapter $U$ is an open subset of $\mathbb{R}^n$. For each point $\mathbf{a}$ of $U$ there is a ball $B(\mathbf{a}, r)$ inside $U$, so the point $\mathbf{a} + t\mathbf{u}$ lies in $U$ for each vector $\mathbf{u}$ and each small enough $|t|$. This is why we work on open sets: from each point of $U$ we can move a little in each direction and stay in $U$.

## Partial derivatives

Take a function $f$ of two variables and fix the value $b$ of the second one. Then $x \mapsto f(x, b)$ is a function of one variable, and it has a derivative in the sense of N1. This derivative is the rate of change of $f$ when $x$ moves and $y$ stays at $b$.

::: definition def:partial-derivative (Partial derivative)
Let $f \colon U \to \mathbb{R}$, let $\mathbf{a} \in U$ and let $1 \le i \le n$. The **partial derivative** of $f$ with respect to $x_i$ at $\mathbf{a}$ is
$$ \partial_i f(\mathbf{a}) = \lim_{t \to 0} \frac{f(\mathbf{a} + t\mathbf{e}_i) - f(\mathbf{a})}{t} , $$ {#eq:tot-partial}
when the limit exists. We also write $\frac{\partial f}{\partial x_i}(\mathbf{a})$, and for a function of $(x, y)$ we write $f_x$ and $f_y$ for $\partial_1 f$ and $\partial_2 f$.
:::

::: lean def:partial-derivative
:::

Put $\varphi(t) = f(\mathbf{a} + t\mathbf{e}_i)$. This function of one variable moves the $i$-th coordinate and keeps the others fixed, and @eq:tot-partial says that $\partial_i f(\mathbf{a}) = \varphi'(0)$. So all the rules of N1 apply. To compute $\partial f / \partial x$, you treat $y$ and the other variables as constants and take the derivative with respect to $x$.

::: example ex:tot-partial-examples (Computing partial derivatives)
Let $f(x, y) = x^2 y + \sin(xy)$. With $y$ held constant, the derivative with respect to $x$ is
$$ f_x(x, y) = 2xy + y\cos(xy) , \qquad \text{and in the same way} \qquad f_y(x, y) = x^2 + x\cos(xy) . $$
At the point $(1, \pi)$ we get $f_x = 2\pi - \pi = \pi$ and $f_y = 1 - 1 = 0$.

Let $g(x, y, z) = x e^{yz}$. Then $\partial_1 g = e^{yz}$, $\partial_2 g = xz\,e^{yz}$ and $\partial_3 g = xy\,e^{yz}$.
:::

The plane $y = b$ in $\mathbb{R}^3$ cuts the graph $z = f(x, y)$ in the curve $z = f(x, b)$. The number $f_x(a, b)$ is the slope of this curve at $x = a$. In the same way the plane $x = a$ cuts the graph in a curve with the slope $f_y(a, b)$ at $y = b$, as @fig:tot-partial-slices shows.

::: figure fig:tot-partial-slices {fig=n2-partial-slices width=0.8}
The graph of $f(x, y) = 1.8 - x^2/2 - 0.4\,y^2$ over the square $[-1, 1]^2$, cut by the planes $y = 0.5$ and $x = 0.6$. The two cut curves meet at the point above $(0.6, 0.5)$. Their tangent lines there have the slopes $f_x(0.6, 0.5) = -0.6$ and $f_y(0.6, 0.5) = -0.4$.
:::

## Directional derivatives

The coordinate axes are not special. We can move from $\mathbf{a}$ along any vector $\mathbf{u}$ and measure the rate of change of $f$.

::: definition def:directional-derivative (Directional derivative)
Let $f \colon U \to \mathbb{R}$, let $\mathbf{a} \in U$ and let $\mathbf{u} \in \mathbb{R}^n$. The **directional derivative** of $f$ at $\mathbf{a}$ along $\mathbf{u}$ is
$$ D_{\mathbf{u}} f(\mathbf{a}) = \lim_{t \to 0} \frac{f(\mathbf{a} + t\mathbf{u}) - f(\mathbf{a})}{t} , $$ {#eq:tot-directional}
when the limit exists.
:::

::: lean def:directional-derivative
:::

The partial derivatives are the directional derivatives along the standard basis vectors: $\partial_i f(\mathbf{a}) = D_{\mathbf{e}_i} f(\mathbf{a})$. When $\mathbf{u}$ is a unit vector, $D_{\mathbf{u}} f(\mathbf{a})$ is the rate of change of $f$ per unit of distance in the direction $\mathbf{u}$. On the graph of a function of two variables, it is the slope of the curve that the vertical plane through $\mathbf{a}$ in the direction $\mathbf{u}$ cuts from the graph, as in @fig:tot-directional.

::: figure fig:tot-directional {fig=n2-directional width=0.8}
The graph of the function $f$ of @fig:tot-partial-slices, cut by the vertical plane through $\mathbf{a} = (-0.5, -0.4)$ in the direction of the unit vector $\mathbf{u} = (0.8, 0.6)$. The cut curve is $t \mapsto f(\mathbf{a} + t\mathbf{u})$, and its tangent line at $t = 0$ has the slope $D_{\mathbf{u}} f(\mathbf{a}) = 0.592$.
:::

A longer vector gives a faster motion. For a number $c \ne 0$ we substitute $s = ct$ and get
$$ \frac{f(\mathbf{a} + t c\mathbf{u}) - f(\mathbf{a})}{t} = c \, \frac{f(\mathbf{a} + s\mathbf{u}) - f(\mathbf{a})}{s} . $$
So $D_{c\mathbf{u}} f(\mathbf{a}) = c \, D_{\mathbf{u}} f(\mathbf{a})$ when the right side exists, and $D_{\mathbf{0}} f(\mathbf{a}) = 0$. For a rate per unit of distance, divide $\mathbf{u}$ by its norm first.

::: example ex:tot-directional-example (A directional derivative from the definition)
Let $f(x, y) = xy^2$, let $\mathbf{a} = (1, 2)$ and let $\mathbf{u} = (3/5, 4/5)$, a unit vector. Then
$$ \varphi(t) = f(\mathbf{a} + t\mathbf{u}) = \big(1 + \tfrac{3}{5}t\big)\big(2 + \tfrac{4}{5}t\big)^2 , \qquad \varphi'(0) = \tfrac{3}{5} \cdot 4 + 1 \cdot 2 \cdot 2 \cdot \tfrac{4}{5} = \tfrac{28}{5} . $$
So $D_{\mathbf{u}} f(\mathbf{a}) = 28/5$. @sec:tot-gradient gives a faster way to get the same number from $f_x$ and $f_y$.
:::

## Maps with values in $\mathbb{R}^m$

A map $\mathbf{f} \colon U \to \mathbb{R}^m$ has $m$ coordinate functions, $\mathbf{f} = (f_1, \dots, f_m)$. Its partial and directional derivatives are defined by the same limits @eq:tot-partial and @eq:tot-directional, now taken in $\mathbb{R}^m$. A limit in $\mathbb{R}^m$ exists if and only if the limits of the coordinates exist, by @prop:top-sequential-criterion and @prop:coordinatewise-convergence. So
$$ \partial_i \mathbf{f}(\mathbf{a}) = \big(\partial_i f_1(\mathbf{a}), \dots, \partial_i f_m(\mathbf{a})\big) , $$
and the left side exists exactly when each entry on the right side exists. For $n = 1$ this is the velocity of a curve from Chapter 3.

::: check chk:tot-partial
Let $f(x, y) = e^x \cos y$. Compute $f_x$ and $f_y$, and compute $D_{\mathbf{u}} f(0, 0)$ from the definition for the unit vector $\mathbf{u} = (\cos\theta, \sin\theta)$.
:::
