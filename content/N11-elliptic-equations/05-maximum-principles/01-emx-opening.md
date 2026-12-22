---
title: When the largest value is on the boundary
---

## A second derivative at a maximum

Let $u$ be of class $C^2$ on an open set, and let it have a local maximum at the point $x_0$. Then $\nabla u(x_0) = 0$, and every second derivative $\partial_{ii} u(x_0)$ is at most $0$. So $-\Delta u(x_0) \ge 0$. If $-\Delta u < 0$ in all of $U$, no such point exists. This is the whole idea of the chapter. The drift term does not disturb it, because $b \cdot \nabla u = 0$ at the point $x_0$. The term $cu$ does.

At an interior maximum with the value $u(x_0) = M$ we have
$$ -\Delta u(x_0) + b \cdot \nabla u(x_0) + c \, u(x_0) \ge c M . $$ {#eq:emx-at-maximum}
If $c \ge 0$ and $M \ge 0$, the right side is not negative. So an operator with $c \ge 0$ can have no positive interior maximum where $Lu < 0$. If $c < 0$, we learn nothing.

::: example ex:emx-sine (Heat that makes heat)
On $U = (0, \pi)$ let $-u'' - u = 0$. The function $u = \sin x$ is a solution, with $u = 0$ at both ends and the maximum $1$ in the middle. So with $c = -1$ the boundary values do not bound the solution. They do not even determine it: all functions $s \sin x$ with $s \in \mathbb{R}$ have the boundary value $0$.

For $c = +1$ the solutions of $-u'' + u = 0$ are sums of $e^x$ and $e^{-x}$. Such a function with $u'(x_0) = 0$ and $u(x_0) = M > 0$ is $M \cosh(x - x_0)$, and $x_0$ is its minimum.
:::

What do the signs mean? The temperature in a steady state satisfies $-\Delta u + cu = f$. With $c > 0$ the body loses heat to the outside in proportion to $u$: a thin plate in cold air. With $c < 0$ it produces heat in proportion to $u$: a compost heap, or a chemical reaction that runs faster when it is warm. Then the diffusion to the walls must carry the heat away. In a thin body it can, and in a thick body it cannot. For $-u'' - \mu u$ on $(0, 1)$ the limit is $\mu = \pi^2$ (@ex:emx-threshold), and this explains @fig:emx-opening.

## Three questions

The Laplacian had more tools than this argument. N9 used means over spheres for the strong principle, and a general operator has no such means. We need new comparison functions. The questions of the chapter are these.

1. Which operators have a maximum principle, and for which functions? @sec:emx-weak and @sec:emx-strong treat $c \ge 0$ and functions of class $C^2$, @sec:emx-negative treats $c < 0$, and @sec:emx-weak-solutions treats functions in $H^1(U)$.
2. What does the principle say about functions built from $u$, such as $|\nabla u|^2$ or the difference of $u$ and its mirror image? These are @sec:emx-bernstein and @sec:emx-moving-planes.
3. Can it give existence? In N9 Perron's method did this for harmonic functions. @sec:emx-iteration does it for nonlinear equations, and @sec:emx-computing on a computer.

::: check chk:emx-opening
1. Let $u$ be of class $C^2$ with a local minimum at $x_0 \in U$. What does @eq:emx-at-maximum become?
2. Let $-u'' + 5u' = -1$ on $(0, 1)$. Can $u$ have an interior maximum?
3. Find a solution of $-\Delta u - 2u = 0$ in the square $(0, \pi)^2$ that is $0$ on the boundary and positive inside.
:::
