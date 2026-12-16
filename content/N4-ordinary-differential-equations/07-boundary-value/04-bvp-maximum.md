---
title: Positivity and the maximum principle
---

The tents of @fig:bvp-green are positive: heat added anywhere in the rod raises the temperature everywhere. This section proves such statements for a class of equations by an argument about maxima, without a formula for the solution.

## The maximum principle

At an interior maximum of a $C^2$ function the first derivative is $0$ and the second is at most $0$. So a function with $y'' > 0$ on $(a, b)$ has no interior maximum, and takes its largest value at $a$ or at $b$. The theorem allows $y'' + p y' \ge 0$, with equality permitted.

::: theorem thm:bvp-maximum (The strong maximum principle)
Let $p$ be continuous on $[a, b]$, and let $y$ be of class $C^2$ on $[a, b]$ with
$$ y'' + p(t) \, y' \ge 0 \qquad \text{on } (a, b) . $$ {#eq:bvp-subsolution}
If $y$ takes its largest value $M$ on $[a, b]$ at a point $c \in (a, b)$, then $y = M$ on $[a, b]$.
:::

::: proof
Suppose that $y(c) = M$ for some $c \in (a, b)$ and that $y(d) < M$ for some $d$. We treat $d > c$; the case $d < c$ is the same with the roles of $a$ and $b$ exchanged and $\gamma$ replaced by $-\gamma$ below. Choose $\gamma > \max_{[a, b]} |p|$ and let
$$ z(t) = e^{\gamma (t - c)} - 1 . $$
Then $z(t) < 0$ for $t < c$, $z(c) = 0$, and
$$ z'' + p z' = \gamma \, (\gamma + p) \, e^{\gamma (t - c)} > 0 . $$
Choose $\varepsilon > 0$ so small that $w = y + \varepsilon z$ has $w(d) < M$. On $[a, d]$ we have $w(a) = y(a) + \varepsilon z(a) < M$, since $y(a) \le M$ and $z(a) < 0$, and $w(c) = M$. So the largest value of $w$ on $[a, d]$ is at least $M$, and it is taken at a point $t_1 \in (a, d)$, where $w'(t_1) = 0$ and $w''(t_1) \le 0$. But at $t_1$
$$ w'' + p w' = (y'' + p y') + \varepsilon (z'' + p z') > 0 , $$
while $w'' + p w' = w''(t_1) \le 0$. This contradiction shows that $y(d) = M$ for each $d$.
:::

The theorem is the **strong maximum principle**. It needs no smallness condition: $p$ can be any continuous function. Applied to $-y$, the theorem says that a solution of $y'' + p y' \le 0$ has no interior minimum unless it is constant. A term $q y$ with $q \le 0$ can be added. Let $y'' + p y' + q y \ge 0$ with $q \le 0$, and let $y$ have a positive largest value at an interior point. On the interval around that point where $y > 0$ we have $y'' + p y' \ge -q y \ge 0$, and the theorem makes $y$ constant there and then on all of $[a, b]$. For $q > 0$ the statement fails: $y = \sin t$ solves $y'' + y = 0$ on $[0, \pi]$ and has its maximum $1$ at $\frac{\pi}{2}$ (@exr:bvp-maximum-q).

## The sign of the Green's function

We use the theorem for the Dirichlet problem in the physical form $-y'' + q y = g$ with $q \ge 0$, as in the rod with a heat loss through its sides.

::: proposition prop:bvp-green-sign (Comparison and the sign of the Green's function)
Let $q \ge 0$ and $g$ be continuous on $[a, b]$.

1. If $v$ and $w$ are of class $C^2$ with $-v'' + q v \le -w'' + q w$ on $(a, b)$, $v(a) \le w(a)$ and $v(b) \le w(b)$, then $v \le w$ on $[a, b]$.
2. The problem $-y'' + q y = g$, $y(a) = y(b) = 0$ has exactly one solution for each $g$, and its Green's function satisfies $G \ge 0$ on $[a, b]^2$.
3. If $g \ge 0$, then the solution $y$ satisfies $y \ge 0$.
:::

::: proof
For the first part let $e = v - w$, so $-e'' + q e \le 0$ and $e \le 0$ at $a$ and $b$. Suppose that $e$ has a positive largest value at some point $c$; then $c$ is interior. Let $(\alpha, \beta)$ be the largest open interval around $c$ on which $e > 0$. At its ends $e = 0$: an end inside $(a, b)$ is a zero of $e$ by continuity, and at $a$ or $b$ we have $e \le 0$ and $e \ge 0$ by continuity. On $(\alpha, \beta)$ we have $e'' \ge q e \ge 0$, so @thm:bvp-maximum with $p = 0$ on $[\alpha, \beta]$ makes $e$ constant there, equal to $e(c) > 0$. This contradicts $e(\alpha) = 0$.

If $y$ solves the homogeneous problem, the first part with $(v, w) = (y, 0)$ and with $(v, w) = (0, y)$ gives $y = 0$. So @thm:bvp-alternative gives exactly one solution, and @thm:bvp-green gives the Green's function. If $g \ge 0$, the first part with $(v, w) = (0, y)$ gives $y \ge 0$, which is the third part. Suppose $G(t_0, s_0) < 0$ for some point of the square. Then $G(t_0, s) < 0$ for $s$ in an interval $J$ around $s_0$ by continuity. Let $g \ge 0$ be a continuous function that is positive on a smaller interval inside $J$ and $0$ outside $J$. Then $y(t_0) = \int_J G(t_0, s) g(s) \, ds < 0$, against the third part. So $G \ge 0$.
:::

A function $v$ with $-v'' + q v \le g$ and $v \le 0$ at both ends is a subsolution, and a function $w$ with $-w'' + q w \ge g$ and $w \ge 0$ at the ends is a supersolution. The first part of the proposition gives $v \le y \le w$ for the solution $y$. One gets bounds for $y$ without solving anything.

::: example ex:bvp-sub-super (Bounds for the rod)
For $-u'' = 1$ on $[0, 1]$ with $u(0) = u(1) = 0$, the function $v = 0.09 \sin \pi t$ has $-v'' = 0.09 \pi^2 \sin \pi t \le 0.89 < 1$ and $v = 0$ at the ends, so it is a subsolution. The function $w = 0.6 \big( t (1 - t) + 0.1 \big)$ has $-w'' = 1.2 \ge 1$ and $w = 0.06 \ge 0$ at the ends, so it is a supersolution. Hence
$$ 0.09 \sin \pi t \le u(t) \le 0.6 \big( t(1 - t) + 0.1 \big) , $$
which @fig:bvp-maximum confirms with $u = \frac12 t (1 - t)$.
:::

::: figure fig:bvp-maximum {fig=n4-bvp-maximum width=1.0}
A subsolution $v = 0.09 \sin \pi t$ (dashed) and a supersolution $w = 0.6 (t(1 - t) + 0.1)$ (dotted) of $-u'' = 1$ on $[0, 1]$ with $u(0) = u(1) = 0$. The solution $u = \frac12 t(1 - t)$ (solid) lies between them, as @prop:bvp-green-sign predicts.
:::

A supersolution of a simple form gives a bound that we use twice later. Let $q \ge 0$, let $-y'' + q y = g$ with $y(a) = y(b) = 0$, and let $|g| \le K$. The function $w = \frac{K}{2} (t - a)(b - t)$ has $-w'' = K$ and $q w \ge 0$, so $-w'' + q w \ge \pm g$, and $w = 0$ at the ends. The proposition, applied to $y$ and to $-y$, gives
$$ |y(t)| \le \frac{K}{2} (t - a)(b - t) \le \frac{K (b - a)^2}{8} . $$ {#eq:bvp-max-bound}
The same reasoning on a grid will give the error bound for finite differences in @sec:bvp-numerics.

::: check chk:bvp-maximum
1. Give a function $y$ with $y'' \ge 0$ on $(-1, 1)$ that has an interior minimum. Why does this not contradict @thm:bvp-maximum?
2. Show that the solution of $-y'' + e^t y = 1$ on $[0, 1]$ with $y(0) = y(1) = 0$ satisfies $0 \le y \le \frac18$.
3. Where in the proof of @thm:bvp-maximum is $\gamma > \max |p|$ used?
:::
