---
title: Waves on a bounded set
---

A drum with a fixed rim gets a push. Can the same push lead to two different motions? The kinetic energy of a membrane is $\frac12 \int u_t^2 \, dx$, when the mass per area is $1$. The elastic energy is the work against the tension, $\frac12 c^2 \int |\nabla u|^2 \, dx$.

::: definition def:pne-wave-energy (Energy of a wave)
Let $u$ be a solution of $u_{tt} = c^2 \Delta u$ on $U$. The **energy of a wave** $u$ at the time $t$ is
$$ E(t) = \frac12 \int_U \big( u_t^2 + c^2 |\nabla u|^2 \big) \, dx . $$ {#eq:pne-energy}
The first part is the *kinetic energy* and the second part is the *potential energy*.
:::

::: lean def:pne-wave-energy
:::

We put $c = 1$, since $v(x, s) = u(x, \frac sc)$ has the speed $1$ (@eq:pwv-scale). Let $T > 0$. The problem is
$$ u_{tt} - \Delta u = f \ \text{ in } U \times (0, T] , \qquad u = b \ \text{ on } \partial U \times [0, T] , \qquad u = g , \ u_t = h \ \text{ at } t = 0 . $$ {#eq:pne-wave-problem}

::: theorem thm:pne-wave-uniqueness (Waves on a bounded set) {lean="none: needs the divergence theorem on a bounded domain for the energy identity, which Mathlib does not have"}
Let $U$ be bounded with a smooth boundary, and let $u$ be of class $C^2$ on $\bar U \times [0, T]$.

1. Let $u_{tt} = \Delta u$. If $u_t = 0$ on $\partial U \times [0, T]$, or $\partial_\nu u = 0$ there, then $E$ is constant.
2. There is at most one $u$ of this class that solves @eq:pne-wave-problem. The same holds with the condition $\partial_\nu u = b$ in place of $u = b$.
3. Let $u$ solve @eq:pne-wave-problem with $b = 0$. Then for $0 \le t \le T$
$$ \sqrt{2 E(t)} \le \sqrt{2 E(0)} + \int_0^t \lVert f(\cdot, s) \rVert \, ds \qquad \text{and} \qquad \lVert u(\cdot, t) \rVert \le \lVert g \rVert + \int_0^t \sqrt{2 E(s)} \, ds . $$ {#eq:pne-wave-bound}
:::

::: proof
The plan: compute $E'$ once with the source, and read off the three parts.

By @eq:pne-by-ut, with $\Delta u = u_{tt} - f$,
$$ E'(t) = \int_U u_t \, u_{tt} \, dx - \int_U u_t \, \Delta u \, dx + \int_{\partial U} u_t \, \partial_\nu u \, dS = \int_U u_t f \, dx + \int_{\partial U} u_t \, \partial_\nu u \, dS . $$ {#eq:pne-energy-rate}

*Part 1.* Here $f = 0$, and one factor of the boundary integral is $0$. So $E' = 0$.

*Part 2.* The difference $w$ of two solutions has $w_{tt} = \Delta w$ and $w = w_t = 0$ at $t = 0$. In the first case $w = 0$ on $\partial U$ for all $t$, so $w_t = 0$ there. In the second case $\partial_\nu w = 0$. By part 1 the energy of $w$ is constant, and it is $0$ at $t = 0$. So $w_t = 0$ in $U \times [0, T]$, and $w(x, t) = w(x, 0) = 0$.

*Part 3.* For $b = 0$ we have $u_t = 0$ on $\partial U$, so $E' = \int_U u_t f \, dx \le \sqrt{2E} \, \lVert f \rVert$. Let $\varepsilon > 0$. The function $\sqrt{2E + \varepsilon}$ is differentiable, also where $E = 0$, and its derivative is $E' (2E + \varepsilon)^{-1/2} \le \lVert f \rVert$. Integrate and let $\varepsilon \to 0$. For the second bound treat $\sqrt{\lVert u \rVert^2 + \varepsilon}$ in the same way, with $\frac{d}{dt} \lVert u \rVert^2 = 2 \int_U u \, u_t \, dx \le 2 \lVert u \rVert \sqrt{2E}$.
:::

Part 3 is the dependence on the data: small changes of $g$, $\nabla g$, $h$ and $f$ in the mean give small changes of $u$, $\nabla u$ and $u_t$ in the mean. Existence is another matter. A solution of this class needs conditions where the edge of $U$ meets $t = 0$, for example $g = b$ and $h = b_t$ on $\partial U$ (compare @prop:pwv-reflection). For $b = f = 0$ Chapter 7 builds solutions from eigenfunctions.

The formula @eq:pne-energy-rate is a balance. The source does the work $\int u_t f$, and the edge does the work $\int u_t \, \partial_\nu u$. Someone who shakes one end of a rope moves this end ($u_t \ne 0$) and pulls ($\partial_\nu u \ne 0$), and so the energy enters. A fixed end pulls but does not move, so it does no work. On all of $\mathbb{R}^n$, @prop:fpde-wave-energy proves with the Fourier transform that the energy is constant, for more general solutions.

If $u(x, t)$ is a solution, so is $u(x, T - t)$. So the state $(u, u_t)$ at one time determines the past as well as the future. For heat this is a much harder question (@sec:pne-backward).

::: check chk:pne-waves
1. A string on $(0, \pi)$ with fixed ends has $g = 2 \sin x$, $h = \sin 3x$ and $c = 1$. Compute its energy.
2. At an end with a spring, $\partial_\nu u = -\kappa u$ with $\kappa > 0$. Which quantity is constant now?
3. Can a wave on $U$ with $u = 0$ on $\partial U$ and $f = 0$ come to rest in a finite time?
:::
