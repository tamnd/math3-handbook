---
title: Hill's equation
---

For an oscillator whose stiffness changes periodically, the general theory of @sec:lvar-floquet becomes a single number. This section shows that the trace of the monodromy matrix decides the stability, and computes it for the Mathieu equation on a grid of parameters.

## The trace decides

An equation
$$ y'' + Q(t) y = 0 $$ {#eq:lvar-hill}
with a continuous function $Q$ of period $T$ is a **Hill's equation**. As a system for $(y, y')$ it has the matrix $A(t) = \begin{bmatrix} 0 & 1 \\ -Q(t) & 0 \end{bmatrix}$, with the trace $0$. Let $y_1$, $y_2$ be the solutions with $(y_1, y_1')(0) = (1, 0)$ and $(y_2, y_2')(0) = (0, 1)$. Then
$$ M = \begin{bmatrix} y_1(T) & y_2(T) \\ y_1'(T) & y_2'(T) \end{bmatrix} , \qquad \det M = 1 $$
by @eq:lvar-det-m, and the multipliers are the roots of $\rho^2 - \Delta \rho + 1 = 0$, where
$$ \Delta = \operatorname{tr} M = y_1(T) + y_2'(T) . $$ {#eq:lvar-discriminant}

::: theorem thm:lvar-hill (Stability of Hill's equation)
Let $\Delta$ be the trace @eq:lvar-discriminant for @eq:lvar-hill.

1. If $|\Delta| < 2$, then all solutions are bounded on $\mathbb{R}$.
2. If $|\Delta| > 2$, then there is a solution with $|y(t)| + |y'(t)| \to \infty$ as $t \to \infty$.
3. If $\Delta = 2$, there is a nonzero solution of period $T$. If $\Delta = -2$, there is a nonzero solution of period $2T$.
:::

::: proof
For $|\Delta| < 2$ the roots of $\rho^2 - \Delta\rho + 1$ are two complex conjugate numbers $\rho$, $\bar\rho$ with $\rho \ne \bar\rho$ and $|\rho|^2 = \rho\bar\rho = 1$. They are distinct, so $M$ is diagonalizable over $\mathbb{C}$, $M = S \operatorname{diag}(\rho, \bar\rho) S^{-1}$, and $M^k = S \operatorname{diag}(\rho^k, \bar\rho^k) S^{-1}$ is bounded for all integers $k$, positive and negative. Since $\mathbf{x}(kT + \tau) = \Phi(\tau) M^k \mathbf{x}(0)$ for $0 \le \tau < T$, every solution is bounded on $\mathbb{R}$.

For $|\Delta| > 2$ the roots are real, with the product $1$, so one of them has $|\rho| > 1$. Part 3 of @prop:lvar-multiplier-stability gives the solution.

For $\Delta = \pm 2$ the polynomial is $(\rho \mp 1)^2$, so $\pm 1$ is a multiplier, and @prop:lvar-floquet-solution gives the periodic solution.
:::

In case 2 the other multiplier is $1/\rho$, so there is also a solution that tends to $0$, and every solution that is not a multiple of it is unbounded. In case 3 all solutions are bounded when $M = \pm I$, and otherwise $M$ is a Jordan block and some solutions grow linearly. So the stability changes only where $\Delta = \pm 2$, and there the equation has a solution of period $T$ or $2T$.

::: example ex:lvar-hill-constant (A constant coefficient)
For $Q = \omega^2$ with $\omega > 0$ we have $y_1 = \cos \omega t$, $y_2 = \frac1\omega \sin \omega t$ and $\Delta = 2\cos \omega T$. So $|\Delta| < 2$ except when $\omega T$ is a multiple of $\pi$. There $M = \pm I$, and all solutions have the period $T$ or $2T$. For $Q = -\omega^2 < 0$, $\Delta = 2 \cosh \omega T > 2$, and $e^{\omega t}$ grows.
:::

## The Mathieu equation

The equation
$$ y'' + (a - 2q \cos 2t) \, y = 0 $$ {#eq:lvar-mathieu}
with real parameters $a$ and $q$ is the **Mathieu equation**. It is a Hill's equation with the period $\pi$. For $q = 0$ it is the case of @ex:lvar-hill-constant with $\omega = \sqrt{a}$ and $T = \pi$, so $\Delta = 2\cos(\pi\sqrt{a})$ for $a > 0$. This has $|\Delta| < 2$ except at the points $a = k^2$, $k = 0, 1, 2, \dots$, and $\Delta > 2$ for $a < 0$.

For $q \ne 0$ there is no formula for $\Delta$, so we compute it. The function `HillTrace` of the package `floquet` computes $\Delta$ by @alg:lvar-monodromy for the system of @eq:lvar-hill, and `MathieuChart` evaluates it on a grid.

::: algorithm alg:lvar-mathieu-chart (The stability chart of the Mathieu equation)
1. input: a grid of points $(a_i, q_j)$ and the number $N$ of steps
2. for each point: compute $\Delta(a_i, q_j)$ by @alg:lvar-monodromy with $T = \pi$ and $N$ steps
3. mark the point stable if $|\Delta| < 2$ and unstable otherwise
4. return the marks
:::

```go file=examples/N4/floquet/floquet.go region=chart
chart := make([][]bool, nq)
for j := range chart {
    chart[j] = make([]bool, na)
    q := float64(j) * dq
    for i := range chart[j] {
        a := a0 + float64(i)*da
        tr := HillTrace(func(t float64) float64 { return a - 2*q*math.Cos(2*t) }, math.Pi, steps)
        chart[j][i] = math.Abs(tr) < 2
    }
}
return chart
```

@fig:lvar-mathieu-chart shows the result. The unstable set consists of tongues that start at the points $a = k^2$ of the axis $q = 0$ and widen as $q$ grows. The tests of the package check the chart at six points against the traces of a separate computation.

::: figure fig:lvar-mathieu-chart {fig=n4-lvar-mathieu-chart width=0.85}
The stability chart of the Mathieu equation $y'' + (a - 2q\cos 2t)y = 0$ for $-1 \le a \le 10$ and $0 \le q \le 4$, from the sign of $|\Delta| - 2$ on a grid of $441 \times 161$ points. The shaded regions are unstable: $|\Delta| > 2$. The tongues start at $a = 0, 1, 4, 9$, where the natural frequency $\sqrt{a}$ is $0, 1, 2, 3$. The dots mark the parameters of @fig:lvar-opening and @fig:lvar-pumped.
:::

## Parametric resonance

The tongue at $a = 1$ is the widest. There the natural frequency of the oscillator is $1$, and the coefficient oscillates with the frequency $2$, twice the natural frequency. A swing works this way: the rider raises and lowers the centre of mass twice in each full swing, which changes the stiffness of the oscillator with twice its frequency. For $a = 1$ and $q = 0.1$ the computed trace is $\Delta = -2.0247$, so the multipliers are $-1.170$ and $-0.855$. The growing solution has the exponent $\operatorname{Re} \mu = \frac1\pi \ln 1.170 = 0.050$, close to $q/2$. Its amplitude grows by the factor $e^{0.05t}$, as in @fig:lvar-opening. Growth by a periodic change of a parameter, not by an external force, is called *parametric resonance*.

The chart also shows the opposite effect. For $a < 0$ and $q = 0$ the equation is $y'' = |a| y$, an unstable equilibrium. But for small $|a|$ there is a stable region with $q > 0$: the point $(a, q) = (-0.1, 0.5)$ has $\Delta = 1.762$. A pendulum held upside down is such a system. Let the pivot move up and down as $d \cos \nu t$. In the frame of the pivot, gravity becomes $g - d\nu^2 \cos \nu t$, and the angle $\varphi$ from the upward vertical satisfies, to first order,
$$ \varphi'' = \frac{g - d\nu^2 \cos \nu t}{\ell} \, \varphi . $$
With the new time $s = \nu t/2$ this is the Mathieu equation with $a = -4g/(\ell\nu^2)$ and $q = -2d/\ell$. The sign of $q$ does not matter, since the shift $s \mapsto s + \pi/2$ changes it. So $a = -0.1$, $|q| = 0.5$ means $d = \ell/4$ and $\nu^2 = 40 g/\ell$. A fast enough vibration of the pivot makes the upright position stable, as @fig:lvar-pumped shows.

::: figure fig:lvar-pumped {fig=n4-lvar-pumped width=0.8}
Two solutions of the Mathieu equation with $y(0) = 1$ and $y'(0) = 0$ on $[0, 6\pi]$. Solid: $a = -0.1$, $q = 0.5$, with $\Delta = 1.762$, a bounded solution that oscillates with two time scales. Dashed: $a = -0.1$, $q = 0.4$, with $\Delta = 2.232$ and the multiplier $1.611$, a solution that reaches $10.3$ near $t = 5.5\pi$. A weaker vibration of the pivot does not stabilize the inverted pendulum.
:::

::: check chk:lvar-hill
1. Find $\Delta$ for $y'' + 4y = 0$ with the period $T = \pi$, and describe the solutions.
2. A Hill's equation has $\Delta = 3$. Find the multipliers and the real parts of the exponents.
3. Why are the multipliers of a Hill's equation never $2$ and $3$?
:::
