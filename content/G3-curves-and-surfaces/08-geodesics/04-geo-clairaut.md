---
title: Geodesics on surfaces of revolution
---

The geodesic equations can rarely be solved in closed form. On a surface of revolution the rotations about the axis are isometries, and this symmetry gives a quantity that stays constant along each geodesic. It reduces the system of order two to one equation of order one, which we can integrate.

In this section $\mathbf{x}(u, v) = (\varphi(v)\cos u, \varphi(v)\sin u, \psi(v))$ is a surface of revolution with $\varphi > 0$, so that $r = \varphi(v)$ is the distance from the axis. We do not assume that the profile curve has unit speed. Then $E = \varphi^2$, $F = 0$ and $G = \varphi'^2 + \psi'^2$, a function of $v$ alone, and @eq:egr-christoffel-orthogonal gives
$$ \Gamma^1_{12} = \frac{\varphi'}{\varphi} , \qquad \Gamma^2_{11} = -\frac{\varphi\varphi'}{G} , \qquad \Gamma^2_{22} = \frac{G'}{2G} , $$ {#eq:geo-revolution-symbols}
with the other three symbols zero. For $G = 1$ these are the symbols of @ex:egr-revolution.

## Clairaut's relation

Let $\boldsymbol{\gamma}(t) = \mathbf{x}(u(t), v(t))$ be a curve with unit speed, and let $\theta \in [0, \pi]$ be the angle between $\boldsymbol{\gamma}'$ and the parallel through $\boldsymbol{\gamma}(t)$, that is, between $\boldsymbol{\gamma}'$ and $\mathbf{x}_u$. Since $\langle \boldsymbol{\gamma}', \mathbf{x}_u \rangle = Eu' = \varphi^2 u'$ and $\lVert \mathbf{x}_u \rVert = \varphi$,
$$ \cos\theta = \varphi\,u' , \qquad r\cos\theta = \varphi^2 u' . $$ {#eq:geo-clairaut-angle}

::: theorem thm:geo-clairaut (Clairaut's relation)
Let $\boldsymbol{\gamma}$ be a geodesic with unit speed on the surface of revolution. Then
$$ r\cos\theta = \varphi^2 u' = c $$ {#eq:geo-clairaut-integral}
is constant along $\boldsymbol{\gamma}$. Conversely, a curve with unit speed for which $\varphi^2 u'$ is constant, and which is not a parallel on any interval of $t$, is a geodesic.
:::

::: proof
With @eq:geo-revolution-symbols, the first equation of @eq:geo-equations is $u'' + 2(\varphi'/\varphi)\,u'v' = 0$. Multiply it by $\varphi^2$. Since $(\varphi^2)' = 2\varphi\varphi' v'$, it becomes $(\varphi^2 u')' = 0$. So the first equation holds exactly when $\varphi^2 u'$ is constant, and by @eq:geo-clairaut-angle this is $r\cos\theta$.

For the converse, the first equation holds, and we must prove the second. The curve has unit speed, so $\varphi^2 u'^2 + G\,v'^2 = 1$. The derivative of this equation is
$$ 2\varphi\varphi' v'\,u'^2 + 2\varphi^2 u'u'' + G' v'^3 + 2G\,v'v'' = 0 . $$
By the first equation, $\varphi^2 u'' = -2\varphi\varphi'\,u'v'$, so the second term is $-4\varphi\varphi'\,u'^2 v'$, and
$$ 2G\,v' \Big( v'' - \frac{\varphi\varphi'}{G}\,u'^2 + \frac{G'}{2G}\,v'^2 \Big) = 0 . $$
The bracket is the left side of the second equation. So the second equation holds where $v' \ne 0$. If $v' = 0$ on an interval, the curve is a parallel there. Otherwise the points with $v' \ne 0$ are dense, and by continuity the second equation holds everywhere.
:::

A meridian has $u' = 0$, so $c = 0$. A parallel $v = v_0$ with unit speed has $\theta = 0$ and $c = \varphi(v_0)$, constant, but it is a geodesic only when $\varphi'(v_0) = 0$, as @eq:geo-kg-lines showed. This is why the converse excludes the parallels. On the cylinder $r = 1$, and Clairaut's relation says that $\theta$ is constant: the geodesics are the helices of @prop:geo-cylinder.

@fig:geo-clairaut shows a geodesic of a surface that is narrow in the middle. As it climbs into the narrow part, $r$ goes down, so $\cos\theta$ goes up and the geodesic turns toward the parallels.

::: figure fig:geo-clairaut {fig=g3-geo-clairaut width=1.0}
Left: a geodesic of the surface of revolution with $\varphi(v) = 1 + 0.35\sin(1.5v)$ and $\psi(v) = v$, from $v = -2$ to $v = 2$, with the angle $\theta$ between the geodesic and the parallel at one point. Right: along the geodesic, as functions of the arc length $s$, the radius $r$, the cosine of $\theta$, and their product $r\cos\theta$, which stays constant. The computer solved @eq:geo-equations with the Runge-Kutta method of @alg:geo-integrate and checked that the speed stays $1$ and $r\cos\theta$ stays constant, to $10^{-9}$.
:::

## The geodesics from the constant

Clairaut's relation tells us where a geodesic can go. Since $\lvert \cos\theta \rvert \le 1$, a geodesic with the constant $c$ stays in the region $r \ge \lvert c \rvert$, and where $r = \lvert c \rvert$ it is tangent to the parallel. From $\varphi^2 u' = c$ and $\varphi^2 u'^2 + G\,v'^2 = 1$ we get
$$ u' = \frac{c}{\varphi^2} , \qquad v'^2 = \frac{\varphi^2 - c^2}{G\,\varphi^2} . $$ {#eq:geo-clairaut-speeds}
So $v$ is monotone on each interval where $r > \lvert c \rvert$, and there the track is the graph of a function $u(v)$ with
$$ \frac{du}{dv} = \pm \frac{c\,\sqrt{G}}{\varphi\,\sqrt{\varphi^2 - c^2}} . $$ {#eq:geo-clairaut-quadrature}
At a point where $\varphi(v_1) = \lvert c \rvert \ne 0$ and $\varphi'(v_1) \ne 0$ we have $v' = 0$, and the second equation of @eq:geo-equations gives
$$ v'' = \frac{\varphi\varphi'}{G}\,u'^2 = \frac{c^2\,\varphi'}{\varphi^3\,G} \ne 0 . $$ {#eq:geo-turning}
So $v$ has a strict minimum or maximum there, and the geodesic touches the parallel $r = \lvert c \rvert$ and turns back. The sign of $v''$ is the sign of $\varphi'$, so the geodesic turns back toward the wider part of the surface.

A surface that is a closed subset of $\mathbb{R}^3$, such as the paraboloid or the torus below, has the property that its geodesics are defined for all $t$. Indeed, let a geodesic with unit speed be defined on $(a, b)$ with $b < \infty$. It has unit speed, so $\boldsymbol{\gamma}(t)$ converges as $t \to b$ to a point $\mathbf{q}$ of the closed set $S$. By parts 3 and 4 of @thm:geo-existence there is $\tau > 0$ such that each geodesic of unit speed that starts near $\mathbf{q}$ is defined on $(-\tau, \tau)$. Start such a geodesic at the time $b - \tau/2$ with the data of $\boldsymbol{\gamma}$, and by uniqueness it extends $\boldsymbol{\gamma}$ beyond $b$.

::: example ex:geo-paraboloid (The paraboloid)
Take the paraboloid $z = x^2 + y^2$ with the chart $\mathbf{x}(u, r) = (r\cos u, r\sin u, r^2)$, $r > 0$. Here $\varphi(r) = r$ and $G = 1 + 4r^2$. A geodesic with the constant $c > 0$ that comes in from the circle $r = R$ moves inward with $u$ increasing. By @eq:geo-clairaut-speeds its speed toward the axis is $\sqrt{(r^2 - c^2)/((1 + 4r^2)r^2)}$. This speed is bounded below on each interval $c + \eta \le r \le R$, and near $r = c$ it behaves like a constant times $\sqrt{r - c}$, so the geodesic reaches the circle $r = c$ in finite time. There it turns back by @eq:geo-turning, since $\varphi' = 1 > 0$, and goes out again. On the way in, $u$ grows by
$$ \Delta u(R) = \int_c^R \frac{c\,\sqrt{1 + 4r^2}}{r\,\sqrt{r^2 - c^2}}\,dr > \int_c^R \frac{2c}{r}\,dr = 2c\log\frac{R}{c} . $$ {#eq:geo-paraboloid-turn}
The integral converges at $r = c$, and $\Delta u(R) \to \infty$ as $R \to \infty$.

The reflection in the plane through the axis and the turning point is an isometry of the paraboloid. Let the turning point be $\boldsymbol{\gamma}(0)$, with the longitude $u_0$. The reflected curve run backward, $t \mapsto \sigma(\boldsymbol{\gamma}(-t))$, is a geodesic by @prop:geo-isometry, and it has the same point and the same velocity as $\boldsymbol{\gamma}$ at $t = 0$. By uniqueness it is $\boldsymbol{\gamma}$, so $r(-t) = r(t)$ and $u(-t) = 2u_0 - u(t)$. When $u(t) - u_0 = k\pi$ for an integer $k$, the two points $\boldsymbol{\gamma}(t)$ and $\boldsymbol{\gamma}(-t)$ agree. So a geodesic that comes in from a circle $r = R$ with $2c\log(R/c) > k\pi$ crosses itself at least $k$ times, and a geodesic that comes in from far enough out crosses itself as often as we like.
:::

@fig:geo-paraboloid shows two geodesics that come in from the circle $r = 1.6$. With $c = 0.25$ the angle of @eq:geo-paraboloid-turn is $1.964$, and with $c = 0.6$ it is $2.312$. Both are less than $\pi$, so neither geodesic crosses itself in the figure. A geodesic that comes in from much farther out crosses itself many times.

::: figure fig:geo-paraboloid {fig=g3-geo-paraboloid width=1.0}
Two geodesics of the paraboloid $z = x^2 + y^2$ that come in from the circle $r = 1.6$ with the Clairaut constants $c = 0.25$ and $c = 0.6$. They turn on the circles $r = c$ and go out again. Left: in space. Right: seen from above, with the circles $r = c$ dashed. The computer checked that the least value of $r$ is $c$, and that the angle turned on the way in is the integral of @eq:geo-paraboloid-turn, to $10^{-6}$.
:::

## The torus

On the torus with $\varphi(v) = A + R\cos v$ and $\psi(v) = R\sin v$, where $A > R > 0$, the radius $r$ runs from $A - R$ on the inner equator to $A + R$ on the outer equator. Clairaut's relation sorts the geodesics by their constant $c$. Let $c \ge 0$, by a reflection if needed.

If $c = 0$, the geodesic is a meridian circle. If $c < A - R$, then $r > c$ everywhere, and by @eq:geo-clairaut-speeds $v'^2 \ge ((A - R)^2 - c^2)/(R^2(A + R)^2) > 0$. So $v$ is monotone with a speed bounded below, and the geodesic winds round the tube again and again, through the hole and round the outside. If $A - R < c < A + R$, the geodesic stays in the outer part where $r \ge c$, between the two parallels with $\varphi(v) = c$. At these parallels $\varphi' = -R\sin v \ne 0$, so by @eq:geo-turning it turns back at each of them. It swings between them and never reaches the inner equator. If $c = A + R$, the geodesic is the outer equator. If $c = A - R$, the geodesic is the inner equator or never reaches it: a geodesic that touched the inner equator would be tangent to it there, and by uniqueness would be the equator.

::: figure fig:geo-torus-types {fig=g3-geo-torus-types width=1.0}
Two geodesics of the torus with $A = 2$ and $R = 0.8$, both from the outer equator. Left: $c = 0.8 < A - R$, and the geodesic winds round the tube through the hole again and again. Right: $A - R < c = 2.2 < A + R$, and the geodesic stays on the outer part, where it swings between the two parallels $r = c$. The computer checked that $r\cos\theta$ stays equal to $c$, to $10^{-9}$.
:::

The opening figure @fig:geo-opening shows geodesics of the same torus from one point in twelve directions. Those that start near the direction of the parallel have $c$ near $r$ and stay outside, and those that start near the direction of the meridian have small $c$ and wind through the hole.

::: check chk:geo-clairaut
1. A geodesic of the unit sphere has the Clairaut constant $c = 1/2$. What is the highest latitude that it reaches? Which great circle is it?
2. Why does Clairaut's relation give the geodesics of the cylinder at once?
3. On the torus with $A = 2$ and $R = 0.8$, a geodesic starts on the outer equator at the angle $\theta$ with it. For which $\theta$ does it reach the inner equator?
:::
