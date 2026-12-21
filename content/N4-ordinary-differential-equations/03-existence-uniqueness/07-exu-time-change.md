---
title: Time change and first integrals
---

An orbit is a curve in $W$, and the time is a parameter on it. This section separates the two. Multiplying the field by a positive function changes the speed and keeps the orbits. A function that is constant along the solutions describes the orbits without the time at all. Together the two ideas often find the orbits of a planar system without solving it.

## Changing the speed

::: proposition prop:exu-time-change (A positive factor keeps the orbits)
Let $\mathbf{f} \colon W \to \mathbb{R}^n$ and $g \colon W \to (0, \infty)$ be locally Lipschitz, and let $\varphi$ be the flow of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$. Let $\mathbf{y}$ be the maximal solution of
$$ \mathbf{y}' = g(\mathbf{y}) \, \mathbf{f}(\mathbf{y}) , \qquad \mathbf{y}(0) = \boldsymbol{\xi} , $$ {#eq:exu-time-changed}
on the interval $J_g$, and let $s(t) = \int_0^t g(\mathbf{y}(r)) \, dr$. Then $s$ is an increasing bijection of $J_g$ onto $J(\boldsymbol{\xi})$, and $\mathbf{y}(t) = \varphi_{s(t)}(\boldsymbol{\xi})$ for all $t \in J_g$. So the two systems have the same orbits, with the same direction of motion.
:::

::: proof
The product $g\mathbf{f}$ is locally Lipschitz, since on a compact set both factors are bounded and Lipschitz, so the maximal solution $\mathbf{y}$ exists. The function $s$ is of class $C^1$ with $s' = g(\mathbf{y}) > 0$, so it is strictly increasing, and it maps $J_g$ onto an open interval $I$ that contains $0$. Let $\tau \colon I \to J_g$ be its inverse, with $\tau'(\sigma) = 1/g(\mathbf{y}(\tau(\sigma)))$. The map $\mathbf{z}(\sigma) = \mathbf{y}(\tau(\sigma))$ has, by the chain rule,
$$ \mathbf{z}'(\sigma) = \mathbf{y}'(\tau(\sigma)) \, \tau'(\sigma) = g(\mathbf{z}) \, \mathbf{f}(\mathbf{z}) \cdot \frac{1}{g(\mathbf{z})} = \mathbf{f}(\mathbf{z}(\sigma)) , $$
and $\mathbf{z}(0) = \boldsymbol{\xi}$. By @thm:exu-maximal, $I \subseteq J(\boldsymbol{\xi})$ and $\mathbf{z}(\sigma) = \varphi_\sigma(\boldsymbol{\xi})$. With $\sigma = s(t)$ this is $\mathbf{y}(t) = \varphi_{s(t)}(\boldsymbol{\xi})$.

For the reverse inclusion, start from the solution $\sigma \mapsto \varphi_\sigma(\boldsymbol{\xi})$ on $J(\boldsymbol{\xi})$ and change the time by the factor $1/g$. The same computation gives a solution of @eq:exu-time-changed through $\boldsymbol{\xi}$ on an interval $I'$. It also gives an increasing bijection $\sigma \mapsto t(\sigma)$ of $J(\boldsymbol{\xi})$ onto $I'$ such that this solution at $t(\sigma)$ is $\varphi_\sigma(\boldsymbol{\xi})$. By @thm:exu-maximal, $I' \subseteq J_g$, and the solution is $\mathbf{y}$ there. Then $\frac{d}{d\sigma} s(t(\sigma)) = g(\varphi_\sigma(\boldsymbol{\xi})) \cdot 1/g(\varphi_\sigma(\boldsymbol{\xi})) = 1$, so $s(t(\sigma)) = \sigma$ and $\sigma \in I$. So $I = J(\boldsymbol{\xi})$.
:::

The new time $s$ measures how far the solution has moved along the orbit of the old system. Where $g$ is large, the new system runs fast, and where $g$ is small, it runs slowly. The maximal intervals change, but the orbits do not.

::: example ex:exu-bounded-speed (Every orbit belongs to a global flow)
Let $\mathbf{f} \colon \mathbb{R}^n \to \mathbb{R}^n$ be locally Lipschitz, and let $g = 1/(1 + \lVert \mathbf{f} \rVert)$. Then $g$ is positive and locally Lipschitz, and $\lVert g\mathbf{f} \rVert < 1$. By @prop:exu-linear-growth with $a = 1$ and $b = 0$, all solutions of $\mathbf{y}' = g(\mathbf{y})\mathbf{f}(\mathbf{y})$ exist for all $t \in \mathbb{R}$. By the proposition the orbits are those of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$. For $x' = x^2$ the new field is $x^2/(1 + x^2)$. Its solution from $x(0) = 1$ moves along the orbit $(0, \infty)$ for all time, while the old solution runs through the same orbit before $t = 1$.
:::

So a question about orbits, such as whether an orbit is closed or where it goes, does not depend on the speed. A question about time, such as the blow-up time or the period, does. Chapters 11 and 12 use this freedom to simplify the field before they study its orbits.

## First integrals

::: definition def:exu-first-integral (First integral)
A function $H \colon W \to \mathbb{R}$ of class $C^1$ is a **first integral** of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ if
$$ \nabla H(\mathbf{x}) \cdot \mathbf{f}(\mathbf{x}) = 0 \qquad \text{for all } \mathbf{x} \in W . $$ {#eq:exu-first-integral}
:::

::: lean def:exu-first-integral
:::

For a solution $\mathbf{x}$, the chain rule gives $\frac{d}{dt} H(\mathbf{x}(t)) = \nabla H(\mathbf{x}(t)) \cdot \mathbf{x}'(t) = 0$. So $H$ is constant along each solution, and each orbit lies in a level set of $H$. A constant function is a first integral, and it says nothing. The useful first integrals are those whose level sets are curves in the plane, or hypersurfaces in $\mathbb{R}^n$. Chapter 1 met this idea in @sec:foe-exact: an exact equation has a potential whose level sets are the solutions. In mechanics the first integral is often the energy.

The definition does not change under a time change: if $H$ is a first integral of $\mathbf{f}$, it is one of $g\mathbf{f}$ for each function $g$. So we may look for a first integral after a time change that simplifies the field.

::: example ex:exu-pendulum-energy (The energy of the pendulum)
For the pendulum @eq:exu-pendulum let $H(x_1, x_2) = \tfrac12 x_2^2 - \cos x_1$, the kinetic energy plus the potential energy. Then $\nabla H \cdot \mathbf{f} = (\sin x_1) x_2 + x_2(-\sin x_1) = 0$. The level set $H = c$ is the set of the points with $x_2 = \pm\sqrt{2(c + \cos x_1)}$. @fig:exu-orbits shows the three kinds of level sets. For $-1 < c < 1$ the level set consists of closed curves around the equilibria $(2k\pi, 0)$: the pendulum swings back and forth. For $c > 1$ it consists of two curves above and below the axis, along which $x_1$ increases or decreases for all time: the pendulum goes over the top. The level $c = 1$ contains the equilibria $(\pm\pi, 0)$ at the top and the curves $x_2 = \pm 2\cos(x_1/2)$ that join them.
:::

::: figure fig:exu-orbits {fig=n4-exu-orbits width=0.9}
Orbits of the pendulum $x_1' = x_2$, $x_2' = -\sin x_1$ as level sets of $H = \tfrac12 x_2^2 - \cos x_1$. Closed orbits for the levels $c = -0.8, -0.4, 0.2, 0.7$ surround the equilibria $(0, 0)$ and $(\pm 2\pi, 0)$ (dots). The level $c = 1$ (accent) joins the equilibria $(\pm\pi, 0)$ (open circles). The levels $c = 1.6$ and $c = 3$ are the rotations above and below. The arrows show the direction of time: to the right in the upper half plane.
:::

A closed curve in a level set does not yet give a periodic solution. The orbit lies in the curve, but it could stop short of going around. When the curve contains no equilibrium, Chapter 11 proves that the orbit is the whole curve. Then the solution comes back to its start, and @exr:exu-periodic shows that a solution that comes back is periodic.

::: example ex:exu-lotka-volterra-time-change (A time change finds a first integral)
The system $x' = x(1 - y)$, $y' = y(x - 1)$ on the open quadrant $W = \{ x > 0, \, y > 0 \}$ is a model of a prey $x$ and a predator $y$, which Chapter 11 studies. Divide the field by $xy > 0$, a time change with $g = 1/(xy)$:
$$ x' = \frac{1}{y} - 1 , \qquad y' = 1 - \frac{1}{x} . $$
The new field is $(-\partial H/\partial y, \, \partial H/\partial x)$ for
$$ H(x, y) = x - \log x + y - \log y , $$
so $\nabla H \cdot (g\mathbf{f}) = -H_x H_y + H_y H_x = 0$. By the remark above, $H$ is a first integral of the original system too. The function $u - \log u$ has its minimum $1$ at $u = 1$ and tends to $\infty$ as $u \to 0$ and as $u \to \infty$. So the level sets $H = c$ with $c > 2$ are closed curves around the equilibrium $(1, 1)$. @fig:exu-time-change shows one orbit with both speeds.
:::

::: figure fig:exu-time-change {fig=n4-exu-time-change panels=2 cols=2 width=1.0}
The orbit of $(3, 1)$ for the predator and prey system. (a) The solution of $x' = x(1 - y)$, $y' = y(x - 1)$, with a dot at every $0.25$ units of time: it runs fast at the upper right and slowly near the axes. (b) The solution of the time-changed system $x' = 1/y - 1$, $y' = 1 - 1/x$, with a dot at every $0.25$ units of its time: it runs slowly at the upper right and fast near the axes. The orbit is the same closed curve, a level set of $H$, but the dots are spaced in another way.
:::

A first integral with compact level sets gives global existence at once. If each level set of $H$ in $W$ is compact, then the orbit of each point stays in a compact set, the level set through the point. By @thm:exu-blowup, applied to the compact sets $[t_0, T] \times \{ H = c \}$, every solution exists for all time. The energy $H = \tfrac12 y^2 + \tfrac12 x^2 + \tfrac14 x^4$ of the spring $x'' = -x - x^3$ is an example (@exr:exu-hard-spring). The same argument works when $H$ decreases along the solutions instead of being constant, and Chapter 10 builds the theory of stability on it.

::: check chk:exu-time-change
1. Show that $H = x^2 + y^2$ is a first integral of $x' = -y(1 + x^2)$, $y' = x(1 + x^2)$, and describe the orbits.
2. The systems $x' = 1$ and $x' = e^{x}$ on $\mathbb{R}$ have the same orbits. Which of them has all solutions defined for all time?
3. Show that the level set $H = 2$ of the function $H$ of @ex:exu-lotka-volterra-time-change is the single point $(1, 1)$.
:::
