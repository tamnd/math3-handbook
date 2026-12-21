---
title: Conservative systems
---

A particle on a line feels a force that depends only on its position. Newton's law gives $x'' = F(x)$, and such an equation has a first integral, its energy. The level curves of the energy are the orbits, so the whole portrait follows from the graph of one function of one variable.

::: definition def:phpl-conservative (Conservative system)
Let $I$ be an open interval and $V \colon I \to \mathbb{R}$ of class $C^2$. The equation $x'' = -V'(x)$, or the system
$$ x' = y , \qquad y' = -V'(x) $$ {#eq:phpl-conservative}
on $W = I \times \mathbb{R}$, is a **conservative system**, and $V$ is its **potential energy**. The function $E(x, y) = \tfrac12 y^2 + V(x)$ is its energy.
:::

::: lean def:phpl-conservative
:::

Each continuous force $F$ on $I$ has a potential, $V(x) = -\int_{x_0}^x F(s) \, ds$, so each equation $x'' = F(x)$ with $F$ of class $C^1$ is conservative. The pendulum $x'' = -\sin x$ has $V = -\cos x$, and the spring $x'' = -x - x^3$ has $V = \tfrac12 x^2 + \tfrac14 x^4$.

::: theorem thm:phpl-energy (The energy is conserved)
For the conservative system @eq:phpl-conservative:

1. the energy $E$ is a first integral, so each orbit lies in a level set of $E$;
2. if $(x(t), y(t))$ is a solution, then so is $(x(-t), -y(-t))$, so the portrait is symmetric about the $x$-axis with the direction of time reversed;
3. the equilibria are the points $(c, 0)$ with $V'(c) = 0$, and if $V''(c) < 0$, then $(c, 0)$ is a saddle with the eigenvalues $\pm\sqrt{-V''(c)}$.
:::

::: proof
1. Along a solution, $\frac{d}{dt} E = y y' + V'(x) x' = -y V'(x) + V'(x) y = 0$. So $E$ is constant along each solution (@def:exu-first-integral).

2. Let $u(t) = x(-t)$ and $v(t) = -y(-t)$. Then $u'(t) = -x'(-t) = -y(-t) = v(t)$ and $v'(t) = y'(-t) = -V'(x(-t)) = -V'(u(t))$.

3. The field vanishes where $y = 0$ and $V'(x) = 0$. The Jacobian matrix at $(c, 0)$ is $\begin{pmatrix} 0 & 1 \\ -V''(c) & 0 \end{pmatrix}$, with the characteristic polynomial $\lambda^2 + V''(c)$. If $V''(c) < 0$, its roots are real with opposite signs.
:::

::: lean thm:phpl-energy
:::

At a point $c$ with $V''(c) > 0$ the linear system is a center, and the linear type decides nothing (step 2 of the recipe in @sec:phpl-portraits). The energy decides. A level set $E = e$ is the set of the points $y = \pm\sqrt{2(e - V(x))}$ for the $x$ with $V(x) \le e$. Think of a ball that rolls on the graph of $V$ with the total energy $e$. It moves where $V(x) \le e$ and turns back where $V(x) = e$. If it sits in a well, between two turning points, it rolls back and forth for ever.

::: proposition prop:phpl-period (Motion in a well)
Let $a < b$ be points of $I$ with $V(a) = V(b) = e$, $V(x) < e$ for $a < x < b$, and $V'(a) < 0 < V'(b)$. Then the set
$$ C = \{ (x, y) : a \le x \le b , \ y^2 = 2(e - V(x)) \} $$
is a closed curve without equilibria, it is one orbit, and the solutions on it are periodic with the period
$$ T = 2 \int_a^b \frac{dx}{\sqrt{2(e - V(x))}} . $$ {#eq:phpl-period}
:::

::: proof
The set $C$ is the union of the graphs of $\pm\sqrt{2(e - V(x))}$ over $[a, b]$, which meet at $(a, 0)$ and $(b, 0)$. On $C$ we have $y = 0$ only at these two points, and there $V' \ne 0$. So $C$ contains no equilibrium. The integral converges: near $a$ we have $e - V(x) \ge \frac12 |V'(a)| (x - a)$, since $V'(a) < 0$, and so the integrand is at most a constant times $(x - a)^{-1/2}$. The same holds near $b$. Let $\tau = \int_a^b dx / \sqrt{2(e - V(x))}$.

Since $V'(a) < 0 < V'(b)$, we have $V > e$ just left of $a$ and just right of $b$. So there is an $\eta > 0$ such that the level set $E = e$ meets the strip $(a - \eta, b + \eta) \times \mathbb{R}$ exactly in $C$. A solution that starts on $C$ stays in the level set, and by continuity it cannot jump from $C$ to another part of it. So $C$ is invariant, and since $C$ is compact, @thm:exu-blowup shows that the solution with $(x(0), y(0)) = (a, 0)$ exists for all time. At $t = 0$ we have $y' = -V'(a) > 0$, so $y > 0$ on an interval $(0, t^*)$, which we take maximal. On it $x$ increases, and $x' = \sqrt{2(e - V(x))}$. Separation of the variables gives $t = \int_a^{x(t)} ds / \sqrt{2(e - V(s))} \le \tau$ for $0 < t < t^*$. So $t^*$ is finite, $y(t^*) = 0$, and $x(t^*) = b$ since $x$ increased from $a$. Then $t^* = \tau$. At $(b, 0)$ the force $-V'(b)$ is negative, and the same argument on the lower half of $C$ brings the solution back to $(a, 0)$ at the time $2\tau$. So the solution comes back to its start, it is periodic with the period $2\tau$ by @exr:exu-periodic, and its orbit passes through every point of both halves of $C$.
:::

This proves the claim of Chapter 3 for the closed level curves of a conservative system, and @sec:phpl-index proves it for every first integral. A strict minimum of $V$ gives a whole family of such curves.

::: corollary cor:phpl-minimum (A minimum of the potential is a center)
Let $V'(c) = 0$ and $V''(c) > 0$. Then $(c, 0)$ has a neighbourhood in which every orbit other than $(c, 0)$ is a closed orbit around $(c, 0)$.
:::

::: proof
Choose $\delta > 0$ with $V'' > 0$ on $[c - \delta, c + \delta]$. Then $V'$ increases, so $V' < 0$ on $[c - \delta, c)$ and $V' > 0$ on $(c, c + \delta]$. Let $m = \min \{ V(c - \delta), V(c + \delta) \} > V(c)$. For $V(c) < e < m$ the intermediate value theorem gives one point $a \in (c - \delta, c)$ and one $b \in (c, c + \delta)$ with $V(a) = V(b) = e$, and @prop:phpl-period applies. The set $\{ E < m \} \cap ((c - \delta, c + \delta) \times \mathbb{R})$ is a neighbourhood of $(c, 0)$, and each of its points other than $(c, 0)$ lies on one of these curves.
:::

## The pendulum and a double well

For the pendulum $V = -\cos x$ and $V''(0) = 1$. The orbit with the amplitude $a \in (0, \pi)$ has $e = -\cos a$ and turns at $\pm a$. The substitution $\sin(x/2) = k \sin\varphi$ with $k = \sin(a/2)$ turns @eq:phpl-period into
$$ T(a) = 4 \int_0^{\pi/2} \frac{d\varphi}{\sqrt{1 - k^2 \sin^2\varphi}} , $$ {#eq:phpl-pendulum-period}
a complete elliptic integral of the first kind. For small $a$ the integrand is close to $1 + \frac12 k^2 \sin^2\varphi$, and $T(a) \approx 2\pi(1 + a^2/16)$. As $a \to \pi$, $k \to 1$ and $T(a) \to \infty$, since the orbit comes close to the saddle $(\pi, 0)$ and moves slowly there. @fig:phpl-period shows the graph.

::: figure fig:phpl-period {fig=n4-phpl-period width=0.9}
The period $T(a)$ of the pendulum with the amplitude $a$, computed from @eq:phpl-pendulum-period (accent), and the approximation $2\pi(1 + a^2/16)$ (dashed). The line $T = 2\pi$ is the period of the linear equation $x'' = -x$. At $a = \pi/2$ the period is $7.416$, and at $a = 3$ it is $16.16$.
:::

::: pitfall pit:phpl-isochronous (The pendulum is not a perfect clock)
The linear equation $x'' = -x$ has the period $2\pi$ for every amplitude, and it is tempting to say the same of the pendulum. For the amplitude $\pi/3$, that is $60$ degrees, the period is $6.743$, which is $7$ per cent above $2\pi$. A pendulum clock keeps time only if its amplitude stays fixed.
:::

::: example ex:phpl-double-well (A potential with two wells)
Let $V(x) = \frac14 x^4 - \frac13 x^3 - x^2$, so that $V'(x) = x(x - 2)(x + 1)$ and $V''(x) = 3x^2 - 2x - 2$. The wells are at $-1$, with $V = -\frac{5}{12}$ and $V'' = 3$, and at $2$, with $V = -\frac83$ and $V'' = 6$. Between them is the hump at $0$ with $V = 0$ and $V'' = -2$. So $(-1, 0)$ and $(2, 0)$ are centers by @cor:phpl-minimum and $(0, 0)$ is a saddle with the eigenvalues $\pm\sqrt2$.

The level $E = 0$ of the saddle meets the axis at the roots $-1.4415$ and $2.7749$ of $3x^2 - 4x - 12$. It is a figure eight: two loops, each of which leaves the saddle and comes back to it. These are the separatrices of the saddle. The orbits with $V(-1) < E < 0$ circle the left well, those with $-\frac83 < E < 0$ inside the right loop circle the right well, and those with $E > 0$ circle both. @fig:phpl-potential draws the potential above the portrait. The periods, computed from @eq:phpl-period, tell the same story. In the left well they rise from the linear value $2\pi/\sqrt3 = 3.628$ through $3.707$, $4.118$ and $5.226$ for the orbits through $(-0.8, 0)$, $(-0.5, 0)$ and $(-0.2, 0)$. In the right well they rise from $2\pi/\sqrt6 = 2.565$ through $2.586$, $3.057$ and $3.887$ for $(1.8, 0)$, $(1, 0)$ and $(0.5, 0)$. Outside the figure eight they fall again: $5.454$ through $(2.9, 0)$ and $3.750$ through $(3.2, 0)$.
:::

::: figure fig:phpl-potential {fig=n4-phpl-potential panels=2 width=1.0}
(a) The potential $V(x) = \frac14 x^4 - \frac13 x^3 - x^2$ with the energy levels of the orbits below. (b) The portrait of $x'' = -V'(x)$: level curves of $E = \frac12 y^2 + V(x)$ around the centers $(-1, 0)$ and $(2, 0)$ (dots) and around both. The figure eight $E = 0$ (accent) joins the saddle $(0, 0)$ to itself and meets the axis at $-1.4415$ and $2.7749$.
:::

Near a separatrix the period grows without bound. Close to the saddle $V(x) \approx -x^2$, and the part of @eq:phpl-period near $x = 0$ behaves like $\int dx / \sqrt{2(e + x^2)}$, which grows like $\log(1/|e|)$ as $e \to 0$. The orbit spends more and more time near the saddle.

::: check chk:phpl-conservative
1. Find the potential, the equilibria and their types for $x'' = -x + x^3$.
2. Why can an equilibrium of a conservative system never be a stable focus?
3. What is the period of the small oscillations of $x'' = -4x - x^3$ about $0$?
:::
