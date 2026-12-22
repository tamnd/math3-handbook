---
title: Focus and decay
---

## Radial data

Let $n = 3$, $c = 1$, and let $g$ and $h$ depend only on $|x|$. We write $g(x) = \gamma(|x|)$ and $h(x) = \eta(|x|)$ with even functions $\gamma$ and $\eta$ on $\mathbb{R}$. They are $\gamma(s) = g(se_1)$ and $\eta(s) = h(se_1)$, so they are as smooth as $g$ and $h$. If $R$ is a rotation, $u(Rx, t)$ is a solution with the same data. So $u$ is radial too, and for $r = |x|$ the mean of $u(\cdot, t)$ over $\partial B(0, r)$ is $u(x, t)$. @cor:pwv-string and d'Alembert's formula give for $r = |x| > 0$
$$ u(x, t) = \frac{(r + t) \gamma(r + t) + (r - t) \gamma(r - t)}{2r} + \frac{1}{2r} \int_{r - t}^{r + t} s \, \eta(s) \, ds . $$ {#eq:pwv-radial}

Away from the origin this is a sum of two waves with the factor $\frac1r$. The wave that runs to the center grows like $\frac1r$.

::: proposition prop:pwv-focus (Loss of one derivative at a focus) {lean="none: needs Kirchhoff's formula with radial data, which Mathlib does not have"}
Consider $u_{tt} = \Delta u$ in $\mathbb{R}^3$ with radial data.

1. If $g(x) = \gamma(|x|)$ is of class $C^3$ and $h(x) = \eta(|x|)$ of class $C^2$, then $u(0, t) = \gamma(t) + t \gamma'(t) + t \eta(t)$ for $t \ge 0$.
2. For each $\varepsilon > 0$ there is a radial function $g \in C^\infty(\mathbb{R}^3)$ with $g = 0$ for $|x| \ge 2$ and $\sup |g| \le \varepsilon$, whose solution with $h = 0$ has $u(0, 1) = \frac1\varepsilon$.
3. Let $g(x) = (1 - |x|^2)^{5/2}$ for $|x| \le 1$, $g(x) = 0$ for $|x| > 1$, and $h = 0$. Then $g$ is of class $C^2$ on $\mathbb{R}^3$, but no function of class $C^2$ on $\mathbb{R}^3 \times [0, 1]$ solves the equation with these data.
:::

::: proof
*Part 1.* The means over $\partial B(0, t)$ are $M_g(0, t) = \gamma(t)$ and $M_h(0, t) = \eta(t)$. Put this into @eq:pwv-kirchhoff.

*Part 2.* Let $\chi \ge 0$ be an even function of class $C^\infty$ on $\mathbb{R}$ with $\chi \le 1$, $\chi(1) = 1$ and $\chi(s) = 0$ unless $\frac12 < |s| < \frac32$. Let $\gamma(s) = \varepsilon \chi(s) \sin \frac{s - 1}{\varepsilon^2}$ for $s \ge 0$. Then $g(x) = \gamma(|x|)$ is smooth, since it is $0$ near the origin. We have $\gamma(1) = 0$ and $\gamma'(1) = \varepsilon \cdot \frac{1}{\varepsilon^2} = \frac1\varepsilon$. By part 1, $u(0, 1) = \frac1\varepsilon$.

*Part 3.* The function $\max(0, s)^{5/2}$ is of class $C^2$ on $\mathbb{R}$, and $g$ is its composition with $1 - |x|^2$. So $g \in C^2$. Suppose that $u$ is a solution of class $C^2$ on $\mathbb{R}^3 \times [0, 1]$. By @cor:pwv-string the function $v = rM_u(0, r, t)$ is of class $C^2$ with $v(r, 0) = r\gamma(r)$ and $v_t(r, 0) = 0$. So d'Alembert's formula holds for $v$, and for $t < 1$
$$ u(0, t) = v_r(0, t) = \frac{d}{dt} \big( t \gamma(t) \big) = \frac{d}{dt} \Big( t (1 - t^2)^{5/2} \Big) = (1 - t^2)^{3/2} (1 - 6t^2) . $$
As $t \to 1$, the second derivative of the right side behaves like $-15 (1 - t^2)^{-1/2}$ and is not bounded. This contradicts $u \in C^2(\mathbb{R}^3 \times [0, 1])$.
:::

By part 2 no bound $\sup_x |u(x, t)| \le C(t) \sup |g|$ can hold in $\mathbb{R}^3$. The term $t \sup|\nabla g|$ in @eq:pwv-kirchhoff-bound is needed. On a line $\sup |g|$ was enough, by @eq:pwv-stability. Part 3 shows that the class $C^3$ in @thm:pwv-kirchhoff cannot be replaced by $C^2$. Away from the center, @eq:pwv-radial has no derivative of the data: the loss happens where the wave meets itself.

::: example ex:pwv-focus (A shell that runs to its center)
Let $h = 0$, and let $\gamma(s) = \big( 1 - (s - 3)^2 \big)^4$ for $2 \le s \le 4$ and $\gamma = 0$ at the other $s \ge 0$. The data are a shell of radius $3$ with the largest value $1$. It is of class $C^3$, since $\gamma$ and three derivatives are $0$ at $s = 2$ and $s = 4$. The shell splits into two halves, one that runs outward and one that runs inward.

At $t = 1.5$ the inner shell has the radius $1.5$. Its strength is $\frac12 \cdot \frac{3}{1.5} = 1$ there. At the center the solution is $u(0, t) = \gamma(t) + t\gamma'(t)$. It is $0$ up to $t = 2$, then grows to $5.62$ at $t = 2.667$, falls to $-5.96$ at $t = 3.414$, and is $0$ from $t = 4$ on. The derivative $\gamma'$ makes the values large.

For $t > 4$ the wave runs outward. For $r < t$ the second term in @eq:pwv-radial is $-\frac{(t - r)\gamma(t - r)}{2r}$, since $\gamma$ is even. So the inner shell comes out of the focus with the opposite sign. At $t = 5$ it has the value $-\frac{3}{2 \cdot 2} = -0.75$ at $r = 2$, and the outer shell has $\frac{3}{2 \cdot 8} = 0.1875$ at $r = 8$ (@fig:pwv-focus).
:::

::: figure fig:pwv-focus {fig=n9-pwv-focus width=0.95}
The radial wave of @ex:pwv-focus against the distance $r$ from the center, (a) before the focus at $t = 1.5$, (b) near the focus at $t = 2.667$, (c) after it at $t = 5$. The dashed curve in (a) is the start $\gamma$.
:::

## Decay

After the focus the wave spreads over larger and larger spheres. Its energy is the integral of $\frac12 (u_t^2 + |\nabla u|^2)$, and Chapter 8 shows that it does not change. The energy sits in a shell of fixed width with an area near $4\pi t^2$. So one expects that $u$ falls like $\frac1t$. Kirchhoff's formula proves it, with a constant.

::: proposition prop:pwv-decay (Decay in three dimensions) {lean="none: needs Kirchhoff's formula and surface integrals on spheres, which Mathlib does not have"}
Let $g \in C^3(\mathbb{R}^3)$ and $h \in C^2(\mathbb{R}^3)$ be $0$ outside the ball $B(0, a)$. Let $|g| \le A$, $|\nabla g| \le A_1$ and $|h| \le B$ on $\mathbb{R}^3$. Then for all $x \in \mathbb{R}^3$ and $t > 0$
$$ |u(x, t)| \le \frac at \big( A + aA_1 + aB \big) . $$ {#eq:pwv-decay}
The power of $t$ is the best one: if $g = 0$ and $h(x) = \eta(|x|) \ge 0$ is not $0$ everywhere, then $u(x, t) = \frac{1}{2t} \int_0^a s \, \eta(s) \, ds > 0$ for $|x| = t \ge \frac a2$.
:::

The idea is that a sphere of any radius has an area of at most $4\pi a^2$ inside the ball $B(0, a)$. In @eq:pwv-kirchhoff-surface this area is divided by $4\pi t^2$, and one factor $t$ comes back with $\nabla g$ and $h$. @exr:pwv-decay asks for the proof.

The bound is for the largest value over all $x$. At a fixed point $x$ the solution is $0$ after the time $|x| + a$, by Huygens' principle.

::: check chk:pwv-focus
1. Let $g = 0$ and $h(x) = |x|^2$. Find $u(x, t)$ from @eq:pwv-radial.
2. In @ex:pwv-focus, why is $u(0, t) = 0$ for $t \ge 4$?
3. Use @prop:pwv-decay for data with $a = 1$, $A = 0$ and $B = 1$. Compare the bound at $t = 5$ with the value in @ex:pwv-sound.
:::
