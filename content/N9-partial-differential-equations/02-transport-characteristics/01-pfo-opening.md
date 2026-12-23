---
title: A cloud in the wind
---

The simplest transport equation has a constant velocity $b \in \mathbb{R}^n$:
$$ u_t + b \cdot \nabla u = 0 , \qquad x \in \mathbb{R}^n , \; t > 0 . $$ {#eq:pfo-constant}

::: definition def:pfo-transport (Transport equation)
Let $b$ be a vector field on $\mathbb{R}^n$. The equation $u_t + b(x) \cdot \nabla u = 0$ for a function $u(x, t)$ is the **transport equation** with the velocity $b$.
:::

::: lean def:pfo-transport
:::

@sec:pcl-models derives @eq:pfo-constant from a balance law. Here is what it says. The left side of @eq:pfo-constant is the [[directional-derivative]] of $u$ in the direction $(b, 1)$ of $\mathbb{R}^{n+1}$ (@prop:directional-from-gradient). So the equation says that $u$ does not change along the lines with this direction. An observer who starts at $\xi$ and moves with the velocity $b$ is at $\xi + bt$ at the time $t$, and always reads the value $u(\xi, 0)$.

::: proposition prop:pfo-constant (Constant velocity)
Let $b \in \mathbb{R}^n$ and $g \in C^1(\mathbb{R}^n)$. Then @eq:pfo-constant has exactly one solution $u$ of class $C^1$ on $\mathbb{R}^n \times [0, \infty)$ with $u(x, 0) = g(x)$, namely
$$ u(x, t) = g(x - bt) . $$ {#eq:pfo-shift}
:::

::: proof
Let $u$ be a solution, and fix $\xi \in \mathbb{R}^n$. By the chain rule
$$ \frac{d}{dt} u(\xi + bt, t) = b \cdot \nabla u(\xi + bt, t) + u_t(\xi + bt, t) = 0 . $$
So $u(\xi + bt, t) = u(\xi, 0) = g(\xi)$ for all $t \ge 0$. With $\xi = x - bt$ this is @eq:pfo-shift. Conversely, let $u(x, t) = g(x - bt)$. Then $u$ is of class $C^1$, $u(x, 0) = g(x)$, $\nabla u = \nabla g(x - bt)$ and $u_t = -b \cdot \nabla g(x - bt)$, so @eq:pfo-constant holds.
:::

::: lean prop:pfo-constant
:::

An ordinary differential equation of the first order has one free constant in its solution. Here the solution has a free function $g$, one constant for each line.

## Damping and a source

Smoke also settles on the ground, and new smoke may come in on the way. Let a part $cu$ be lost per unit of time, and let $f(x, t)$ be the supply. Then
$$ u_t + b \cdot \nabla u + cu = f(x, t) . $$ {#eq:pfo-source}
Along the line $x = \xi + bt$ the function $z(t) = u(\xi + bt, t)$ satisfies the linear equation $z' = -cz + f(\xi + bt, t)$. Its solution is
$$ z(t) = e^{-ct} g(\xi) + \int_0^t e^{-c(t - s)} f(\xi + bs, s) \, ds . $$

::: proposition prop:pfo-source (Source and damping) {lean="none: Mathlib has no uniqueness for the transport equation with a source along the lines x + bt, and no differentiation of the parameter integral with the moving argument"}
Let $b \in \mathbb{R}^n$, $c \in \mathbb{R}$ and $g \in C^1(\mathbb{R}^n)$. Let $f$ be continuous on $\mathbb{R}^n \times [0, \infty)$, with derivatives $\partial f/\partial x_i$ that are continuous there. Then @eq:pfo-source has exactly one solution of class $C^1$ on $\mathbb{R}^n \times [0, \infty)$ with $u(x, 0) = g(x)$:
$$ u(x, t) = e^{-ct} g(x - bt) + \int_0^t e^{-c(t - s)} f\big( x - b(t - s), s \big) \, ds . $$ {#eq:pfo-source-solution}
:::

::: proof
The computation above shows that a solution must have this form: put $\xi = x - bt$. So there is at most one solution. That @eq:pfo-source-solution is of class $C^1$ and solves the equation is @exr:pfo-source, where we differentiate the integral.
:::

Read the integral as a sum over the times $s$ at which smoke came in. The smoke that is at $x$ at the time $t$ was at $x - b(t - s)$ at the time $s$. The factor $e^{-c(t - s)}$ is the part that has not yet settled.

::: example ex:pfo-chimney (A chimney)
Let $n = 1$, $b > 0$, $c > 0$ and $g = 0$, and let $f(x, t) = q(x)$ be a steady supply, with $q \ge 0$ of class $C^1$ and zero outside $[-1, 0]$. The substitution $y = x - b(t - s)$ in @eq:pfo-source-solution gives
$$ u(x, t) = \frac{1}{b} \int_{x - bt}^{x} e^{-c(x - y)/b} q(y) \, dy . $$
For $x \ge 0$ the value is $0$ while $x - bt \ge 0$, since the first smoke has not arrived. When $x - bt \le -1$ the value no longer depends on $t$, and it is $u(x) = u(0) e^{-cx/b}$. Behind the front the concentration decays by the factor $e^{-c/b}$ per unit of length. A strong wind carries the smoke further and makes it thinner, by the factor $\frac1b$.
:::

::: pitfall pit:pfo-sign (The sign of the shift)
The graph of $g(x - bt)$ is the graph of $g$ moved by $+bt$. For $b > 0$ the solution of $u_t + bu_x = 0$ moves to the right. Test it on the peak: if $g$ has its maximum at $0$, then $g(x - bt)$ has its maximum at $x = bt$.
:::

::: check chk:pfo-opening
1. Solve $u_t - 2u_x = 0$ with $u(x, 0) = \sin x$. In which direction does the wave move?
2. Solve $u_t + 3u_x + u = 0$ with $u(x, 0) = x^2$, and check your answer in the equation.
3. In @ex:pfo-chimney let the station stand at $x = 6$ and let $b = 2$. When does it first measure smoke, and from what time on is its reading constant?
:::
