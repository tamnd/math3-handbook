---
title: Geodesics on surfaces of revolution
---

The geodesic equations can rarely be solved in closed form. On a surface of revolution the rotations about the axis are isometries, and this symmetry gives a quantity that stays constant along each geodesic. It reduces the system of order two to one equation of order one, which we can integrate.

In this section $\mathbf{x}(u, v) = (\varphi(v)\cos u, \varphi(v)\sin u, \psi(v))$ is a surface of revolution with $\varphi > 0$, so that $r = \varphi(v)$ is the distance from the axis. We do not assume that the profile curve has unit speed. Then $E = \varphi^2$, $F = 0$ and $G = \varphi'^2 + \psi'^2$, a function of $v$ only, and @eq:egr-christoffel-orthogonal gives
$$ \Gamma^1_{12} = \frac{\varphi'}{\varphi} , \qquad \Gamma^2_{11} = -\frac{\varphi\varphi'}{G} , \qquad \Gamma^2_{22} = \frac{G'}{2G} , $$ {#eq:geo-revolution-symbols}
with the other three symbols zero. For $G = 1$ these are the symbols of @ex:egr-revolution.

## Clairaut's relation

Let $\boldsymbol{\gamma}(t) = \mathbf{x}(u(t), v(t))$ be a curve with unit speed, and let $\theta \in [0, \pi]$ be the angle between $\boldsymbol{\gamma}'$ and the parallel through $\boldsymbol{\gamma}(t)$, that is, between $\boldsymbol{\gamma}'$ and $\mathbf{x}_u$. Since $\langle \boldsymbol{\gamma}', \mathbf{x}_u \rangle = Eu' = \varphi^2 u'$ and $\lVert \mathbf{x}_u \rVert = \varphi$,
$$ \cos\theta = \varphi\,u' , \qquad r\cos\theta = \varphi^2 u' . $$ {#eq:geo-clairaut-angle}

::: theorem thm:geo-clairaut (Clairaut's relation)
Let $\boldsymbol{\gamma}$ be a geodesic with unit speed on the surface of revolution. Then
$$ r\cos\theta = \varphi^2 u' = c $$ {#eq:geo-clairaut-integral}
is constant along $\boldsymbol{\gamma}$. This is **Clairaut's relation**. Conversely, a curve with unit speed for which $\varphi^2 u'$ is constant, and which is not a parallel on any interval of $t$, is a geodesic.
:::

::: proof
With @eq:geo-revolution-symbols, the first equation of @eq:geo-equations is $u'' + 2(\varphi'/\varphi)\,u'v' = 0$. Multiply it by $\varphi^2$. Since $(\varphi^2)' = 2\varphi\varphi' v'$, it becomes $(\varphi^2 u')' = 0$. So the first equation holds exactly when $\varphi^2 u'$ is constant, and by @eq:geo-clairaut-angle this is $r\cos\theta$.

For the converse, the first equation holds, and we must prove the second. The curve has unit speed, so $\varphi^2 u'^2 + G\,v'^2 = 1$. The derivative of this equation is
$$ 2\varphi\varphi' v'\,u'^2 + 2\varphi^2 u'u'' + G' v'^3 + 2G\,v'v'' = 0 . $$
By the first equation, $\varphi^2 u'' = -2\varphi\varphi'\,u'v'$, so the second term is $-4\varphi\varphi'\,u'^2 v'$, and
$$ 2G\,v' \Big( v'' - \frac{\varphi\varphi'}{G}\,u'^2 + \frac{G'}{2G}\,v'^2 \Big) = 0 . $$
The bracket is the left side of the second equation. So the second equation holds where $v' \ne 0$. If $v' = 0$ on an interval, the curve is a parallel there. Otherwise the points with $v' \ne 0$ are dense, and by continuity the second equation holds everywhere.
:::

::: lean thm:geo-clairaut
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

## The torus

On the torus with $\varphi(v) = A + R\cos v$ and $\psi(v) = R\sin v$, where $A > R > 0$, the radius $r$ runs from $A - R$ on the inner equator to $A + R$ on the outer equator. Clairaut's relation sorts the geodesics by their constant $c$. Let $c \ge 0$, by a reflection if needed.

If $c = 0$, the geodesic is a meridian circle. If $c < A - R$, then $r > c$ everywhere, and by @eq:geo-clairaut-speeds $v'^2 \ge ((A - R)^2 - c^2)/(R^2(A + R)^2) > 0$. So $v$ is monotone with a speed bounded below, and the geodesic winds round the tube again and again, through the hole and round the outside. If $A - R < c < A + R$, the geodesic stays in the outer part where $r \ge c$, between the two parallels with $\varphi(v) = c$. At these parallels $\varphi' = -R\sin v \ne 0$, so by @eq:geo-turning it turns back at each of them. It swings between them and never reaches the inner equator. If $c = A + R$, the geodesic is the outer equator. If $c = A - R$, the geodesic is the inner equator or never reaches it: a geodesic that touched the inner equator would be tangent to it there, and by uniqueness would be the equator.

@fig:geo-opening, at the start of the chapter, shows both kinds on the torus with $A = 2$ and $R = 0.8$, from one point in twelve directions. Those that start near the direction of the parallel have $c$ near $r$ and swing on the outer part. Those that start near the direction of the meridian have small $c$ and wind through the hole.

::: check chk:geo-clairaut
1. A geodesic of the unit sphere has the Clairaut constant $c = 1/2$. What is the highest latitude that it reaches? Which great circle is it?
2. Why does Clairaut's relation give the geodesics of the cylinder at once?
3. On the torus with $A = 2$ and $R = 0.8$, a geodesic starts on the outer equator at the angle $\theta$ with it. For which $\theta$ does it reach the inner equator?
:::
