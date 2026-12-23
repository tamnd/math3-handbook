---
title: Great circles and distance
---

The unit sphere is the set $S^2 = \{ x \in \mathbb{R}^3 : \langle x, x \rangle = 1 \}$ of the vectors of length $1$. Its points are the points of our geometry, and its lines come from planes through $0$.

## Great circles

A plane through $0$ cuts the sphere in a circle of radius $1$.

::: definition def:sph-great-circle (Great circle)
A **great circle** is the intersection of $S^2$ with a plane through $0$. For a unit vector $n$, the great circle with the pole $n$ is the set $C_n = \{ x \in S^2 : \langle n, x \rangle = 0 \}$.
:::

::: lean def:sph-great-circle
:::

The vectors $n$ and $-n$ give the same great circle, so each great circle has two poles. The equator is the great circle with the poles $(0, 0, \pm 1)$, and the meridians are the great circles through these two poles. The other parallels of latitude are not great circles.

::: definition def:sph-antipodal (Antipodal points)
The points $x$ and $-x$ of $S^2$ are **antipodal points**. The point $-x$ is the antipode of $x$, and the map $x \mapsto -x$ is the antipodal map.
:::

::: lean def:sph-antipodal
:::

If $x$ lies on a great circle, then $-x$ lies on it too, since $\langle n, -x \rangle = -\langle n, x \rangle$. So each great circle is a union of antipodal pairs.

::: proposition prop:sph-great-circles-meet (Great circles and points) {lean="none: this library has not stated it yet"}
1. Two distinct great circles meet in exactly two points, and these points are antipodal.
2. Two points $x$ and $y$ of $S^2$ with $y \ne \pm x$ lie on exactly one great circle. Its pole is $(x \times y) / |x \times y|$.
3. Two antipodal points lie on infinitely many great circles.
:::

::: proof
(1) Let the poles be $n$ and $m$, with $m \ne \pm n$. The two planes are distinct, so they meet in a line through $0$. The cross product $n \times m$ is orthogonal to $n$ and to $m$, and it is not $0$, so it spans this line. The line meets the sphere at the two points $\pm u$ with $u = (n \times m) / |n \times m|$.

(2) The vectors $x$ and $y$ are linearly independent, so they span exactly one plane through $0$. The vector $x \times y$ is orthogonal to this plane and is not $0$.

(3) Each plane through the line spanned by $x$ contains $x$ and $-x$, and there are infinitely many such planes.
:::

By part (1), two lines always meet, so there are no parallels. Part (3) shows that the incidence axiom I1 of @def:hax-incidence-geometry fails on the sphere. We repair this in @sec:sph-elliptic. @fig:sph-great-circles shows parts (1) and (2).

::: figure fig:sph-great-circles {fig=g2-sph-great-circles width=1}
(a) The great circles with the poles $n$ and $m$ cross at $u$ and at its antipode $-u$, which is hidden behind the sphere. (b) The distance of $x$ and $y$ is the angle $d$ between them at the centre $0$.
:::

## The spherical distance

::: definition def:sph-distance (Spherical distance)
The **spherical distance** of two points $x$ and $y$ of $S^2$ is $d(x, y) = \arccos \langle x, y \rangle$, a number in $[0, \pi]$.
:::

::: lean def:sph-distance
:::

The distance is $0$ exactly when $x = y$, and it is $\pi$ exactly when $y = -x$. It is also a length. Let $y \ne \pm x$, and let $u$ be the unit vector in the direction of $y - \langle x, y \rangle x$, the part of $y$ orthogonal to $x$. With $d = d(x, y)$ we get $y = \cos d \, x + \sin d \, u$. The curve

$$\gamma(t) = \cos t \, x + \sin t \, u, \quad 0 \le t \le d,$$

runs along the great circle through $x$ and $y$ from $x$ to $y$. Its speed is $|\gamma'(t)| = |-\sin t \, x + \cos t \, u| = 1$, so its length is $d$. The image of $\gamma$ is the shorter [arc]{.idx} $xy$ of the great circle from $x$ to $y$. On the Earth, with radius $6371$ km, the distance in kilometres is $6371 \, d(x, y)$.

## The triangle inequality

::: theorem thm:sph-triangle-inequality (Triangle inequality)
For each three points $x$, $y$, $z$ of $S^2$,
$$d(x, z) \le d(x, y) + d(y, z).$$
When $d(x, y) + d(y, z) \le \pi$, equality holds exactly when $y$ lies on the arc $xz$.
:::

::: proof
Let $a = d(x, y)$ and $b = d(y, z)$. If $a + b \ge \pi$, the inequality holds because $d(x, z) \le \pi$. If $a = 0$ or $b = 0$, it holds with equality. So let $0 < a$, $0 < b$ and $a + b < \pi$. As above, write
$$x = \cos a \, y + \sin a \, u, \qquad z = \cos b \, y + \sin b \, v,$$
with unit vectors $u$ and $v$ orthogonal to $y$. Then
$$\langle x, z \rangle = \cos a \cos b + \sin a \sin b \, \langle u, v \rangle \ge \cos a \cos b - \sin a \sin b = \cos(a + b),$$
since $\langle u, v \rangle \ge -1$ and $\sin a \sin b > 0$. The function arccos decreases on $[-1, 1]$, so $d(x, z) \le a + b$.

Equality holds exactly when $\langle u, v \rangle = -1$, that is, when $v = -u$. Then $x$, $y$ and $z$ lie on the great circle through $y$ in the plane of $y$ and $u$. The point $x$ is at the angle $a$ on one side of $y$ and $z$ is at the angle $b$ on the other side, so $y$ lies on the arc $xz$.
:::

::: lean thm:sph-triangle-inequality
:::

So $(S^2, d)$ is a metric space, and the arcs of great circles are its shortest paths. They play the part of the segments of the plane.

::: check chk:sph-great-circles
1. Compute $d(x, y)$ for $x = (1, 0, 0)$ and $y = (1, 1, 0)/\sqrt{2}$, and for $x = (0, 0, 1)$ and $y = (0, 0, -1)$.
2. Find a pole of the great circle through $(1, 0, 0)$ and $(0, 0, 1)$. Which coordinate is $0$ on this circle?
3. Where do the great circles $x_3 = 0$ and $x_1 = 0$ meet?
:::
