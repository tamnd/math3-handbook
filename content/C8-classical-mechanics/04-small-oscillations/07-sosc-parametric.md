---
title: Parametric resonance
---

A child on a swing does not need a push from outside. Standing up and squatting down twice in each swing is enough. This changes a coefficient of the equation.

## A pendulum with a moving pivot

We take a simple model with the same effect: a pendulum of length $\ell$ whose pivot moves up and down with the height $z(t)$. With the angle $q$ from the lowest position,
$$ L = \tfrac12m\bigl( \ell^2q'^2 + 2\ell z'q'\sin q + z'^2 \bigr) - mg(z - \ell\cos q) , \qquad q'' = -\frac{g + z''}{\ell}\sin q . $$ {#eq:sosc-pivot}
For small angles we get Hill's equation
$$ q'' = -c(t)\,q , \qquad c(t) = \frac{g + z''(t)}{\ell} . $$ {#eq:sosc-hill}
If $z$ is periodic, then $c$ has the same period, which we call $\tau$.

Let $M$ be the [[monodromy-matrix|monodromy matrix]] of @eq:sosc-hill (@def:lvar-monodromy): it takes $(q, q')$ at the time $0$ to $(q, q')$ at the time $\tau$.

::: proposition prop:sosc-trace (The trace test)
Let $c \colon \mathbb{R} \to \mathbb{R}$ be continuous with the period $\tau$, and let $M$ be the monodromy matrix of $q'' = -c(t)q$. Then $\det M = 1$.

1. If $\lvert\operatorname{tr}M\rvert < 2$, every solution is bounded for all $t \in \mathbb{R}$, together with its derivative.
2. If $\lvert\operatorname{tr}M\rvert > 2$, there is a solution $q \ne 0$ with $q(t + \tau) = \rho\,q(t)$ and $\lvert\rho\rvert > 1$, so it is unbounded.
3. Let $c(t) = \nu^2(1 + \varepsilon p(t))$ with $\nu > 0$ and a continuous function $p$ of period $\tau$. If $\nu$ is not a multiple of $\pi/\tau$, then $\lvert\operatorname{tr}M\rvert < 2$ for all small $\varepsilon$.
:::

::: proof
The system for $(q, q')$ has a matrix with the trace $0$, so $\det M = 1$ by Abel's formula (@thm:lvar-abel). The multipliers are the roots of $\rho^2 - (\operatorname{tr}M)\rho + 1 = 0$, and their product is $1$.

1. The roots are $e^{\pm i\alpha}$ with $0 < \alpha < \pi$. They are different and have the absolute value $1$. So the solutions are bounded on $[0, \infty)$ by part 2 of @prop:lvar-multiplier-stability. The same holds for $q(-t)$, whose monodromy matrix is similar to $M^{-1}$ and has the same trace.

2. The roots are real and different with the product $1$, so one of them has $\lvert\rho\rvert > 1$. Start at an eigenvector of $M$ for $\rho$. The solutions $q(t + \tau)$ and $\rho\,q(t)$ have the same start at $t = 0$, so they are equal.

3. For $\varepsilon = 0$ the solutions $\cos\nu t$ and $\sin(\nu t)/\nu$ give $\operatorname{tr}M = 2\cos\nu\tau$. This lies strictly between $-2$ and $2$, since $\nu\tau$ is not a multiple of $\pi$. The trace depends continuously on $\varepsilon$ (@thm:dep-continuous).
:::

::: lean prop:sosc-trace
:::

This is the test @thm:lvar-hill of N4. The case $\lvert\operatorname{tr}M\rvert = 2$ is not decided. For $c = 0$ the trace is $2$ and $q = t$ is unbounded. For $c = 1$ and $\tau = 2\pi$ the trace is also $2$ and every solution is bounded.

::: definition def:sosc-parametric-resonance (Parametric resonance)
An oscillator $q'' = -\nu^2(1 + \varepsilon p(t))q$ with $\nu > 0$ and a periodic function $p$ is in **parametric resonance** if it has an unbounded solution.
:::

::: lean def:sosc-parametric-resonance
:::

By part 3, a weak change of the coefficient can do this only if $\nu$ is close to $j\pi/\tau$ for some $j = 1, 2, \dots$. With the rate $\Omega = 2\pi/\tau$ this is $\Omega \approx 2\nu/j$. For $p = \cos\Omega t$ and small $\varepsilon$ the strongest case is $j = 1$: change the coefficient at twice the frequency of the swing. A force resonates at $\Omega = \nu$, and the motion grows like $t$. Here the motion needs a start different from $0$, and then grows by the factor $\lvert\rho\rvert$ in each period.

## The Mathieu chart

For $z''$ proportional to $\cos\Omega t$ we choose the unit of time with $\Omega = 1$ and get
$$ x'' + (a + b\cos t)\,x = 0 , \qquad \tau = 2\pi . $$ {#eq:sosc-mathieu}
This is the [[mathieu-equation|Mathieu equation]] of N4 with $t$ in place of $2t$: if $x$ solves @eq:sosc-mathieu, then $y(t) = x(2t)$ solves $y'' + (4a + 4b\cos 2t)y = 0$. For $b = 0$ the trace is $2\cos(2\pi\sqrt{a})$, which has the absolute value $2$ at $a = j^2/4$. There the unstable tongues of @fig:sosc-mathieu meet the axis.

::: figure fig:sosc-mathieu {fig=c8-sosc-mathieu width=0.85}
The stability chart of $x'' + (a + b\cos t)x = 0$. In the shaded regions $\lvert\operatorname{tr}M\rvert > 2$, and there are unbounded solutions. The tongues meet the axis $b = 0$ at $a = \frac14$, $1$ and $\frac94$ (dots). A thin part of the stable region reaches into $a < 0$, where the pendulum stands upside down.
:::

::: example ex:sosc-swing (A swing pumped at twice its frequency)
Let $a = \frac14$ and $b = 0.05$. The frequency of the swing is $\frac12$, and the coefficient changes at the rate $1$, by $20$ percent up and down. The trace is $-2.02467$. The larger multiplier has $\lvert\rho\rvert = 1.17$, so the motion grows by $17$ percent in each half swing. After $15$ half swings it is more than ten times larger. With $a = 0.3$ and the same $b$ the trace is $-1.932$, and the motion stays bounded.
:::

::: algorithm alg:sosc-floquet-trace (The Floquet trace)
1. input: a continuous function $c$ with the period $\tau > 0$, and the number $N \ge 1$ of steps
2. set $h = \tau/N$, and start with the two columns $(x, v) = (1, 0)$ and $(0, 1)$
3. for $i = 0, \dots, N - 1$: take one step of @alg:foe-rk4 for $x' = v$, $v' = -c(t)x$ from $t = ih$, for both columns
4. let $M$ be the matrix of the two columns
5. return $\operatorname{tr}M$ and $\det M$
:::

The exact determinant is $1$, so $\lvert\det M - 1\rvert$ is a check of $N$. This is one step of the loop.

```go file=examples/C8/modes/modes.go region=trace
t := float64(i) * h
a0, a1, a2 := a(t), a(t+h/2), a(t+h)
for j := range x { // the two columns of the matrix
    x1, v1 := v[j], -a0*x[j]
    x2, v2 := v[j]+h/2*v1, -a1*(x[j]+h/2*x1)
    x3, v3 := v[j]+h/2*v2, -a1*(x[j]+h/2*x2)
    x4, v4 := v[j]+h*v3, -a2*(x[j]+h*x3)
    x[j] += h / 6 * (x1 + 2*x2 + 2*x3 + x4)
    v[j] += h / 6 * (v1 + 2*v2 + 2*v3 + v4)
}
```

## The inverted pendulum

An upright pendulum falls. But if its pivot moves up and down fast enough, it can stay up. It is then a **Kapitza pendulum**. Let $\phi$ be the angle from the upright position and $z = d\cos\Omega t$ with the amplitude $d > 0$. In @eq:sosc-pivot we put $q = \pi + \phi$, and for small $\phi$
$$ \phi'' = \frac{g - d\,\Omega^2\cos\Omega t}{\ell}\,\phi . $$ {#eq:sosc-inverted}

::: proposition prop:sosc-kapitza (The inverted pendulum)
Let $\alpha = d/\ell$ and $\kappa = g\ell/(d^2\Omega^2)$, and let $M$ be the monodromy matrix of @eq:sosc-inverted for $\tau = 2\pi/\Omega$. For fixed $\kappa > 0$,
$$ \operatorname{tr}M = 2 - 4\pi^2\bigl( \tfrac12 - \kappa \bigr)\alpha^2 + O(\alpha^3) \qquad (\alpha \to 0) . $$ {#eq:sosc-kapitza-trace}
So if $d^2\Omega^2 > 2g\ell$, that is $\kappa < \frac12$, and $\alpha$ is small enough for this $\kappa$, then all solutions of @eq:sosc-inverted are bounded. If $d^2\Omega^2 < 2g\ell$ and $\alpha$ is small enough, there is an unbounded solution.
:::

::: proof
With $s = \Omega t$ the equation is $d^2\phi/ds^2 = f(s)\phi$, where $f = \beta - \alpha\cos s$ and $\beta = g/(\ell\Omega^2) = \kappa\alpha^2$. The change of the time variable does not change the trace. Integrate twice: a solution satisfies $\phi(s) = \phi(0) + \phi'(0)s + \int_0^s(s - r)f(r)\phi(r)\,dr$. Insert this formula into itself again and again, for the two columns of $M$. This gives a convergent series $\operatorname{tr}M = 2 + I_1 + I_2 + \cdots$ with
$$ I_n = \int_{0 < s_1 < \dots < s_n < 2\pi}(2\pi - s_n + s_1)(s_2 - s_1)\cdots(s_n - s_{n-1})\,f(s_1)\cdots f(s_n)\,ds_1\cdots ds_n . $$
For $f = F$ constant the trace is $2\cosh(2\pi\sqrt{F})$, so $I_n$ is then $J_nF^n$ with $J_n = 2(2\pi)^{2n}/(2n)!$. The other factors are positive, so in general $\lvert I_n\rvert \le J_n(\alpha + \beta)^n$. The sum over $n \ge 3$ is $O(\alpha^3)$.

The first term is $I_1 = 2\pi\int_0^{2\pi}f\,ds = 4\pi^2\beta$. In $I_2$ the factor $h(s_2 - s_1)$ with $h(x) = x(2\pi - x)$ is an even function of $s_2 - s_1$ when we continue $h$ with the period $2\pi$. So $I_2$ is half the integral over the whole square. The part with $\beta^2$ is $O(\alpha^4)$, and the part with $\alpha\beta$ is $0$, since the integral of $\cos$ over a period is $0$. The part with $\alpha^2$ is
$$ \frac{\alpha^2}{2}\int_0^{2\pi}h(x)\int_0^{2\pi}\cos s\cos(s + x)\,ds\,dx = \frac{\pi\alpha^2}{2}\int_0^{2\pi}x(2\pi - x)\cos x\,dx = -2\pi^2\alpha^2 . $$
The sum is @eq:sosc-kapitza-trace. For $\kappa < \frac12$ and small $\alpha$ the trace is a little below $2$, and for $\kappa > \frac12$ a little above. Now use @prop:sosc-trace.
:::

::: lean prop:sosc-kapitza
:::

::: example ex:sosc-kapitza (A pivot that moves by a tenth of the length)
Let $g/\ell = 1$ and $\alpha = d/\ell = 0.1$. The limit condition is $\Omega > \sqrt{2g\ell}/d = 14.142$. @alg:sosc-floquet-trace with $N = 2000$ gives

| $\Omega$ | $10$ | $14$ | $14.5$ | $15$ | $20$ |
| --- | --- | --- | --- | --- | --- |
| $\operatorname{tr}M$ | $2.206$ | $2.005$ | $1.991$ | $1.979$ | $1.901$ |

At $\Omega = 10$ the upright position is unstable: one solution grows by the factor $1.568$ in each period of the pivot. The trace passes $2$ at $\Omega = 14.173$, a little above $14.142$. For $\alpha = 0.05$ the two numbers are $28.300$ and $28.284$. @fig:sosc-kapitza shows the trace for all rates.
:::

::: figure fig:sosc-kapitza {fig=c8-sosc-kapitza width=0.85}
The trace for the inverted pendulum with $d/\ell = 0.1$ and $g/\ell = 1$ against the rate $\Omega$ of the pivot. The shaded part has $\operatorname{tr}M < 2$. Dots mark $\Omega = 10$, $14$, $15$ and $20$. The dashed line is $\sqrt{2g\ell}/d = 14.142$, near the place where the trace passes $2$.
:::

The proposition is proved only for the linear equation and in the limit of small $d/\ell$. The numbers for $d/\ell = 0.1$ are computed. Neither proves that the nonlinear pendulum is stable, for the same reason as in @prop:lzn-center-fails. Why the pivot holds the pendulum up is explained by @prop:kam-kapitza, which averages the fast motion, also for large angles.

::: check chk:sosc-parametric
1. Compute $M$ for $c(t) = \nu^2$ constant and any $\tau > 0$, and check $\det M = 1$.
2. A swing has the period $3$ s. At which period must its pivot move for the strongest parametric resonance?
3. A rod is $\ell = 0.2$ m long, a mathematical pendulum, and its pivot moves with the amplitude $d = 3$ mm. Estimate the least number of turns per minute of the motor that holds it upright, with $g = 9.81$ m/s$^2$.
:::
