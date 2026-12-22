---
title: Complete manifolds
---

For $v \in T_pM$ let $\gamma_v$ be the geodesic with $\gamma_v'(0) = v$ on its largest interval (@thm:rgeo-geodesic-flow).

::: definition def:hori-complete (Geodesically complete manifold)
A **geodesically complete manifold** is a Riemannian manifold $M$ on which each geodesic runs for all times: for each $v \in TM$ the curve $\gamma_v$ is defined on $\mathbb{R}$. We then also say that $M$, or its metric, is complete.
:::

An equivalent condition is that $\exp_p$ is defined on all of $T_pM$ for each $p \in M$. The definition does not ask that $M$ is connected. The manifold is complete exactly if each of its components is.

The spaces $\mathbb{R}^n$, $S^n$ and $\mathbb{H}^n$ are complete, since @prop:rgeo-model-geodesics gives all their geodesics. Each compact Riemannian manifold is complete by @thm:rgeo-geodesic-flow.

The word complete belongs to the metric and not to the manifold. The next example has one manifold with many metrics.

::: example ex:hori-powers (The metrics with a power of $y$)
On $H = \{(x, y) \in \mathbb{R}^2 : y > 0\}$ take $g_a = (dx^2 + dy^2)/y^{2a}$ with $a \in \mathbb{R}$. We claim that $g_a$ is complete exactly for $a = 1$.

For $a = 1$ this is the hyperbolic plane, which is complete. Let $a \ne 1$. The reflection $x \mapsto 2x_0 - x$ is an isometry, and it fixes the line $x = x_0$. By @prop:rgeo-fixed-set this line is a geodesic when its parameter has constant speed. Its length from the height $y_1$ to $y_2 > y_1$ is
$$ \int_{y_1}^{y_2} \frac{dy}{y^a} = \frac{y_2^{1 - a} - y_1^{1 - a}}{1 - a} . $$ {#eq:hori-power-length}
If $a < 1$, this has a finite limit for $y_1 \to 0$. The geodesic of unit speed that goes down reaches the end $y = 0$ after a finite time and stops there. If $a > 1$, there is a finite limit for $y_2 \to \infty$, and the geodesic that goes up stops after a finite time. In both cases $g_a$ is not complete.

For $a = 0$ this is the flat half-plane. For $a = 1$ both limits are infinite: the length is $\log(y_2/y_1)$.
:::

A cone gives an example where nothing looks open at first sight. By @ex:rmet-cone the metric $dr^2 + a^2 r^2 \, d\theta^2$ with $0 < a < 1$ and $r > 0$ is the flat metric of a cone in $\mathbb{R}^3$ without its tip. The straight lines on the cone are geodesics. A bead that slides towards the tip arrives after a finite time, and the geodesic stops.

The flat half-plane is an open subset of the plane, and the punctured plane is too. You could think that each incomplete manifold is a part of a larger one, and that you only have to add the missing points. The cone shows that this is wrong.

::: proposition prop:hori-extension (Complete manifolds and larger manifolds)
1. Let $M$ be complete and not empty. Then $M$ is not isometric to an open subset $U \ne N$ of a connected Riemannian manifold $N$.
2. The cone without its tip, $0 < a < 1$, is not isometric to such a subset either, although it is not complete.
:::

::: proof
For 1, suppose that $M = U$ is open in $N$ and $U \ne N$. Since $N$ is connected, there is a point $q \in N \setminus U$ in the closure of $U$. By @lem:rgeo-uniformly-normal there is a point $x \in U$ near $q$ and a geodesic $c \colon [0, 1] \to N$ from $x$ to $q$. In $M$ the geodesic with the velocity $c'(0)$ runs for all times. By uniqueness it agrees with $c$, so $c(1) = q \in U$. This is a contradiction.

For 2, let $M$ be the cone, open in a connected $N \ne M$. As before there is a geodesic $c \colon [0, 1] \to N$ from a point of $M$ to a point outside $M$. Let $t_1$ be the first time with $q = c(t_1) \notin M$. On $[0, t_1)$ the curve has a finite length, and $|dr(c')| \le |c'|$. So $r(c(t))$ has a limit $r_1 \ge 0$ for $t \to t_1$. If $r_1 > 0$, then $c(t)$ stays in a compact set $\{r_1/2 \le r \le 2r_1\}$ of $M$, so $q \in M$, a contradiction. So $r_1 = 0$.

The circle through $c(t)$ around the tip has the length $2\pi a \, r(c(t)) \to 0$. So for $t \to t_1$ these loops lie in one chart of $N$ around $q$, and their lengths go to $0$. The equation of parallel transport in this chart shows that the transport around the loops goes to the identity. But on the cone the transport around each circle is a rotation by the angle $2\pi a$, as @fig:lcc-cone shows. It does not depend on $r$, and it is not the identity for $0 < a < 1$. This is a contradiction.
:::

By part 1 a complete manifold has no room for more points. Part 2 shows that a manifold with no room for more points does not have to be complete.

::: check chk:hori-complete
1. Is the open disc with the metric of the plane complete? Is it with the metric of the disc model of $\mathbb{H}^2$?
2. For which $a$ does the metric $dr^2 + a^2 r^2 \, d\theta^2$ on $r > 0$ belong to a proper open subset of the plane?
3. Let $M$ be complete, and remove one point from $M$. Can the rest be complete with the same metric?
:::
