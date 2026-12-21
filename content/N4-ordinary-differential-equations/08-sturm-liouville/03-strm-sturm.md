---
title: The theorems of Sturm
---

For a fixed $\lambda$ the equation $-(p y')' + q y = \lambda w y$ is $(p y')' + Q y = 0$ with $Q = \lambda w - q$. In 1836 Sturm studied the zeros of its solutions without solving it. His results compare two equations: a larger coefficient $Q$ makes the solutions oscillate faster. This section proves the comparison theorem and the separation theorem, and applies them to the spacing of zeros. In this section $p$ is of class $C^1$ with $p > 0$, and $Q$ is continuous, on an interval $J$.

## Zeros are simple

Let $y \ne 0$ solve $(p y')' + Q y = 0$ on $J$. If $y(t_0) = 0$, then $y'(t_0) \ne 0$, since otherwise $y = 0$ by the uniqueness of the initial value problem. So every zero is simple: $y$ changes its sign there. The zeros have no accumulation point in $J$. If $t_n \to t_0$ in $J$ were distinct zeros, then $y(t_0) = 0$ by continuity, and $y'(t_0) = \lim \big( y(t_n) - y(t_0) \big) / (t_n - t_0) = 0$, which is false. Hence a compact interval contains only finitely many zeros, and each zero $t_1$ that is not the last one has a next zero $t_2$, with $y \ne 0$ on $(t_1, t_2)$. We call $t_1$ and $t_2$ consecutive zeros.

## The comparison theorem

::: theorem thm:strm-comparison (Sturm comparison theorem)
Let $p$ be of class $C^1$ with $p > 0$, and let $Q_1 \le Q_2$ be continuous on $J$. Let $u \ne 0$ solve $(p u')' + Q_1 u = 0$, with consecutive zeros $t_1 < t_2$ in $J$, and let $v$ solve $(p v')' + Q_2 v = 0$. Then $v$ has a zero in $(t_1, t_2)$, or $Q_1 = Q_2$ on $[t_1, t_2]$ and $v$ is a constant multiple of $u$.
:::

::: proof
Suppose that $v$ has no zero in $(t_1, t_2)$. After a change of sign of $u$ or $v$ we may assume $u > 0$ and $v > 0$ on $(t_1, t_2)$. Let $W = p \, (u' v - u v')$. As in @prop:strm-lagrange,
$$ W' = (p u')' v - u (p v')' = (Q_2 - Q_1) \, u v \ge 0 \quad \text{on } (t_1, t_2) , $$ {#eq:strm-picone}
so $W$ does not decrease on $[t_1, t_2]$. Since $u(t_1) = 0$ and $u > 0$ to the right of $t_1$, we have $u'(t_1) > 0$, and $W(t_1) = p(t_1) u'(t_1) v(t_1) \ge 0$. In the same way $u'(t_2) < 0$ and $W(t_2) = p(t_2) u'(t_2) v(t_2) \le 0$. A function that does not decrease, starts at a value $\ge 0$ and ends at a value $\le 0$ is $0$ on $[t_1, t_2]$. Then $W' = 0$, so $(Q_2 - Q_1) u v = 0$ on $(t_1, t_2)$, and $Q_1 = Q_2$ there since $u v > 0$. By continuity $Q_1 = Q_2$ on $[t_1, t_2]$. Now $u$ and $v$ solve the same equation, and their Wronskian $u' v - u v' = W / p$ is $0$, so $v$ is a multiple of $u$ by @prop:lvar-wronskian-zero.
:::

In the exceptional case $v = c u$ has the zeros $t_1$ and $t_2$ themselves. So in all cases $v$ has a zero in the closed interval $[t_1, t_2]$, which is the form in which Chapter 6 used the theorem. @fig:strm-comparison shows the simplest case. The function $\sin t$ solves $y'' + y = 0$ and has the consecutive zeros $0$ and $\pi$. Every solution $\sin(2t - \varphi)$ of $y'' + 4 y = 0$ has a zero in $(0, \pi)$, in fact one or two of them, since its zeros are $\pi/2$ apart.

::: figure fig:strm-comparison {fig=n4-strm-comparison width=1.0}
The solution $\sin t$ of $y'' + y = 0$ (solid) and the solution $\sin 2t$ of $y'' + 4 y = 0$ (dashed) on $[0, 2\pi]$. The second equation has the larger coefficient, and between two consecutive zeros of $\sin t$ each of its solutions has a zero.
:::

## The separation theorem

::: theorem thm:strm-separation (Sturm separation theorem)
Let $u$ and $v$ be linearly independent solutions of $(p y')' + Q y = 0$ on $J$. Between two consecutive zeros of $u$ there is exactly one zero of $v$.
:::

::: proof
@thm:strm-comparison with $Q_1 = Q_2 = Q$ gives a zero of $v$ in $(t_1, t_2)$, since $v$ is not a multiple of $u$. If $v$ had two zeros in $(t_1, t_2)$, the same theorem with the roles of $u$ and $v$ exchanged would give a zero of $u$ between them, which is false.
:::

So the zeros of two independent solutions alternate. @fig:strm-interlace shows two solutions of $y'' + (1 + t) y = 0$ on $[0, 10]$, an Airy equation after a shift of $t$. The solution $u$ with $u(0) = 0$, $u'(0) = 1$ has the zeros $0$, $2.16$, $3.74$, $5.09$, $6.31$, $7.43$, $8.48$ and $9.47$. The solution $v$ with $v(0) = 1$, $v'(0) = 0$ has the zeros $1.33$, $3.08$, $4.51$, $5.78$, $6.94$, $8.02$ and $9.03$, one in each gap. By @thm:lvar-abel their Wronskian $u v' - u' v$ is constant, here $-1$.

::: figure fig:strm-interlace {fig=n4-strm-interlace width=1.0}
The solutions $u$ (solid, $u(0) = 0$, $u'(0) = 1$) and $v$ (dashed, $v(0) = 1$, $v'(0) = 0$) of $y'' + (1 + t) y = 0$ on $[0, 10]$, with their zeros marked. The zeros of $u$ and $v$ alternate. The coefficient grows from $1$ to $11$, and the gaps between zeros shrink from $2.16$ to $0.99$.
:::

## The spacing of zeros

The comparison with the constant coefficient equation $y'' + c y = 0$, whose solutions $\sin\big( \sqrt{c} \, (t - t_1) \big)$ have zeros at the distance $\pi / \sqrt{c}$, gives bounds for the gaps.

::: example ex:strm-spacing (Bounds for the gaps)
Let $u \ne 0$ solve $u'' + Q u = 0$ with $0 < m \le Q \le M$ on $J$, and let $t_1 < t_2$ be consecutive zeros of $u$. Then
$$ \frac{\pi}{\sqrt{M}} \le t_2 - t_1 \le \frac{\pi}{\sqrt{m}} . $$
For the lower bound, apply @thm:strm-comparison to $u$ and to $v = \sin\big( \sqrt{M} (t - t_1) \big)$, which solves $v'' + M v = 0$. It gives a zero of $v$ in $(t_1, t_2)$, or $v$ is a multiple of $u$ and $t_2$ is a zero of $v$. The first zero of $v$ after $t_1$ is $t_1 + \pi / \sqrt{M}$, so $t_1 + \pi / \sqrt{M} \le t_2$. For the upper bound, $\sin\big( \sqrt{m} (t - t_1) \big)$ has the consecutive zeros $t_1$ and $t_1 + \pi / \sqrt{m}$, and the theorem with the roles exchanged gives a zero of $u$ in $(t_1, t_1 + \pi/\sqrt{m}]$. The first such zero is $t_2$.
:::

On a short interval around a point $t$ the coefficient $1 + t$ of @fig:strm-interlace is close to a constant, and the gaps there are close to $\pi / \sqrt{1 + t}$. On all of $[0, 10]$ the example gives $\pi / \sqrt{11} = 0.947 \le t_2 - t_1 \le \pi$, and the gaps $2.16, 1.58, 1.35, \dots, 0.99$ lie in this range.

Chapter 6 applied the comparison theorem to Bessel's equation in the normal form @eq:frob-bessel-normal, whose coefficient $1 + (\frac14 - \nu^2)/x^2$ is greater than $1$ for $\nu = 0$ and less than $1$ for $\nu = 1$. @fig:strm-bessel-zeros shows the result: the gaps between the zeros of $J_0$ are less than $\pi$, the gaps between the zeros of $J_1$ are greater than $\pi$, and both tend to $\pi$. The zeros of $J_0$ and $J_1$ alternate, as @ex:frob-interlace proved. The separation theorem does not give this, since $J_0$ and $J_1$ solve different equations.

::: figure fig:strm-bessel-zeros {fig=n4-strm-bessel-zeros width=1.0}
The functions $\sqrt{x} \, J_0$ (solid) and $\sqrt{x} \, J_1$ (dashed) on $[0, 20]$, with their zeros. The zeros of $J_0$ are $2.405, 5.520, 8.654, \dots$ with the gaps $3.115, 3.134, 3.138, \dots$ below $\pi$. The zeros of $J_1$ are $3.832, 7.016, 10.173, \dots$ with the gaps $3.184, 3.158, 3.150, \dots$ above $\pi$.
:::

## Oscillatory equations

::: definition def:strm-oscillatory (Oscillatory equation)
The equation $(p y')' + Q y = 0$ on $[t_0, \infty)$ is an **oscillatory equation** when one of its solutions $y \ne 0$ has infinitely many zeros. Otherwise it is nonoscillatory.
:::

::: lean def:strm-oscillatory
:::

By @thm:strm-separation, if one solution has infinitely many zeros, then every solution has, since each gap of the first solution holds a zero of the second. The zeros of an oscillatory solution tend to infinity, since a bounded interval holds only finitely many. If $Q \ge m > 0$ and $p = 1$, the equation is oscillatory by @ex:strm-spacing, with gaps at most $\pi / \sqrt{m}$. The borderline case is the Euler equation.

::: example ex:strm-kneser (The Euler equation decides)
The equation $y'' + \frac{c}{t^2} y = 0$ on $[1, \infty)$ has the solutions $t^r$ with $r (r - 1) + c = 0$, as in @ex:strm-euler. For $c > \frac14$ they are $\sqrt{t} \cos(\mu \ln t - \varphi)$ with $\mu = \sqrt{c - \frac14}$, which have infinitely many zeros. For $c \le \frac14$ they are $c_1 t^{r_1} + c_2 t^{r_2}$, or $\sqrt{t} (c_1 + c_2 \ln t)$ for $c = \frac14$, and each has at most one zero in $[1, \infty)$. Now let $y'' + Q y = 0$ with continuous $Q$. If $Q(t) \ge c / t^2$ for some $c > \frac14$ and all large $t$, the comparison theorem puts a zero of $y$ between each two zeros of the Euler solution, so the equation is oscillatory. If $Q(t) \le \frac{1}{4 t^2}$ for $t \ge 1$ and $y$ had two zeros $t_1 < t_2$, then the solution $\sqrt{t}$ of the Euler equation with $c = \frac14$ would have a zero in $[t_1, t_2]$, which is false. So then every solution has at most one zero in $[1, \infty)$.
:::

The test of Kneser in the example shows that the size of $Q$ against $\frac{1}{4 t^2}$ decides the oscillation, and not whether $Q$ is positive. The equation $y'' + \frac{1}{5 t^2} y = 0$ has a positive coefficient and is nonoscillatory. Bessel's equation in the form @eq:frob-bessel-normal has $Q \to 1$, and it is oscillatory for each $\nu$.

::: check chk:strm-sturm
1. Show that every solution of $y'' + (2 + \sin t) y = 0$ has a zero in each interval of length $\pi$.
2. Can a solution of $y'' + e^t y = 0$ have the zeros $0$ and $1$ and no zero between them?
3. Is $y'' + \frac{1}{t^2} y = 0$ on $[1, \infty)$ oscillatory?
:::
