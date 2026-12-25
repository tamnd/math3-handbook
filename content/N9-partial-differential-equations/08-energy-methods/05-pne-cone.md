---
title: Finite speed
---

A lamp flashes at a distance of $300$ meters. For a microsecond nobody here can know it. Kirchhoff's formula shows this in $\mathbb{R}^3$, and the energy shows it in every dimension. The idea is to measure the energy in a ball that shrinks with the speed $1$. No wave is fast enough to enter it from outside.

## The energy in a cone

Let $x_0 \in \mathbb{R}^n$ and $t_0 > 0$. The *backward cone* with the tip $(x_0, t_0)$ is the set of all $(x, t)$ with $0 \le t \le t_0$ and $|x - x_0| \le t_0 - t$. We write $B_r$ for the open ball with the center $x_0$ and the radius $r$. The energy of $u$ in the slice at the time $t$ is
$$ e(t) = \frac12 \int_{B_{t_0 - t}} \big( u_t^2 + |\nabla u|^2 \big) \, dx , \qquad 0 \le t \le t_0 . $$ {#eq:pne-cone-energy}

::: theorem thm:pne-cone (Finite speed by energy) {lean="none: needs the divergence theorem on a truncated cone for the energy identity, which Mathlib does not have"}
Let $n \ge 1$, let $\Omega \subseteq \mathbb{R}^n$ be open with $\bar B_{t_0} \subset \Omega$, and let $u$ be of class $C^2$ on $\Omega \times [0, t_0]$. Let $u_{tt} = \Delta u$ hold in the backward cone.

1. The function $e$ does not increase. For $0 < t < t_0$
$$ e'(t) = -\frac12 \int_{\partial B_{t_0 - t}} \big( u_t^2 + |\nabla u|^2 - 2 u_t \, \partial_\nu u \big) \, dS \le 0 . $$ {#eq:pne-cone-rate}
2. If $u = u_t = 0$ on $\bar B_{t_0}$ at $t = 0$, then $u = 0$ in the whole cone.
:::

::: proof
The plan: the ball shrinks, which takes out the energy at its edge, and energy flows in through the edge, but never more than that.

*Part 1.* Let $q = \frac12 (u_t^2 + |\nabla u|^2)$, and for $0 < t < t_0$ and $0 < r \le t_0$ let $\Phi(r, t) = \int_{B_r} q(x, t) \, dx$. By polar coordinates (@thm:cvar-polar) $\Phi(r, t)$ is the integral over $0 < s < r$ of $\int_{\partial B_s} q \, dS$, which is continuous in $s$. So $\partial_r \Phi = \int_{\partial B_r} q \, dS$. By @thm:mct-parameter-derivative $\partial_t \Phi = \int_{B_r} q_t \, dx$. Both are continuous in $(r, t)$. In the cone
$$ q_t = u_t \, u_{tt} + \nabla u \cdot \nabla u_t = u_t \, \Delta u + \nabla u \cdot \nabla u_t = \operatorname{div} ( u_t \nabla u ) . $$ {#eq:pne-local-balance}
Since $e(t) = \Phi(t_0 - t, t)$, the chain rule and the divergence theorem in the ball give
$$ e'(t) = -\int_{\partial B_{t_0 - t}} q \, dS + \int_{\partial B_{t_0 - t}} u_t \, \partial_\nu u \, dS , $$
which is @eq:pne-cone-rate. The integrand there is not negative, because
$$ 2 |u_t \, \partial_\nu u| \le 2 |u_t| \, |\nabla u| \le u_t^2 + |\nabla u|^2 . $$ {#eq:pne-flux}
So $e' \le 0$ on $(0, t_0)$. The derivatives of $u$ are continuous up to $t = 0$ and $t = t_0$, so $e$ is continuous on $[0, t_0]$, and it does not increase there.

*Part 2.* Here $\nabla u = 0$ and $u_t = 0$ on $B_{t_0}$ at $t = 0$, so $e(0) = 0$. Since $0 \le e(t) \le e(0)$, we get $u_t = 0$ in the cone. If $(x, t)$ is in the cone, then so is $(x, s)$ for $0 \le s \le t$. Hence $u(x, t) = u(x, 0) + \int_0^t u_t(x, s) \, ds = 0$.
:::

@fig:pne-cone shows this balance. The vector $-u_t \nabla u$ is the flow of energy. Its size is at most the density $q$, so energy moves at most with the speed $1$. What leaves the ball is not lost: it is outside. In the example of the figure $e$ falls in two steps, since $g'^2$ has two humps, one on each side of $x = 0$. They cross the edge one after the other, and at $t = \frac12$ one half of the energy has left.

::: figure fig:pne-cone {fig=n9-pne-cone width=0.95}
(a) The backward cone for $n = 1$, with the tip $(0, 1)$. The slices shrink with the speed $1$, and energy can leave through the edge but not enter. (b) The energy $e(t)$ in the slices for $u = \frac12 (g(x + t) + g(x - t))$ with $g(x) = e^{-10x^2}$, divided by $e(0)$. For comparison, the energy in the fixed interval $(-1, 1)$, on the same scale.
:::

::: definition def:pne-finite-speed (Finite speed of propagation) {lean="none: an informal name for the property that waves move with at most a speed, not a definition to state"}
An equation of evolution has **finite speed of propagation** if there is a number $c$ with this property. For all $x_0$ and $t_0 > 0$, two solutions with the same data in the ball $|x - x_0| \le c \, t_0$ have the same value at $(x_0, t_0)$.
:::

The difference of two $C^2$ solutions of $u_{tt} = \Delta u$ satisfies part 2 of the theorem, so the wave equation has finite speed, with $c = 1$ in our units (@fig:pne-influence). For the heat equation there is no such $c$, even among bounded solutions (@def:pht-infinite-speed). For data that differ in the ball, part 1 compares the two solutions: the energy of the difference in $B_{t_0 - t}$ is at most its energy in $B_{t_0}$ at the start.

::: figure fig:pne-influence {fig=n9-pne-influence width=0.95}
Two solutions of $u_{tt} = u_{xx}$ that start at rest, at the times $t = 0$, $0.4$ and $0.8$. The first starts with $g(x) = e^{-8x^2}$ and the second with $g(x) + 0.7 \, \beta(x)$. Here $\beta(x) = \big( 1 - 4 (x - \frac32)^2 \big)^3$ for $1 < x < 2$ and $\beta = 0$ elsewhere. The data agree for $|x| \le 1$, and the solutions agree for $|x| \le 1 - t$, the shaded part.
:::

::: corollary cor:pne-support (Waves with compact support) {lean="none: needs the energy inequality on cones for the wave equation, which Mathlib does not have"}
Let $u$ be a $C^2$ solution of $u_{tt} = \Delta u$ on $\mathbb{R}^n \times [0, T]$, and let $u = u_t = 0$ for $|x| > R$ at $t = 0$. Then $u(x, t) = 0$ for $|x| > R + t$, and the energy $E(t)$ over $\mathbb{R}^n$ is finite and constant.
:::

::: proof
If $|x| > R + t$, the closed ball with the center $x$ and the radius $t$ contains no point with $|y| \le R$. So part 2 of the theorem gives $u(x, t) = 0$. Let $U$ be the ball $|x| < R + T + 1$. Near $\partial U$ we have $u = 0$ for all $t$, so @eq:pne-wave-energy gives $E' = 0$.
:::

## The Cauchy problem in three dimensions

::: corollary cor:pne-wave-r3 (The Cauchy problem for the wave equation in $\mathbb{R}^3$) {lean="none: needs Kirchhoff's formula and the energy inequality on cones, which Mathlib does not have"}
Let $T > 0$. Let $X$ be the set of all pairs $(g, h)$ with $g \in C^3(\mathbb{R}^3)$, $h \in C^2(\mathbb{R}^3)$ and $g$, $\nabla g$, $h$ bounded, with the distance
$$ \sup |g - \tilde g| + \sup |\nabla g - \nabla\tilde g| + \sup |h - \tilde h| . $$ {#eq:pne-distance}
Let $Y$ be the set of the bounded functions of class $C^2$ on $\mathbb{R}^3 \times [0, T]$, with the distance $\sup |u - \tilde u|$. Then the problem $u_{tt} = \Delta u$, $u(\cdot, 0) = g$, $u_t(\cdot, 0) = h$ is well posed in the sense of @def:pcl-well-posed. Its solution is Kirchhoff's formula, and the distance of two solutions in $Y$ is at most $\max(1, T)$ times the distance of their data.
:::

::: proof
*Existence.* By @thm:pwv-kirchhoff formula @eq:pwv-kirchhoff gives a solution of class $C^2$. It is bounded by @eq:pwv-kirchhoff-bound: $|u(x, t)| \le \sup |g| + t \sup |\nabla g| + t \sup |h|$.

*Uniqueness.* The difference of two solutions has the data $0$. For $0 < t_0 \le T$ part 2 of @thm:pne-cone gives that it is $0$ at $(x_0, t_0)$, for each $x_0$.

*Dependence on the data.* The equation is linear. So $u - \tilde u$ is the solution for $(g - \tilde g, h - \tilde h)$, and the bound applies to it with $t \le T$.
:::

This is the third part of the milestone of this book, after the ball and the Cauchy problem for heat. The uniqueness here needs no bound for $u$ at infinity. For heat such a bound is necessary (@thm:pht-tychonoff). The cone makes the difference: what happens far away has no time to arrive.

::: check chk:pne-cone
1. Let $u_{tt} = 4 \Delta u$ in $\mathbb{R}^2$. On which set must two sets of data agree so that the solutions agree at $((0, 0), 3)$?
2. Let $n = 1$. Show that $e' = 0$ for all $t$ in @eq:pne-cone-rate only if $u$ is constant in the cone.
3. A $C^2$ wave in $\mathbb{R}^n$ has $h = 0$ and $g = 5$ for $|x| \le 2$. What is $u(0, t)$ for $t \le 2$?
:::
