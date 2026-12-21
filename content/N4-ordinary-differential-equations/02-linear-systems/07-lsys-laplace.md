---
title: The Laplace transform
---

The Laplace transform turns a linear equation with constant coefficients and its initial values into one algebraic equation. It suits problems that start at the time $0$ with a force that switches on or jumps, as in circuits and control. We treat functions on $[0, \infty)$ that do not grow too fast.

## The transform

A function $f \colon [0, \infty) \to \mathbb{C}$ is of [exponential order]{.idx} $\alpha$ if there are constants $M$ and $\alpha$ with $|f(t)| \le Me^{\alpha t}$ for all $t \ge 0$. It is piecewise continuous if each bounded interval contains only finitely many jumps of $f$, with one-sided limits at each jump, and $f$ is continuous elsewhere.

::: definition def:lsys-laplace (Laplace transform)
Let $f$ be piecewise continuous on $[0, \infty)$ and of exponential order $\alpha$. The **Laplace transform** of $f$ is the function
$$ F(s) = \mathcal{L}\{f\}(s) = \int_0^\infty e^{-st} f(t) \, dt \qquad (s > \alpha) . $$ {#eq:lsys-laplace}
:::

::: lean def:lsys-laplace
:::

The integral is an [[improper-integral]], and it converges absolutely for $s > \alpha$, since $|e^{-st}f(t)| \le Me^{-(s - \alpha)t}$ and $\int_0^\infty Me^{-(s - \alpha)t} \, dt = M/(s - \alpha)$. The same bound gives $|F(s)| \le M/(s - \alpha)$, so $F(s) \to 0$ as $s \to \infty$. The transform is linear: $\mathcal{L}\{af + bg\} = aF + bG$.

::: example ex:lsys-laplace-table (The first transforms)
1. For $f = e^{at}$ with a complex $a$, $F(s) = \int_0^\infty e^{-(s - a)t} \, dt = \dfrac{1}{s - a}$ for $s > \operatorname{Re} a$. With $a = 0$, $\mathcal{L}\{1\} = 1/s$.
2. With $a = \pm ib$ and linearity, $\mathcal{L}\{\cos bt\} = \frac12\big(\frac{1}{s - ib} + \frac{1}{s + ib}\big) = \dfrac{s}{s^2 + b^2}$ and $\mathcal{L}\{\sin bt\} = \dfrac{b}{s^2 + b^2}$, for $s > 0$.
3. For $f = t^n$, integration by parts gives $\mathcal{L}\{t^n\} = \frac{n}{s}\mathcal{L}\{t^{n-1}\}$, so $\mathcal{L}\{t^n\} = \dfrac{n!}{s^{n+1}}$ for $s > 0$.
4. The shift rule: $\mathcal{L}\{e^{at}f\}(s) = F(s - a)$, directly from the definition. So $\mathcal{L}\{t^n e^{at}\} = n!/(s - a)^{n + 1}$.
:::

## Derivatives become products

::: theorem thm:lsys-laplace-derivative (The transform of a derivative)
Let $f$ be continuous on $[0, \infty)$ and of exponential order $\alpha$, and let $f'$ be piecewise continuous and of exponential order. Then for $s > \alpha$,
$$ \mathcal{L}\{f'\}(s) = sF(s) - f(0) . $$ {#eq:lsys-laplace-derivative}
:::

::: proof
Let $T > 0$, and let $t_1 < \dots < t_k$ be the jumps of $f'$ in $(0, T)$. On each interval between them $f$ is continuously differentiable, and integration by parts on each piece gives
$$ \int_0^T e^{-st}f'(t) \, dt = \Big[e^{-st}f(t)\Big]_0^T + s\int_0^T e^{-st}f(t) \, dt , $$
since $f$ is continuous, so the boundary terms at the jumps cancel. Now $|e^{-sT}f(T)| \le Me^{-(s - \alpha)T} \to 0$ as $T \to \infty$. Let $T \to \infty$: the left side tends to $\mathcal{L}\{f'\}(s)$, and the right side to $-f(0) + sF(s)$.
:::

Applied twice, the theorem gives $\mathcal{L}\{f''\} = s^2F - sf(0) - f'(0)$, when $f$ and $f'$ are continuous, and in general
$$ \mathcal{L}\{f^{(n)}\} = s^n F(s) - s^{n-1}f(0) - s^{n-2}f'(0) - \dots - f^{(n-1)}(0) . $$
So the transform of $p(D)y$ is $p(s)Y(s)$ minus a polynomial in $s$ made of the initial values.

To go back from $Y$ to $y$ we need that the transform is one to one. We state this without proof: if two continuous functions of exponential order have the same transform for all large $s$, they are equal. With it, a table of transforms read backward gives the solution.

::: example ex:lsys-laplace-solve (An initial value problem)
Solve $y'' + 3y' + 2y = 1$ with $y(0) = y'(0) = 0$. The solution is of exponential order by @thm:lsys-variation-constants and @eq:lsys-exp-bound, so we can transform both sides:
$$ s^2Y + 3sY + 2Y = \frac{1}{s}, \qquad Y(s) = \frac{1}{s(s + 1)(s + 2)} = \frac{1/2}{s} - \frac{1}{s + 1} + \frac{1/2}{s + 2} , $$
by partial fractions. The table gives $y(t) = \frac12 - e^{-t} + \frac12 e^{-2t}$. It has $y(0) = 0$, $y'(0) = 0$, and $y \to \frac12$, the equilibrium of the forced equation.
:::

The method does in one step what @sec:lsys-order-n did in three: the homogeneous solutions, a particular solution and the fitting of the initial values. The work moves into the partial fractions of a rational function. The roots of its denominator are the roots of the characteristic polynomial and of the denominator of $G$.

## Convolution

::: proposition prop:lsys-convolution (Transform of a convolution)
Let $f$ and $g$ be piecewise continuous of exponential order $\alpha$, and let
$$ (f * g)(t) = \int_0^t f(t - u)g(u) \, du . $$
Then $f * g$ is of exponential order $\alpha'$ for every $\alpha' > \alpha$, and $\mathcal{L}\{f * g\}(s) = F(s)G(s)$ for $s > \alpha$.
:::

::: proof
With $|f|, |g| \le Me^{\alpha t}$, we get $|(f * g)(t)| \le M^2 te^{\alpha t}$, which is at most a constant times $e^{\alpha' t}$ for $\alpha' > \alpha$. For $s > \alpha$, write $F(s)G(s)$ as the double integral of $e^{-s(v + u)}f(v)g(u)$ over the quarter plane $u, v \ge 0$, and put $t = u + v$. The new region is $0 \le u \le t$, and Fubini's theorem (@thm:fubini-region, on the triangles $t \le T$, followed by $T \to \infty$) gives
$$ F(s)G(s) = \int_0^\infty e^{-st} \int_0^t f(t - u)g(u) \, du \, dt = \mathcal{L}\{f * g\}(s) . $$
The exchange of the order is allowed because the integral of $|e^{-s(u+v)}f(v)g(u)|$ is at most $M^2/(s - \alpha)^2$.
:::

For the equation $p(D)y = g$ with zero initial values, $p(s)Y(s) = G(s)$, so
$$ Y(s) = H(s)G(s), \qquad H(s) = \frac{1}{p(s)} . $$ {#eq:lsys-transfer}
The function $H$ is the [transfer function]{.idx} of the equation, and its inverse transform $h$ is the [impulse response]{.idx}. By @prop:lsys-convolution the solution is $y = h * g$, an integral of the force against the impulse response. This is variation of constants again: for the system $\mathbf{x}' = A\mathbf{x} + \mathbf{b}$, the transform of $e^{tA}$ is $(sI - A)^{-1}$ for large $s$, and the integral in @eq:lsys-variation is the convolution of $e^{tA}$ with $\mathbf{b}$. On the imaginary axis, $H(i\omega)$ is the complex amplitude $Y$ of @ex:lsys-forced-spring, and $|H(i\omega)|$ is the resonance curve.

## A step input

The [unit step]{.idx} $u(t)$ is $0$ for $t < 0$ and $1$ for $t \ge 0$; a battery switched on at $t = 0$ gives the voltage $E\,u(t)$. Take the circuit @eq:lsys-rlc with $L = 1$, $R = 0.5$, $C = 1$ and $E = 1$, at rest at $t = 0$. With $q(0) = q'(0) = 0$,
$$ (s^2 + 0.5s + 1)Q(s) = \frac{1}{s}, \qquad Q(s) = \frac{1}{s} - \frac{s + 0.5}{s^2 + 0.5s + 1} . $$
Complete the square, $s^2 + 0.5s + 1 = (s + 0.25)^2 + \beta^2$ with $\beta = \sqrt{15}/4 \approx 0.968$, and use the shift rule:
$$ q(t) = 1 - e^{-t/4}\Big(\cos \beta t + \frac{1}{4\beta}\sin \beta t\Big) . $$ {#eq:lsys-rlc-step}
The charge rises past its final value $1$, falls back below it, and settles, as @fig:lsys-laplace-step shows. The first maximum is at $\beta t = \pi$, where $q = 1 + e^{-\pi/(4\beta)} \approx 1.44$. The overshoot of $44$ percent is the price of the small resistance.

::: figure fig:lsys-laplace-step {fig=n4-lsys-laplace-step width=0.8}
The step input $E\,u(t)$ with $E = 1$ (dashed) and the charge $q(t)$ of the RLC circuit with $L = 1$, $R = 0.5$ and $C = 1$ (solid). The charge overshoots to $1.44$ at $t = \pi/\beta \approx 3.24$ and settles at $1$ with oscillations that decay like $e^{-t/4}$.
:::

::: pitfall pit:lsys-laplace-initial
The transform starts at $t = 0$, and @eq:lsys-laplace-derivative takes $f(0)$ from the right. A problem with initial values at another time $t_0$ needs the shift $t \mapsto t - t_0$ first. And the transform sees nothing of $f$ for $t < 0$: two functions that agree on $[0, \infty)$ have the same transform.
:::

::: check chk:lsys-laplace
1. Find $\mathcal{L}\{e^{-t}\cos 2t\}$.
2. Solve $y' + y = 1$ with $y(0) = 0$ by the transform.
3. What is the transfer function of $y'' + 4y = g$, and what is the impulse response?
:::
