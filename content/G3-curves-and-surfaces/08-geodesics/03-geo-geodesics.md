---
title: Geodesics and their equations
---

A straight line in the plane, run at constant speed, has zero acceleration. On a surface we ask only that the acceleration have no tangent part, so that the curve does not turn as seen from the surface. These curves are the geodesics. We write their equations in a chart, prove that there is exactly one geodesic through each point in each direction, and find the geodesics of the simplest surfaces.

## Definition and equations

::: definition def:geo-geodesic (Geodesic)
A curve $\boldsymbol{\gamma} \colon I \to S$ on an open interval $I$ is a **geodesic** if its velocity is a parallel field along it, that is, if
$$ \frac{D\boldsymbol{\gamma}'}{dt} = \mathbf{0} \quad \text{for all } t \in I . $$ {#eq:geo-geodesic}
On an abstract surface with the metric $E$, $F$, $G$ on an open set $U$ (@def:egr-abstract-metric), a curve $(u(t), v(t))$ in $U$ is a geodesic if it solves the equations @eq:geo-equations below.
:::

By @def:geo-covariant-derivative, a curve on $S \subseteq \mathbb{R}^3$ is a geodesic exactly when its acceleration $\boldsymbol{\gamma}''$ is normal to $S$ at all $t$. The constant curves are geodesics with the velocity $\mathbf{0}$. On a plane, $D\boldsymbol{\gamma}'/dt = \boldsymbol{\gamma}''$, so the geodesics are the curves $\mathbf{p} + t\mathbf{w}$, straight lines with constant speed. The equator $(\cos t, \sin t, 0)$ of the unit sphere is a geodesic, since its acceleration $-\boldsymbol{\gamma}$ is normal.

::: proposition prop:geo-constant-speed (Geodesics have constant speed)
A geodesic has constant speed. A regular curve on an oriented surface is a geodesic if and only if it has constant speed and $\kappa_g = 0$ at all points.
:::

::: proof
By @eq:geo-covariant-rules, $\langle \boldsymbol{\gamma}', \boldsymbol{\gamma}' \rangle' = 2\langle D\boldsymbol{\gamma}'/dt, \boldsymbol{\gamma}' \rangle = 0$ for a geodesic. For the second statement, let $\boldsymbol{\gamma}$ have the constant speed $c > 0$, and let $\boldsymbol{\alpha}(s) = \boldsymbol{\gamma}(s/c)$ be its reparametrization by arc length. Then $D\boldsymbol{\gamma}'/dt = c^2\,D\boldsymbol{\alpha}'/ds$ at corresponding points, and by @eq:geo-split this is $c^2 \kappa_g\,\mathbf{N} \times \mathbf{T}$. It is zero exactly when $\kappa_g = 0$.
:::

The condition on the speed is needed. The curve $(\cos t^3, \sin t^3, 0)$ runs along the equator, which has $\kappa_g = 0$, but its speed $3t^2$ is not constant, so it is not a geodesic. A geodesic is a curve with $\kappa_g = 0$ together with a parameter proportional to arc length.

A curve with $\kappa \ne 0$ at a point has $\kappa_g = 0$ there exactly when $\kappa\,\mathbf{n}$ is normal to $S$, by @eq:geo-split. This gives a test that often needs no computation.

::: proposition prop:geo-principal-normal (The principal normal test)
A curve $\boldsymbol{\gamma}$ on $S$ with constant speed is a geodesic if and only if, at each $t$ where its curvature is not zero, its principal normal is $\pm\mathbf{N}$.
:::

::: proof
A curve with constant speed $c > 0$ has $\boldsymbol{\gamma}'' = c^2\kappa\,\mathbf{n}$, because its reparametrization by arc length has the acceleration $\kappa\,\mathbf{n}$. So $\boldsymbol{\gamma}''$ is normal to $S$ exactly when $\kappa = 0$ or $\mathbf{n} = \pm\mathbf{N}$. For $c = 0$ the curve is constant and both sides hold.
:::

Each meridian of a [[surface-of-revolution|surface of revolution]], with a parameter proportional to arc length, is a geodesic. The meridian is a plane curve in a plane $P$ through the axis, so its principal normal lies in $P$ and is orthogonal to $\mathbf{T}$. The reflection in $P$ maps the surface to itself and fixes the meridian, so it fixes the normal line of the surface there, and $\mathbf{N}$ lies in $P$. The two unit vectors in $P$ orthogonal to $\mathbf{T}$ are $\pm\mathbf{N}$, so $\mathbf{n} = \pm\mathbf{N}$. In the same way, each great circle of a sphere has its principal normal toward the centre, along $\mathbf{N}$.

::: proposition prop:geo-equations (The geodesic equations)
Let $\mathbf{x}$ be a chart and $\boldsymbol{\gamma}(t) = \mathbf{x}(u(t), v(t))$. Then $\boldsymbol{\gamma}$ is a geodesic if and only if
$$ \begin{aligned} u'' + \Gamma^1_{11}\,u'^2 + 2\Gamma^1_{12}\,u'v' + \Gamma^1_{22}\,v'^2 &= 0 , \\ v'' + \Gamma^2_{11}\,u'^2 + 2\Gamma^2_{12}\,u'v' + \Gamma^2_{22}\,v'^2 &= 0 , \end{aligned} $$ {#eq:geo-equations}
with the symbols at $(u(t), v(t))$. In index notation, $(x^k)'' + \sum_{i, j} \Gamma^k_{ij}\,(x^i)'(x^j)' = 0$ for $k = 1, 2$.
:::

::: proof
The velocity is $\boldsymbol{\gamma}' = u'\,\mathbf{x}_u + v'\,\mathbf{x}_v$. Put $a = u'$ and $b = v'$ in @eq:geo-covariant-chart.
:::

The system @eq:geo-equations is of order two and not linear. On an abstract surface it is the definition of a geodesic, and with it all of this chapter that uses only @eq:geo-equations holds for abstract surfaces too. If the metric is given in two charts with a change of parameters between them, @eq:geo-covariant-index transforms like a vector field, so the geodesics of the two charts correspond.

Only $E$, $F$, $G$ enter the equations, and @eq:geo-covariant-isometry gives the following at once.

::: proposition prop:geo-isometry (Isometries map geodesics to geodesics)
Let $\boldsymbol{\varphi} \colon S \to \bar{S}$ be a local isometry and $\boldsymbol{\gamma}$ a geodesic of $S$. Then $\boldsymbol{\varphi} \circ \boldsymbol{\gamma}$ is a geodesic of $\bar{S}$.
:::

::: proof
The velocity of $\boldsymbol{\varphi} \circ \boldsymbol{\gamma}$ is $d\boldsymbol{\varphi}(\boldsymbol{\gamma}')$, and by @eq:geo-covariant-isometry its covariant derivative is $d\boldsymbol{\varphi}(D\boldsymbol{\gamma}'/dt) = \mathbf{0}$.
:::

## Existence and uniqueness

Let $\mathbf{p} \in S$ and $\mathbf{w} \in T_{\mathbf{p}}S$. We look for a geodesic $\boldsymbol{\gamma}$ with $\boldsymbol{\gamma}(0) = \mathbf{p}$ and $\boldsymbol{\gamma}'(0) = \mathbf{w}$.

::: theorem thm:geo-existence (Geodesics exist and are unique)
Let $S$ be a regular or an abstract surface.

1. For each $\mathbf{p} \in S$ and $\mathbf{w} \in T_{\mathbf{p}}S$ there are $\varepsilon > 0$ and a geodesic $\boldsymbol{\gamma} \colon (-\varepsilon, \varepsilon) \to S$ with $\boldsymbol{\gamma}(0) = \mathbf{p}$ and $\boldsymbol{\gamma}'(0) = \mathbf{w}$.
2. Two geodesics with the same point and the same velocity at $t = 0$ agree on the intersection of their intervals. So there is a largest open interval $I_{\mathbf{w}} \ni 0$ on which such a geodesic $\boldsymbol{\gamma}_{\mathbf{w}}$ is defined.
3. Each $\mathbf{p}$ has a neighbourhood $V$, and there are $\delta > 0$ and $\varepsilon > 0$, such that $\boldsymbol{\gamma}_{\mathbf{w}}(t)$ is defined for all $\mathbf{q} \in V$, $\mathbf{w} \in T_{\mathbf{q}}S$ with $\lVert \mathbf{w} \rVert < \delta$, and $\lvert t \rvert < \varepsilon$. In a chart it is a smooth function of $t$, of the point $\mathbf{q}$ and of $\mathbf{w}$ together.
4. For each number $\lambda$, $\boldsymbol{\gamma}_{\lambda\mathbf{w}}(t) = \boldsymbol{\gamma}_{\mathbf{w}}(\lambda t)$, where either side is defined.
:::

::: proof
Let $\mathbf{x} \colon U \to S$ be a chart at $\mathbf{p}$. With $X = (u, v, u', v')$, the system @eq:geo-equations is $X' = \mathbf{f}(X)$, where $\mathbf{f} \colon U \times \mathbb{R}^2 \to \mathbb{R}^4$ is smooth. On a closed ball $B$ in $U \times \mathbb{R}^2$ the derivative of $\mathbf{f}$ is bounded, so $\mathbf{f}$ satisfies a Lipschitz condition on $B$ by the mean value inequality. The theorem of Picard and Lindelöf (@thm:scv-picard-lindelof) gives a unique solution on an interval about $0$ for each initial value inside $B$. Its proof gives an interval $[-h, h]$ that depends only on the bound of $\mathbf{f}$ on $B$, its Lipschitz constant, and the distance of the initial value from the boundary of $B$. The solution is a smooth function of $t$ and of the initial value. This proves part 1 and part 3, with the open set of initial values in a smaller ball.

For part 2, let $\boldsymbol{\gamma}_1$ and $\boldsymbol{\gamma}_2$ be geodesics on the intervals $I_1$ and $I_2$ with the same initial data. Let $J$ be the set of $t \in I_1 \cap I_2$ with $\boldsymbol{\gamma}_1(t) = \boldsymbol{\gamma}_2(t)$ and $\boldsymbol{\gamma}_1'(t) = \boldsymbol{\gamma}_2'(t)$. It contains $0$, and it is closed in $I_1 \cap I_2$ because both curves are continuous with their velocities. It is open, since at $t_0 \in J$ both curves solve @eq:geo-equations in a chart at $\boldsymbol{\gamma}_1(t_0)$ with the same values at $t_0$, and the uniqueness part of @thm:scv-picard-lindelof applies. The interval $I_1 \cap I_2$ is connected, so $J = I_1 \cap I_2$. The union of the intervals of all such geodesics is $I_{\mathbf{w}}$, and the geodesics fit together on it.

For part 4, let $\boldsymbol{\beta}(t) = \boldsymbol{\gamma}_{\mathbf{w}}(\lambda t)$. In a chart its coordinates are $u(\lambda t)$ and $v(\lambda t)$, with the first derivatives $\lambda u'$, $\lambda v'$ and the second derivatives $\lambda^2 u''$, $\lambda^2 v''$. Each term of @eq:geo-equations gets the factor $\lambda^2$, so $\boldsymbol{\beta}$ is a geodesic. It has $\boldsymbol{\beta}(0) = \mathbf{p}$ and $\boldsymbol{\beta}'(0) = \lambda\mathbf{w}$, so it is $\boldsymbol{\gamma}_{\lambda\mathbf{w}}$ by part 2.
:::

Part 4 trades speed for time. A geodesic that starts with twice the speed covers the same track in half the time. We use this in @sec:geo-exponential to define the exponential map on a whole ball.

## The sphere and the cylinder

::: proposition prop:geo-sphere (Geodesics of the sphere)
Let $\mathbf{p}$ be a point of the unit sphere and $\mathbf{w} \in T_{\mathbf{p}}S^2$ with $\mathbf{w} \ne \mathbf{0}$. The geodesic with $\boldsymbol{\gamma}(0) = \mathbf{p}$ and $\boldsymbol{\gamma}'(0) = \mathbf{w}$ is
$$ \boldsymbol{\gamma}_{\mathbf{w}}(t) = \cos(\lVert \mathbf{w} \rVert t)\,\mathbf{p} + \sin(\lVert \mathbf{w} \rVert t)\,\frac{\mathbf{w}}{\lVert \mathbf{w} \rVert} , \qquad t \in \mathbb{R} . $$ {#eq:geo-sphere}
So the geodesics of the sphere are the great circles, run with constant speed, and the constant curves.
:::

::: proof
The vectors $\mathbf{p}$ and $\mathbf{w}/\lVert \mathbf{w} \rVert$ are orthonormal, so the curve lies on the sphere. It has the right point and velocity at $t = 0$, and $\boldsymbol{\gamma}'' = -\lVert \mathbf{w} \rVert^2\,\boldsymbol{\gamma}$ is normal to the sphere at $\boldsymbol{\gamma}(t)$. So it is a geodesic, and by @thm:geo-existence it is the only one. Its track is the great circle in the plane spanned by $\mathbf{p}$ and $\mathbf{w}$.
:::

Through two points of the sphere that are not opposite there is one great circle. It gives two geodesic arcs between them, a short one and a long one, and both are geodesics. So a geodesic need not be the shortest curve between its end points. Through two opposite points there are infinitely many great circles.

::: proposition prop:geo-cylinder (Geodesics of the cylinder)
The geodesics of the cylinder $x^2 + y^2 = 1$ are the curves
$$ \boldsymbol{\gamma}(t) = \big(\cos(u_0 + at), \sin(u_0 + at), z_0 + bt\big) $$
with constants $u_0$, $z_0$, $a$, $b$. For $a \ne 0 \ne b$ this is a helix, for $b = 0$ a circle, and for $a = 0$ a line.
:::

::: proof
The map $\boldsymbol{\varphi}(u, z) = (\cos u, \sin u, z)$ from the plane to the cylinder has $E = G = 1$ and $F = 0$ in the coordinates $(u, z)$, so it is a local isometry by @thm:ffm-isometry-criterion. The plane geodesics are the lines $(u_0 + at, z_0 + bt)$, and by @prop:geo-isometry their images are geodesics. Each point of the cylinder is $\boldsymbol{\varphi}(u_0, z_0)$ for some $(u_0, z_0)$, and $d\boldsymbol{\varphi}$ maps $\mathbb{R}^2$ onto the tangent plane there. So for each initial point and velocity, one of the curves has these initial data, and by @thm:geo-existence it is the geodesic.
:::

The cylinder shows how unlike lines geodesics can be. Through two points of the cylinder that are not on one line of the cylinder, there are infinitely many geodesics. They are the images of the segments from $(u_0, z_0)$ to $(u_1 + 2\pi k, z_1)$ for $k \in \mathbb{Z}$, which wind round the cylinder $k$ times. @fig:geo-cylinder shows the three kinds.

::: figure fig:geo-cylinder {fig=g3-geo-cylinder width=1.0}
Left: three geodesics of the cylinder $x^2 + y^2 = 1$ through one point, a helix, a circle and a line. Right: the cylinder cut along a line and unrolled by $(\cos u, \sin u, z) \mapsto (u, z)$. The three curves become straight lines, and the helix leaves the right edge and returns at the left edge. The computer checked that the acceleration of the helix is along the normal of the cylinder, and that unrolling keeps its length, to $10^{-4}$.
:::

::: check chk:geo-geodesics
1. Is the curve $\boldsymbol{\gamma}(t) = (\cos t^2, \sin t^2, 0)$ on the unit sphere a geodesic? Is its track the track of a geodesic?
2. Write @eq:geo-equations for the plane in the polar chart of @ex:egr-polar. The line $y = 1$, run as $(t, 1)$, is $r = \sqrt{1 + t^2}$, $\theta = \operatorname{arccot} t$ in this chart. Check that it satisfies the first equation.
3. Which circles $x^2 + y^2 = 1$, $z = c$ of the cylinder are geodesics?
:::
