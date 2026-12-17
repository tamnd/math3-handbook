---
title: Instability and the search for Lyapunov functions
---

A Lyapunov function proves stability. To prove instability we need a function that increases along solutions near $\mathbf{p}$, at least in a region that solutions can enter from points arbitrarily close to $\mathbf{p}$. Chetaev's theorem says this precisely. The last part of the section compares the regions in the basin that the methods of this chapter give with a direct computation.

## Chetaev's theorem

::: theorem thm:lyap-chetaev (Chetaev's instability theorem)
Let $\mathbf{p}$ be an equilibrium, let $B_r$ be a ball about $\mathbf{p}$ with $\overline{B}_r \subseteq W$, and let $V \colon B_r \to \mathbb{R}$ be of class $C^1$. Suppose that $G \subseteq B_r$ is an open set such that

1. every ball about $\mathbf{p}$ meets $G$,
2. $V > 0$ and $\dot V > 0$ on $G$,
3. $V = 0$ at each boundary point of $G$ in $B_r$.

Then $\mathbf{p}$ is unstable.
:::

::: proof
Plan: a solution that starts in $G$ cannot leave $G$ through its boundary, and it cannot stay in a compact part of $G$, since $V$ grows without bound there.

Fix $\varepsilon$ with $0 < \varepsilon < r$. We show that every ball $B_\delta$ about $\mathbf{p}$ contains a point whose solution leaves $\overline{B}_\varepsilon$. Choose $\boldsymbol{\xi} \in G \cap B_\delta$ by condition 1, and let $a = V(\boldsymbol{\xi}) > 0$. Suppose that $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$ stays in $\overline{B}_\varepsilon$ for all $t \ge 0$ in its interval. By @thm:exu-blowup it then exists for all $t \ge 0$.

The solution stays in $G$. If not, let $t_1$ be the first time with $\mathbf{x}(t_1) \notin G$. On $[0, t_1)$ the solution is in $G$, where $\dot V > 0$, so $V(\mathbf{x}(t)) \ge a$ there and $V(\mathbf{x}(t_1)) \ge a$ by continuity. But $\mathbf{x}(t_1)$ is a boundary point of $G$ in $B_r$, so $V(\mathbf{x}(t_1)) = 0$ by condition 3. This is a contradiction.

So $V(\mathbf{x}(t)) \ge a$ for all $t \ge 0$, and $\mathbf{x}(t)$ lies in the set $K = \{ \mathbf{x} \in \overline{G} \cap \overline{B}_\varepsilon : V(\mathbf{x}) \ge a \}$. This set is compact. It contains no boundary point of $G$, by condition 3, so $K \subseteq G$ and $\dot V > 0$ on $K$. Let $m > 0$ be the minimum of $\dot V$ on $K$. By @eq:lyap-chain, $V(\mathbf{x}(t)) \ge a + mt$, which tends to $\infty$. But $V$ is bounded on the compact set $K$. This contradiction shows that the solution leaves $\overline{B}_\varepsilon$, and $\mathbf{p}$ is not stable.
:::

The simplest case takes $G = \{ \mathbf{x} \in B_r : V(\mathbf{x}) > 0 \}$. Condition 3 then holds by continuity. So $\mathbf{p}$ is unstable when $V(\mathbf{p}) = 0$, $V$ takes positive values at points arbitrarily close to $\mathbf{p}$, and $\dot V > 0$ on $B_r$ except at $\mathbf{p}$. This is Lyapunov's own instability theorem. It covers the source, where all eigenvalues of the linearization have positive real parts (@exr:lyap-source).

::: example ex:lyap-cubic-unstable (Cubic terms that push outwards)
Take $x_1' = -x_2 + x_1^3$, $x_2' = x_1 + x_2^3$. With $V = x_1^2 + x_2^2$,
$$ \dot V = 2 x_1 (-x_2 + x_1^3) + 2 x_2 (x_1 + x_2^3) = 2 (x_1^4 + x_2^4) , $$
which is positive except at $\mathbf{0}$. So $\mathbf{0}$ is unstable. Compare @ex:lyap-cubic-pair, which has the same linearization, a center, and an asymptotically stable origin. Here $V$ increases along every solution other than $\mathbf{0}$, and @exr:lyap-cubic-blowup shows that the solutions even reach infinity in finite time.
:::

::: example ex:lyap-inverted-pendulum (The inverted pendulum)
Measure the angle $u$ of the pendulum from the upright position, and let $v = u'$. Since $\sin(u + \pi) = -\sin u$, the pendulum equation becomes $u' = v$, $v' = \sin u$. The energy is useless here, since the upright position is a saddle point of the energy and not an extremum. Take $V = uv$ instead. Then
$$ \dot V = v \cdot v + u \sin u = v^2 + u \sin u , $$
which is positive for $0 < \lVert (u, v) \rVert < \pi$, since $u \sin u > 0$ for $0 < |u| < \pi$. Let $r = 1.2$ and $G = \{ (u, v) \in B_r : uv > 0 \}$. Every ball about $\mathbf{0}$ meets $G$, $V > 0$ and $\dot V > 0$ on $G$, and the boundary of $G$ in $B_r$ lies on the axes, where $V = 0$. By @thm:lyap-chetaev the upright position is unstable. @fig:lyap-chetaev shows the region. Here $V$ takes negative values near $\mathbf{0}$, in the second and fourth quadrants, so Lyapunov's simplest case does not apply. The region $G$ is what Chetaev added.
:::

::: figure fig:lyap-chetaev {fig=n4-lyap-chetaev width=1.0}
The inverted pendulum $u' = v$, $v' = \sin u$ with $V = uv$. The region $G$ (shaded) consists of the points of the first and third quadrants inside the dashed circle of radius $1.2$, where $V > 0$. There $\dot V = v^2 + u \sin u > 0$. Orbits that start in $G$ near the origin leave the circle, and orbits from the other two quadrants enter $G$ or pass by.
:::

::: pitfall pit:lyap-chetaev-boundary (The boundary condition)
Condition 3 of @thm:lyap-chetaev is needed. For the asymptotically stable system $x_1' = -x_1$, $x_2' = -x_2$, take $V = 1 - x_1^2 - x_2^2$ and $G = \{ \mathbf{x} \in B_1 : x_1 > 0 \}$. Then $V > 0$ and $\dot V = 2(x_1^2 + x_2^2) > 0$ on $G$, and every ball about $\mathbf{0}$ meets $G$. Condition 3 fails, since $V = 1 - x_2^2 > 0$ at the boundary points $(0, x_2)$, and the origin is stable all the same.
:::

## Searching for a Lyapunov function

No general method finds a Lyapunov function. In practice we try candidates from three sources. The first is an energy or a first integral of a nearby system. The second is a quadratic form from the Lyapunov equation of the linearization (@cor:lyap-linearization). The third is a sum of terms with free coefficients, chosen so that $\dot V$ has a sign, as in @ex:lyap-find-quadratic. Each candidate gives a region in the basin, and the regions can differ much.

For the damped pendulum $x_1' = x_2$, $x_2' = -\sin x_1 - \frac12 x_2$ we have three answers.

1. The quadratic form of @ex:lyap-pendulum-quadratic gives an ellipse $V \le c_1$ in the basin. The function `LargestLevel` finds $c_1 \approx 9.28$, and the ellipse has the area $\pi c_1 / \sqrt{\det P} \approx 14.14$.
2. The energy with LaSalle's principle (@ex:lyap-damped-pendulum) gives the region $|x_1| < \pi$, $|x_2| < 2 \cos(x_1/2)$, where $E < 2$. Its area is $\int_{-\pi}^{\pi} 4 \cos(x_1/2) \, dx_1 = 16$.
3. @alg:lyap-basin on a grid of $201 \times 129$ points in the box $[-2\pi, 2\pi] \times [-4, 4]$, with $T = 200$, marks $47\%$ of the box as attracted to $\mathbf{0}$, an area of about $47.3$.

The first two answers are proofs, and the third is a computation that can err near the edge of the basin. The basin is much larger than both proven regions: it contains long bands of points that swing over the top one or more times before they settle. A Lyapunov function sees only a region bounded by one of its level sets, and the true basin need not have such a shape.

::: check chk:lyap-instability
1. Use $V = x^2$ to show that $0$ is unstable for $x' = x^3$.
2. For the saddle $x_1' = x_1$, $x_2' = -x_2$, compute $\dot V$ for $V = x_1^2 - x_2^2$, and find a region $G$ for @thm:lyap-chetaev.
3. Why does @ex:lyap-inverted-pendulum not take $G$ to be the whole ball $B_r$ without its center?
:::
