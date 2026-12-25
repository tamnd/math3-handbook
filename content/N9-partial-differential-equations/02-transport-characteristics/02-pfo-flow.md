---
title: A velocity that varies
---

A river flows fast in the middle and slowly at its banks. Let the velocity depend on the place: $b \colon \mathbb{R}^n \to \mathbb{R}^n$ is a [[vector-field]] of class $C^1$, and
$$ u_t + b(x) \cdot \nabla u = 0 . $$ {#eq:pfo-transport}
A particle in the stream moves along a solution of $x' = b(x)$. The chain rule gives
$$ \frac{d}{dt} u(x(t), t) = u_t + b(x(t)) \cdot \nabla u = 0 , $$
so again $u$ is constant along the path of each particle.

::: definition def:pfo-characteristic (Characteristic curve)
A **characteristic curve** of @eq:pfo-transport is a curve $t \mapsto (x(t), t)$ in $\mathbb{R}^n \times \mathbb{R}$ with $x'(t) = b(x(t))$. To solve an equation of the first order by an ordinary differential equation along such curves is the **method of characteristics**.
:::

::: lean def:pfo-characteristic
:::

Let $\varphi_t$ be the [[ode-flow|flow]] of $b$, so that $\varphi_t(\xi)$ is the place at the time $t$ of the particle that starts at $\xi$.

::: theorem thm:pfo-transport (Transport by a flow) {lean="none: Mathlib has no transport along the flow of a time-dependent vector field with the Jacobian of the flow"}
Let $b \colon \mathbb{R}^n \to \mathbb{R}^n$ be of class $C^1$, and suppose that every maximal solution of $x' = b(x)$ exists for all $t \in \mathbb{R}$. Let $g \in C^1(\mathbb{R}^n)$. Then @eq:pfo-transport has exactly one solution $u$ of class $C^1$ on $\mathbb{R}^n \times [0, \infty)$ with $u(x, 0) = g(x)$, namely
$$ u(x, t) = g\big( \varphi_{-t}(x) \big) . $$ {#eq:pfo-flow-solution}
:::

::: proof
Uniqueness. Let $u$ be a solution and $\xi \in \mathbb{R}^n$. The curve $s \mapsto (\varphi_s(\xi), s)$ is characteristic, so $u(\varphi_s(\xi), s)$ does not depend on $s \ge 0$, and
$$ u(\varphi_t(\xi), t) = g(\xi) \qquad (t \ge 0) . $$ {#eq:pfo-along}
By @thm:exu-flow, $\varphi_t$ is a bijection of $\mathbb{R}^n$ with the inverse $\varphi_{-t}$. Put $\xi = \varphi_{-t}(x)$ to get @eq:pfo-flow-solution.

Existence. By @cor:dep-ck with $k = 1$, the map $(t, \xi) \mapsto \varphi_t(\xi)$ is of class $C^1$ on $\mathbb{R} \times \mathbb{R}^n$. So the function $u$ of @eq:pfo-flow-solution is of class $C^1$, and $u(x, 0) = g(x)$. It satisfies @eq:pfo-along, since $\varphi_{-t}(\varphi_t(\xi)) = \xi$. Differentiate @eq:pfo-along in $t$:
$$ u_t(\varphi_t(\xi), t) + b(\varphi_t(\xi)) \cdot \nabla u(\varphi_t(\xi), t) = 0 . $$
Every $(x, t)$ has the form $(\varphi_t(\xi), t)$, so @eq:pfo-transport holds at every point.
:::

The hypothesis on the flow holds when $\lVert b(x) \rVert \le A + B \lVert x \rVert$ with constants $A$ and $B$ (@prop:exu-linear-growth), so in particular when $b$ is bounded. If the velocity depends on the time too, the same proof works with the solution map of $x' = b(x, t)$ in place of $\varphi_t$ (@cor:dep-ck covers this case).

Compare the two sides of the method. The ordinary equation $x' = b(x)$ may be nonlinear and hard to solve, while @eq:pfo-transport is linear in $u$. One flow solves the transport equation for all initial values $g$ together.

::: example ex:pfo-shear (Rotation with shear)
Let $n = 2$ and $b(x) = \omega(|x|) (-x_2, x_1)$ with $\omega(r) = \frac{2}{1 + r^2}$. A particle stays on its circle $|x| = r$, since $x \cdot b(x) = 0$, and it turns with the angular velocity $\omega(r)$. So $\varphi_t$ is the rotation of the circle of radius $r$ by the angle $\omega(r) t$. The field is of class $C^1$ and $\lVert b(x) \rVert \le 2 \lVert x \rVert$, and @thm:pfo-transport applies. In polar coordinates, with $g = g(r, \theta)$, the solution is $u = g(r, \theta - \omega(r) t)$. The particles near the center turn faster than those outside. @fig:pfo-flow shows how a straight row of particles becomes a spiral.
:::

::: figure fig:pfo-flow {fig=n9-pfo-flow width=0.95}
The flow of @ex:pfo-shear at the times $0$, $1$ and $3$. A row of particles on the segment from $(0, 0)$ to $(3, 0)$ turns into a spiral. Each particle stays on its circle, and the inner ones turn faster.
:::

A stationary equation $b(x) \cdot \nabla u = 0$ has no time in it, but the method is the same: $u$ is constant along the solutions of $x' = b(x)$. These curves in $\mathbb{R}^n$ are then called characteristic curves too.

::: example ex:pfo-rotation (Rotation)
Consider $xu_y - yu_x = 0$ in the plane. The velocity is $(-y, x)$, with the paths $(r \cos s, r \sin s)$. So $u$ is constant on each circle about the origin, and every $C^1$ solution on the plane has the form $u(x, y) = f(\sqrt{x^2 + y^2})$ with $f(r) = u(r, 0)$. The values $f(r)$ on the half-line $x = r \ge 0$, $y = 0$ may be prescribed, as each circle meets it once. For a $C^1$ solution, $f$ must be of class $C^1$ with $f'(0) = 0$, since $u$ is differentiable at the origin and $u(-r, 0) = u(r, 0)$. The values on the whole $x$-axis may not: a circle meets the axis in two points, and $u(-r, 0) = u(r, 0)$ is forced.
:::

::: pitfall pit:pfo-global (A flow that comes from infinity)
Let $u_t + x^2 u_x = 0$ on the line, with $u(x, 0) = 0$. The field $x^2$ is smooth, but its solutions blow up in finite time, as in @ex:exu-flow-quadratic. The function
$$ u(x, t) = \begin{cases} \big( t + \tfrac1x \big)^2 & \text{if } x < 0 \text{ and } t + \tfrac1x > 0 , \\ 0 & \text{otherwise} \end{cases} $$
is a second solution of class $C^1$ on $\mathbb{R} \times [0, \infty)$. Indeed $t + \frac1x$ is constant along the characteristic curves with $x < 0$. And $s \mapsto \max(s, 0)^2$ is of class $C^1$, and $u = 0$ near each point $(0, t)$. The curves through the points with $x < -\frac1t$ never come from $t = 0$: followed back, they go to $-\infty$ before. The initial values say nothing about them.
:::

@alg:pfo-characteristics turns @eq:pfo-flow-solution into a computation. It follows the particle back from $(x, t)$ to the time $0$, with the classical Runge-Kutta method of N4 (@prop:dep-rk4-order), and reads $g$ there.

::: algorithm alg:pfo-characteristics (The solution at one point)
1. input: the field $b$, the initial value $g$, a point $x$, a time $t > 0$ and a number $N$ of steps
2. set $s = -t/N$ and $y = x$
3. repeat $N$ times: compute $k_1 = b(y)$, $k_2 = b(y + \frac s2 k_1)$, $k_3 = b(y + \frac s2 k_2)$ and $k_4 = b(y + sk_3)$, and set $y = y + \frac s6 (k_1 + 2k_2 + 2k_3 + k_4)$
4. return $g(y)$
:::

```go file=examples/N9/transport/transport.go region=characteristics
y := append([]float64(nil), x...)
s := -t / float64(steps)
for k := 0; k < steps; k++ {
    k1 := b(y)
    k2 := b(along(y, s/2, k1))
    k3 := b(along(y, s/2, k2))
    k4 := b(along(y, s, k3))
    for i := range y {
        y[i] += s / 6 * (k1[i] + 2*k2[i] + 2*k3[i] + k4[i])
    }
}
return g(y)
```

For $u_t + xu_x = 0$ the exact solution is $g(xe^{-t})$. With $g(x) = e^{-x^2}$, the point $(2, 1)$ and $N = 10$ steps, the program gives an error below $10^{-6}$, and with $20$ steps the error is about $16$ times smaller. No grid is needed, and the value at one point costs one curve.

::: check chk:pfo-flow
1. Solve $u_t + u_x + 2yu_y = 0$ for $u(x, y, t)$ with $u(x, y, 0) = g(x, y)$.
2. Find all $C^1$ solutions of $2u_x + 3u_y = 0$ on the plane.
3. In @ex:pfo-shear, a particle is at $(1, 0)$ at $t = \pi$. Through what angle has it turned since $t = 0$? Compute $u(1, 0, \pi)$ for $g(x) = x_1$.
:::
