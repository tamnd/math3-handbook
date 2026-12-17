---
title: LaSalle's invariance principle
---

For the damped pendulum $x_1' = x_2$, $x_2' = -\sin x_1 - b x_2$ the energy has $\dot E = -b x_2^2$, which vanishes on the whole $x_1$ axis. So $E$ is not a strict Lyapunov function, and @thm:lyap-asymptotic does not apply. @fig:lyap-opening shows what happens all the same: the energy decreases with flat steps, at the moments when the solution crosses the $x_1$ axis. A solution cannot stay on the axis, since the field crosses it except at the equilibria. So the energy keeps falling, and the solution tends to $\mathbf{0}$. LaSalle's invariance principle turns this argument into a theorem: a solution tends to the part of the set $\dot V = 0$ where a whole orbit can stay.

## Limit points of a solution

Let $\boldsymbol{\xi} \in W$ be a point whose solution exists for all $t \ge 0$. A point $\mathbf{q}$ is a limit point of this solution if there are times $t_k \to \infty$ with $\varphi_{t_k}(\boldsymbol{\xi}) \to \mathbf{q}$. We write $\omega(\boldsymbol{\xi})$ for the set of these points. Chapter 12 calls it the $\omega$-limit set and studies it in the plane. Here we need four of its properties.

::: lemma lem:lyap-limit-set (Limit points of a bounded solution)
Let $\boldsymbol{\xi} \in W$, and suppose that $\varphi_t(\boldsymbol{\xi})$ exists and lies in a compact set $K \subseteq W$ for all $t \ge 0$. Then $\omega(\boldsymbol{\xi})$ is nonempty, compact and contained in $K$. It is invariant, and the solution of each of its points exists for all $t \in \mathbb{R}$. The distance from $\varphi_t(\boldsymbol{\xi})$ to $\omega(\boldsymbol{\xi})$ tends to $0$ as $t \to \infty$.
:::

::: proof
Write $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$. The sequence $\mathbf{x}(k)$, $k = 1, 2, \dots$, lies in $K$, so a subsequence converges to a point of $K$, and this point is in $\omega(\boldsymbol{\xi})$. Each point of $\omega(\boldsymbol{\xi})$ is a limit of points of $K$, so $\omega(\boldsymbol{\xi}) \subseteq K$.

The set is closed. Let $\mathbf{q}_j \in \omega(\boldsymbol{\xi})$ tend to $\mathbf{q}$. For each $j$ choose a time $s_j > j$ with $\lVert \mathbf{x}(s_j) - \mathbf{q}_j \rVert < 1/j$. Then $\mathbf{x}(s_j) \to \mathbf{q}$, so $\mathbf{q} \in \omega(\boldsymbol{\xi})$. A closed subset of the compact set $K$ is compact.

The set is invariant. Let $\mathbf{q} \in \omega(\boldsymbol{\xi})$ with $\mathbf{x}(t_k) \to \mathbf{q}$, and let $s$ be in the interval $J(\mathbf{q})$ of the maximal solution through $\mathbf{q}$. The domain of the flow is open and the flow is continuous on it (@prop:dep-flow-continuous). So for large $k$ the point $\varphi_s(\mathbf{x}(t_k))$ is defined, and it tends to $\varphi_s(\mathbf{q})$. By the flow property (@thm:exu-flow), $\varphi_s(\mathbf{x}(t_k)) = \mathbf{x}(s + t_k)$, and $s + t_k \to \infty$. So $\varphi_s(\mathbf{q}) \in \omega(\boldsymbol{\xi}) \subseteq K$. The solution through $\mathbf{q}$ thus stays in the compact set $K$ on all of $J(\mathbf{q})$, and @thm:exu-blowup gives $J(\mathbf{q}) = \mathbb{R}$.

The distance tends to $0$. If not, there are an $\varepsilon > 0$ and times $t_k \to \infty$ such that $\mathbf{x}(t_k)$ has the distance at least $\varepsilon$ from $\omega(\boldsymbol{\xi})$. A subsequence of $\mathbf{x}(t_k)$ converges, and its limit lies in $\omega(\boldsymbol{\xi})$ and at the distance at least $\varepsilon$ from it. This is a contradiction.
:::

## The invariance principle

A union of invariant sets is invariant. So each set $E \subseteq W$ contains a largest invariant subset: the union of all invariant subsets of $E$. It may be empty.

::: theorem thm:lyap-lasalle (LaSalle's invariance principle)
Let $V \colon U \to \mathbb{R}$ be of class $C^1$ on an open set $U \subseteq W$, and let $\Omega \subseteq U$ be compact and positively invariant, with $\dot V(\mathbf{x}) \le 0$ for all $\mathbf{x} \in \Omega$. Let $E = \{ \mathbf{x} \in \Omega : \dot V(\mathbf{x}) = 0 \}$, and let $M$ be the largest invariant subset of $E$. Then for every $\boldsymbol{\xi} \in \Omega$ the distance from $\varphi_t(\boldsymbol{\xi})$ to $M$ tends to $0$ as $t \to \infty$.
:::

::: proof
Plan: $V$ is constant on the limit points, so its derivative vanishes there, and the limit points form an invariant set.

Let $\boldsymbol{\xi} \in \Omega$ and $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$. The solution stays in the compact set $\Omega$, so it exists for all $t \ge 0$ by @thm:exu-blowup. By @eq:lyap-chain and $\dot V \le 0$ on $\Omega$, the function $v(t) = V(\mathbf{x}(t))$ does not increase. It is bounded below by the minimum of $V$ on $\Omega$, so it tends to a limit $L$.

Let $\mathbf{q} \in \omega(\boldsymbol{\xi})$, with $\mathbf{x}(t_k) \to \mathbf{q}$. Since $\Omega$ is closed, $\mathbf{q} \in \Omega$, and by continuity $V(\mathbf{q}) = \lim v(t_k) = L$. So $V = L$ on $\omega(\boldsymbol{\xi})$. By @lem:lyap-limit-set, $\varphi_s(\mathbf{q}) \in \omega(\boldsymbol{\xi})$ for all $s$, so $V(\varphi_s(\mathbf{q})) = L$ for all $s$. The derivative of this constant at $s = 0$ is $\dot V(\mathbf{q}) = 0$ by @eq:lyap-chain, so $\mathbf{q} \in E$. Thus $\omega(\boldsymbol{\xi})$ is an invariant subset of $E$, and $\omega(\boldsymbol{\xi}) \subseteq M$. By @lem:lyap-limit-set the distance from $\mathbf{x}(t)$ to $\omega(\boldsymbol{\xi})$ tends to $0$, and so does the distance to the larger set $M$.
:::

The theorem asks nothing of the sign of $V$, and $V$ need not have a minimum anywhere. The set $\Omega$ is often a sublevel set $\{ V \le c \}$, which is positively invariant by the first part of the proof of @prop:lyap-sublevel when it is compact. For stability we use the theorem in this form.

::: corollary cor:lyap-lasalle-asymptotic (Asymptotic stability without a strict function)
Let $\mathbf{p}$ be an equilibrium, and let $V \colon U \to \mathbb{R}$ be a Lyapunov function at $\mathbf{p}$. Suppose that no orbit other than $\{ \mathbf{p} \}$ lies in the set $Z = \{ \mathbf{x} \in U : \dot V(\mathbf{x}) = 0 \}$. Then $\mathbf{p}$ is asymptotically stable.
:::

::: proof
The point $\mathbf{p}$ is stable by @thm:lyap-stability. Choose $\varepsilon > 0$ with $\overline{B}_\varepsilon \subseteq U$, let $m > 0$ be the minimum of $V$ on the sphere $S_\varepsilon$, and fix $c \in (0, m)$. Let $\Omega = \{ \mathbf{x} \in \overline{B}_\varepsilon : V(\mathbf{x}) \le c \}$, a compact set. A solution that starts in $\Omega$ cannot reach $S_\varepsilon$: at a first time on $S_\varepsilon$ it would have $V \le c < m$, as in the proof of @thm:lyap-stability. So it stays in $B_\varepsilon$ with $V \le c$, and $\Omega$ is positively invariant. Each invariant subset of $Z \cap \Omega$ contains, with each point, the whole orbit of that point, so it is $\emptyset$ or $\{ \mathbf{p} \}$. By @thm:lyap-lasalle every solution that starts in $\Omega$ tends to $\mathbf{p}$. The set $\Omega$ contains the open set $\{ \mathbf{x} \in B_\varepsilon : V(\mathbf{x}) < c \}$, which contains $\mathbf{p}$, and hence a ball $B_\eta$.
:::

## Examples

::: example ex:lyap-damped-pendulum (The damped pendulum)
Let $b > 0$, and take $x_1' = x_2$, $x_2' = -\sin x_1 - b x_2$ on $U = \{ \mathbf{x} : |x_1| < \pi \}$. The energy $E = \frac12 x_2^2 + 1 - \cos x_1$ is a Lyapunov function at $\mathbf{0}$ on $U$, with $\dot E = -b x_2^2$. So $Z$ is the segment $x_2 = 0$, $|x_1| < \pi$. On an orbit in $Z$ we have $x_2 = 0$ for all $t$, hence $x_2' = -\sin x_1 = 0$ and $x_1 = 0$. So the only orbit in $Z$ is the equilibrium, and @cor:lyap-lasalle-asymptotic shows that $\mathbf{0}$ is asymptotically stable.

The theorem also gives a region in the basin. For $c < 2$ the set $\Omega = \{ \mathbf{x} \in U : E(\mathbf{x}) \le c \}$ is compact, since $E \ge 2$ where $|x_1| = \pi$. It is positively invariant, since $E$ does not increase along solutions and a solution in $\Omega$ cannot reach the lines $|x_1| = \pi$. Its only invariant subset in $\{ x_2 = 0 \}$ is $\{ \mathbf{0} \}$. So every solution that starts in $U$ with $E < 2$ tends to $\mathbf{0}$. This is the region inside the two separatrices of the pendulum without friction.
:::

::: example ex:lyap-lasalle-circle (A solution can tend to a closed orbit)
Take
$$ x_1' = x_2 , \qquad x_2' = -x_1 + x_2 (1 - x_1^2 - x_2^2) , $$ {#eq:lyap-lasalle-system}
and write $r^2 = x_1^2 + x_2^2$. Then $\frac{d}{dt} r^2 = 2 x_2^2 (1 - r^2)$. So the unit circle is an invariant set: on it the field is $(x_2, -x_1)$, and the solution $(\cos t, -\sin t)$ runs around it. For $V = (r^2 - 1)^2$ we get $\dot V = -4 x_2^2 (1 - r^2)^2 \le 0$ on all of $\mathbb{R}^2$. This $V$ is not a Lyapunov function at any equilibrium, and @thm:lyap-lasalle does not need one.

Let $0 < c < 1$, and let $\Omega$ be the closed annulus $V \le c$, where $1 - \sqrt c \le r^2 \le 1 + \sqrt c$. It is compact, and positively invariant since $V$ does not increase along any solution. The set $E$ consists of the points of $\Omega$ on the $x_1$ axis and of the unit circle. At a point $(x_1, 0)$ with $x_1 \ne 0$ the field is $(0, -x_1)$, so the solution leaves the axis at once. Hence $M$ is the unit circle, and every solution that starts in $\Omega$ tends to it. Each point with $0 < r^2 < 2$ lies in such an annulus, and @exr:lyap-circle-outside treats the points with $r^2 \ge 2$. @fig:lyap-lasalle shows the orbits. Chapter 12 calls such a circle a limit cycle.
:::

::: figure fig:lyap-lasalle {fig=n4-lyap-lasalle width=0.7}
The system @eq:lyap-lasalle-system with $V = (x_1^2 + x_2^2 - 1)^2$ and $\dot V = -4 x_2^2 (1 - r^2)^2$. The set $\dot V = 0$ is the $x_1$ axis (dashed) together with the unit circle. Its largest invariant subset is the circle (accent) together with the origin. Orbits from inside and outside the circle tend to it, and they cross the $x_1$ axis without stopping there.
:::

::: pitfall pit:lyap-lasalle-set (The set $E$ is not the limit)
@thm:lyap-lasalle says that the solutions tend to $M$, not to $E$, and not to a single point. For the damped pendulum $E$ is a whole segment of the $x_1$ axis, but $M$ is one point. In @ex:lyap-lasalle-circle the set $M$ is a circle, and the solution goes around it forever without a limit. Also, the theorem needs the compact positively invariant set $\Omega$. Without it a solution can escape to infinity while $V$ decreases.
:::

::: check chk:lyap-lasalle
1. For $x_1' = x_2$, $x_2' = -x_1$ and $V = x_1^2 + x_2^2$, find $E$ and $M$ in the disk $V \le 1$. What does @thm:lyap-lasalle say?
2. Find $\omega(\boldsymbol{\xi})$ for the solution of $x_1' = -x_1$, $x_2' = -2 x_2$ through any $\boldsymbol{\xi}$.
3. For the damped spring $x_1' = x_2$, $x_2' = -x_1 - x_2$ and $V = x_1^2 + x_2^2$, find $Z$ and check the condition of @cor:lyap-lasalle-asymptotic.
:::
