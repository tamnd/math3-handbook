---
title: Implicit one-step methods
---

Euler's method takes the slope at the left end of the step. Taking it at the right end gives a method in which $y_{n + 1}$ appears on both sides. Each step then has to solve an equation. This costs more, but for some problems it allows steps that are far larger than any explicit method can use.

## Two implicit methods

::: definition def:osm-implicit-euler (Implicit Euler method and trapezoidal method)
The **implicit Euler method** makes the step
$$ y_{n + 1} = y_n + h f(t_{n + 1}, y_{n + 1}) , $$ {#eq:osm-implicit-euler}
and the **trapezoidal method** makes the step
$$ y_{n + 1} = y_n + \tfrac{1}{2} h \big( f(t_n, y_n) + f(t_{n + 1}, y_{n + 1}) \big) . $$ {#eq:osm-trapezoid}
In both, $y_{n + 1}$ is defined as the solution of the equation.
:::

The implicit Euler method is also called the backward Euler method. The trapezoidal method applies the [[trapezoidal-rule|trapezoidal rule]] to $\int_{t_n}^{t_{n + 1}} f(t, y(t)) \, dt$; Heun's method is the explicit method that replaces $y_{n + 1}$ on the right by an Euler step. Both methods are Runge-Kutta methods. The implicit Euler method has $s = 1$, $a_{11} = 1$, $b_1 = c_1 = 1$. The trapezoidal method has $c = (0, 1)$, $a_{21} = a_{22} = \frac{1}{2}$, $a_{11} = a_{12} = 0$ and $b = (\frac{1}{2}, \frac{1}{2})$.

First, the equations have solutions.

::: proposition prop:osm-implicit-solvable (The implicit equation has a solution)
Let $f$ satisfy the Lipschitz condition @eq:osm-lipschitz with the constant $L$, and let $\theta \in \{ \frac{1}{2}, 1 \}$ and $g \in \mathbb{R}^{n}$. If $\theta h L < 1$, the equation
$$ z = y_n + h \theta f(t_{n + 1}, z) + g $$ {#eq:osm-stage-equation}
has exactly one solution $z \in \mathbb{R}^{n}$, and the fixed point iteration $z^{(k + 1)} = y_n + h \theta f(t_{n + 1}, z^{(k)}) + g$ converges to it from any start, with $\lvert z^{(k)} - z \rvert \le (\theta h L)^{k} \lvert z^{(0)} - z \rvert$.
:::

::: proof
The map $G(z) = y_n + h \theta f(t_{n + 1}, z) + g$ satisfies $\lvert G(z) - G(w) \rvert \le \theta h L \lvert z - w \rvert$. It is a [[contraction]] of $\mathbb{R}^{n}$, which is complete, so @prop:nle-contraction-rn gives the unique fixed point and the rate.
:::

With $\theta = 1$ and $g = 0$ this is the implicit Euler step, and with $\theta = \frac{1}{2}$ and $g = \frac{1}{2} h f(t_n, y_n)$ it is the trapezoidal step.

::: theorem thm:osm-trapezoid-order (Orders of the implicit methods)
Let $f$ satisfy @eq:osm-lipschitz, and let $hL \le \frac{1}{2}$. If the solution has a bounded second derivative, the implicit Euler method has order 1. If it has a bounded third derivative, the trapezoidal method has order 2.
:::

::: proof
Let $w$ be the result of a step of the trapezoidal method from $y(t_n)$, so $\tau_{n + 1} = y(t_{n + 1}) - w$. The error of the trapezoidal rule for $\int_{t_n}^{t_{n + 1}} y'$, applied to each component, gives
$$ y(t_{n + 1}) = y(t_n) + \tfrac{1}{2} h \big( f(t_n, y(t_n)) + f(t_{n + 1}, y(t_{n + 1})) \big) + \delta , \qquad \lvert \delta \rvert \le \tfrac{1}{12} h^{3} \max \lvert y''' \rvert . $$
Subtract the equation for $w$: $\tau_{n + 1} = \frac{1}{2} h \big( f(t_{n + 1}, y(t_{n + 1})) - f(t_{n + 1}, w) \big) + \delta$. So $\lvert \tau_{n + 1} \rvert \le \frac{1}{2} h L \lvert \tau_{n + 1} \rvert + \lvert \delta \rvert$, and with $\frac{1}{2} h L \le \frac{1}{4}$ we get $\lvert \tau_{n + 1} \rvert \le \frac{4}{3} \lvert \delta \rvert = O(h^{3})$. For the implicit Euler method the same argument with the rectangle rule at the right end, whose error is at most $\frac{1}{2} h^{2} \max \lvert y'' \rvert$, gives $\lvert \tau_{n + 1} \rvert \le 2 \cdot \frac{1}{2} h^{2} \max \lvert y'' \rvert$.
:::

The increment functions are Lipschitz too: for the implicit Euler method, $\Lambda = L / (1 - hL)$ (@exr:osm-implicit-newton). So @thm:osm-convergence applies, and the global errors are $O(h)$ and $O(h^{2})$. @fig:osm-order-check measured these orders. On the oscillator, the trapezoidal method keeps the energy exactly, as @sec:osm-long-time shows.

## Fixed point iteration or Newton's method

@prop:osm-implicit-solvable suggests solving the equation by fixed point iteration. Each iteration costs one evaluation of $f$, and it gains a factor $\theta h L$. This works when $hL$ is small. But then an explicit method would do as well, and the implicit method has no advantage. The implicit methods pay off when $hL$ is large, and then the fixed point iteration diverges.

[[newton-method-systems|Newton's method]] (@def:nle-newton-system) does not need $hL < 1$. For $G(z) = z - y_n - h \theta f(t_{n + 1}, z) - g$ the Jacobian matrix is $I - h \theta J$, with $J = \partial f / \partial y$ at $(t_{n + 1}, z)$, and each iteration solves
$$ (I - h \theta J) \, d = -G(z^{(k)}) , \qquad z^{(k + 1)} = z^{(k)} + d . $$ {#eq:osm-newton}
Start from $z^{(0)} = y_n$. By @thm:nle-newton-system the iteration converges quadratically once it is close to the solution, and a step that is small enough for accuracy makes $y_n$ close. If $f$ is affine in $y$, one iteration gives the exact solution. The program stops when the correction is at the rounding level:

```go file=examples/C1/ode/ode.go region=newton
fz := f(t+h, z)
r := make([]float64, n) // the residual r = z - y - h theta f(t + h, z) - g
for i := range r {
    r[i] = -(z[i] - y[i] - h*theta*fz[i] - g[i])
}
J := jac(t+h, z)
M := make([][]float64, n) // M = I - h theta J
for i := range M {
    M[i] = make([]float64, n)
    for j := range M[i] {
        M[i][j] = -h * theta * J[i][j]
    }
    M[i][i]++
}
d := solve(M, r)
for i := range z {
    z[i] += d[i]
}
```

```go file=examples/C1/ode/ode.go region=implicit-euler
zero := make([]float64, len(y))
z, _ := newton(f, jac, t, y, zero, h, 1) // z = y + h f(t + h, z)
return z
```

```go file=examples/C1/ode/ode.go region=trapezoid
g := f(t, y)
for i := range g {
    g[i] *= h / 2 // the known half of the step
}
z, _ := newton(f, jac, t, y, g, h, 0.5) // z = y + h/2 f(t, y) + h/2 f(t + h, z)
return z
```

Each iteration needs the Jacobian and a linear solve, $O(n^{3})$ flops for a full matrix by Chapter 7. Programs therefore keep $J$ and its LU factors for several iterations and several steps; Chapter 12 discusses this.

## A first stiff problem

Consider
$$ y' = -50 \, (y - \cos t) , \qquad y(0) = 0 . $$ {#eq:osm-stiff-example}
The solution is drawn to a curve close to $\cos t$ within a time of about $1/50$. Then it changes slowly, so a step of $0.1$ or more would be accurate enough for most of the interval. Here $L = 50$. For explicit Euler, two solutions that differ by $d_n$ at $t_n$ differ by $(1 - 50h) \, d_n$ after one step. If $h > 0.04$, then $\lvert 1 - 50h \rvert > 1$, and every small error grows by this factor in each step.

@fig:osm-implicit (a) shows this. With $h = 0.03$ the factor is $-0.5$: the explicit solution overshoots, oscillates and then follows $\cos t$. With $h = 0.042$ the factor is $-1.1$: the values $0, 2.1, -0.21, 2.33, \dots$ oscillate around $\cos t$ with a growing amplitude, and $\lvert y_n \rvert$ passes 10 near $t = 1.47$. For implicit Euler the factor is $1/(1 + 50h)$, less than 1 for every $h > 0$. Panel (b) shows the implicit solutions with $h = 0.1$ and $h = 0.3$. The first step gives $y_1 = 5 \cos(0.1)/6 = 0.829$ and $y_1 = 15 \cos(0.3)/16 = 0.896$, and then both runs follow $\cos t$.

::: figure fig:osm-implicit {fig=c1-osm-implicit width=0.95}
The equation $y' = -50 (y - \cos t)$, $y(0) = 0$, whose solutions are drawn to $\cos t$ (grey). (a) Euler's method with $h = 0.03$ (accent), which oscillates and settles, and with $h = 0.042$ (black), which oscillates with a growing amplitude. (b) The implicit Euler method with $h = 0.1$ and $h = 0.3$: both follow the solution, with an error that shrinks as $h$ does.
:::

The fixed point iteration fails on the same problem. With $h = 0.1$ we have $hL = 5$, and the tests of the Go program find that the iteration grows past $10^{10}$ in 30 iterations. With $h = 0.01$, $hL = 0.5$, it converges, but then explicit Euler with this step is stable too. Newton's method solves each step of @eq:osm-stiff-example in one iteration, since $f$ is affine in $y$.

A problem like this, where the stability of explicit methods asks for a much smaller step than the accuracy, is called stiff. The large Lipschitz constant comes from a fast decay, not from fast change of the solution. Chapter 12 makes this precise and shows which methods stay stable for all steps.

::: check chk:osm-implicit
1. Make one implicit Euler step with $h = 0.5$ for $y' = -y$, $y(0) = 1$, and one trapezoidal step. Compare with $e^{-0.5}$.
2. For which $h$ does the fixed point iteration for the implicit Euler step of $y' = -1000 y$ converge?
3. Why does Newton's method for the implicit Euler step of $y' = A y$ converge in one iteration?
:::
