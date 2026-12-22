---
title: Laplace and Dirichlet's principle
---

## Three boundary conditions

::: definition def:pne-dirichlet-integral (Dirichlet integral)
The **Dirichlet integral** of a function $v$ of class $C^1$ on an open set $U$ is
$$ D(v) = \int_U |\nabla v|^2 \, dx \in [0, \infty] . $$ {#eq:pne-dirichlet-integral}
:::

Let $u$ be the temperature in a body $U$ in equilibrium, with a heat source $f$. We can fix the temperature of the surface (Dirichlet), or the heat that flows in through it (Neumann). Or the surface loses heat to the air, more where it is hotter. With a coefficient $a \ge 0$ for this loss we get the condition of Robin.

::: proposition prop:pne-elliptic (Uniqueness for Dirichlet, Neumann and Robin)
Let $U$ be bounded with a smooth boundary, and let $u_1$ and $u_2$ be of class $C^2$ on $\bar U$ with $-\Delta u_1 = -\Delta u_2$ in $U$.

1. (Dirichlet) If $u_1 = u_2$ on $\partial U$, then $u_1 = u_2$.
2. (Neumann) If $\partial_\nu u_1 = \partial_\nu u_2$ on $\partial U$, then $u_1 - u_2$ is constant on each component of $U$.
3. (Robin) Let $U$ be connected, and let $a \ge 0$ be a continuous function on $\partial U$ that is not $0$ everywhere. If $\partial_\nu u_1 + a u_1 = \partial_\nu u_2 + a u_2$ on $\partial U$, then $u_1 = u_2$.
:::

::: proof
Let $w = u_1 - u_2$. Then $\Delta w = 0$. In parts 1 and 2 the boundary integral in @eq:pne-laplace-energy is $0$. So $\nabla w = 0$, and $w$ is constant on each component. In part 1 each component has a boundary point, where $w = 0$. So the constants are $0$. @exr:pne-robin asks for part 3.
:::

For the Dirichlet problem the maximum principle gives more, and for every bounded open set and functions that are only continuous on $\bar U$ (@cor:plp-uniqueness). The proof by energy uses the first derivatives on $\partial U$ and the divergence theorem, so it needs a smooth boundary and functions of class $C^2$ on $\bar U$. In return it treats the other two conditions with the same line. We have proved nothing about existence. By @ex:pcl-neumann the Neumann problem with $\Delta u = 0$ can have a solution only if the integral of $\partial_\nu u$ over $\partial U$ is $0$.

The condition $a \ge 0$ is needed. On $(-1, 1)$ the function $w = x$ has $w'' = 0$, and $\partial_\nu w - w = 0$ at both ends. This is a Robin condition with $a = -1$, and $w \ne 0$.

## The least Dirichlet integral

Among all functions with given boundary values, which one has the smallest gradient in the mean? The answer of Green, Dirichlet and Riemann is: the harmonic one.

::: theorem thm:pne-dirichlet (Dirichlet's principle)
Let $U$ be bounded with a smooth boundary, and let $u$ be of class $C^2$ on $\bar U$. Let $\mathcal{A}$ be the set of all $v$ of class $C^1$ on $\bar U$ with $v = u$ on $\partial U$.

1. If $\Delta u = 0$ in $U$, then for all $v \in \mathcal{A}$
$$ D(v) = D(u) + D(v - u) . $$ {#eq:pne-pythagoras}
So $D(v) \ge D(u)$, with equality only for $v = u$.
2. Conversely, if $D(u) \le D(v)$ for all $v \in \mathcal{A}$, then $\Delta u = 0$ in $U$.
:::

::: proof
The plan: expand $D(u + \varphi)$ and integrate the mixed term by parts.

*Part 1.* Let $\varphi = v - u$. This function is of class $C^1$ on $\bar U$, and $\varphi = 0$ on $\partial U$. Expand the square:
$$ D(u + \varphi) = D(u) + 2 \int_U \nabla u \cdot \nabla\varphi \, dx + D(\varphi) . $$ {#eq:pne-expand}
The field $\varphi \nabla u$ is of class $C^1$ on $\bar U$, because $u$ is of class $C^2$. By the divergence theorem
$$ \int_U \nabla u \cdot \nabla\varphi \, dx = \int_{\partial U} \varphi \, \partial_\nu u \, dS - \int_U \varphi \, \Delta u \, dx = 0 . $$
This is @eq:pne-pythagoras. If $D(v) = D(u)$, then $D(\varphi) = 0$. So $\varphi$ is constant on each component of $U$, and the constant is $0$ because $\varphi = 0$ on $\partial U$.

*Part 2.* Let $\varphi \in C_c^\infty(U)$ and $s \in \mathbb{R}$. Then $u + s\varphi \in \mathcal{A}$, and by @eq:pne-expand
$$ 0 \le D(u + s\varphi) - D(u) = 2s \int_U \nabla u \cdot \nabla\varphi \, dx + s^2 D(\varphi) . $$
Divide by $s > 0$ and by $s < 0$ and let $s \to 0$. So the integral is $0$, and by the divergence theorem $\int_U \varphi \, \Delta u \, dx = 0$ for all $\varphi \in C_c^\infty(U)$. If $\Delta u$ were not $0$ at a point, it would have one sign on a ball around it, and a $\varphi \ge 0$ in this ball with $\varphi \ne 0$ would give a contradiction.
:::

::: definition def:pne-principle (Dirichlet's principle for the Laplace equation)
**Dirichlet's principle for the Laplace equation** is the statement that the harmonic function with given boundary values is the function with these values that has the least Dirichlet integral.
:::

Formula @eq:pne-pythagoras is Pythagoras' theorem for the form $\int \nabla u \cdot \nabla v \, dx$. The proof uses the smoothness of $u$ in one place: the normal derivative $\partial_\nu u$ must exist and be integrable on $\partial U$. Nothing in the theorem says that a harmonic function with given continuous boundary values has this property. @sec:pne-counterexample shows that it need not.

::: example ex:pne-disc (Trial functions on the disc)
Let $U$ be the unit disc in the plane, with polar coordinates $r, \theta$, and let $m \ge 1$ be an integer. In polar coordinates $|\nabla v|^2 = v_r^2 + r^{-2} v_\theta^2$. For $p > 1$, or $p = m = 1$, the function $v = r^p \cos m\theta$ is of class $C^1$ on $\bar U$, with
$$ D(v) = \pi \int_0^1 (p^2 + m^2) \, r^{2p - 1} \, dr = \frac\pi2 \Big( p + \frac{m^2}{p} \Big) . $$
All these functions have the boundary values $\cos m\theta$. The minimum over $p$ is at $p = m$, where $v = r^m \cos m\theta$ is harmonic, and $D(v) = \pi m$. @fig:pne-dirichlet shows the case $m = 2$: the powers $p = 1.2$, $2$ and $5$ give $2.267 \pi$, $2\pi$ and $2.9 \pi$.
:::

::: figure fig:pne-dirichlet {fig=n9-pne-dirichlet width=0.95}
Trial functions $v = r^p \cos 2\theta$ on the unit disc. (a) The profile $r^p$ for $p = 1.2$, $2$ and $5$. (b) The number $D(v)/\pi = \frac12 \big( p + \frac4p \big)$ against $p$, with the three functions as dots. The harmonic function $p = 2$ has the least value, $2$.
:::

A source is no obstacle. @exr:pne-source shows that the solution of $-\Delta u = f$ makes $\frac12 D(v) - \int_U f v \, dx$ as small as possible.

::: check chk:pne-laplace
1. The Neumann problem on two disjoint discs has solutions. How many free constants has the general solution?
2. For $U = (0, 1)$, which function with $v(0) = 0$ and $v(1) = 1$ has the least $\int_0^1 v'^2 \, dx$? Show that $v = x^2$ satisfies @eq:pne-pythagoras.
3. Let $u$ be harmonic and of class $C^2$ on $\bar U$, and let $v \in \mathcal{A}$ with $D(v) \le D(u) + \varepsilon$. What can you say about $\nabla v - \nabla u$?
:::
