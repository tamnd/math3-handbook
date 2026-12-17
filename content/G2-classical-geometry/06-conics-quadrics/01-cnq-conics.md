---
title: Conics in the plane
---

We start in the plane, with a point, a line and a ratio. Later in this section we show that the curves we get are the sections of a cone.

::: definition def:cnq-conic-focus (Focus, directrix and eccentricity)
Let $F$ be a point, let $\ell$ be a line that does not pass through $F$, and let $e > 0$. The set of the points $P$ with
$$|PF| = e \, d(P, \ell)$$
is the conic with **focus** $F$, **directrix** $\ell$ and **eccentricity** $e$. Here $d(P, \ell)$ is the distance from $P$ to the line $\ell$.
:::

::: definition def:cnq-eccentricity (Ellipse, parabola and hyperbola)
The conic of @def:cnq-conic-focus is an **ellipse** when $e < 1$, a parabola when $e = 1$, and a **hyperbola** when $e > 1$.
:::

@fig:cnq-focus-directrix shows the three cases with the same focus and directrix. For $e < 1$ each point of the curve is nearer to $F$ than to $\ell$, and the curve is closed. For $e > 1$ the curve has points on both sides of $\ell$.

::: figure fig:cnq-focus-directrix {fig=g2-cnq-focus-directrix width=1.0}
The conics with focus $F = (1, 0)$, directrix $\ell$ the line $x = 0$, and eccentricity $1/2$, $1$ and $2$. For the point $P$ with foot $D$ on $\ell$, the length $|PF|$ is $e$ times the length $|PD|$.
:::

## The normal position

Coordinates make the curves concrete. For $e \ne 1$ take $a > 0$, put the focus at $F = (ae, 0)$ and let $\ell$ be the line $x = a/e$. A point $P = (x, y)$ is on the conic when $(x - ae)^2 + y^2 = e^2 (x - a/e)^2 = (ex - a)^2$. Expand both sides. The terms $-2aex$ cancel, and we get
$$x^2 (1 - e^2) + y^2 = a^2 (1 - e^2).$$
Let $b > 0$ with $b^2 = a^2 |1 - e^2|$, and divide by $a^2 (1 - e^2)$. For $e < 1$ we get the [ellipse in normal position]{.idx} and for $e > 1$ the hyperbola in normal position:
$$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1, \qquad \frac{x^2}{a^2} - \frac{y^2}{b^2} = 1.$$
The equations do not change when $x$ becomes $-x$. So the point $(-ae, 0)$ and the line $x = -a/e$ are a second focus and a second directrix. For $e = 1$ put $F = (p, 0)$ and let $\ell$ be the line $x = -p$. Then $(x - p)^2 + y^2 = (x + p)^2$, which gives the parabola $y^2 = 4px$.

Let $c = ae$ be the distance from the centre to a focus. Then $c^2 = a^2 - b^2$ for the ellipse and $c^2 = a^2 + b^2$ for the hyperbola, and $e = c/a$ in both cases. The numbers $a$ and $b$ are the half axes. A circle $x^2 + y^2 = a^2$ is the case $b = a$ of the ellipse equation, with $c = 0$; it has no directrix, and we give it the eccentricity $0$.

## Two foci

The next theorem gives the definitions that you meet first in school: the ellipse as the set of points with a fixed sum of distances to two points, and the hyperbola with a fixed difference.

::: theorem thm:cnq-two-foci (Two foci)
Let $c > 0$, $F_1 = (-c, 0)$ and $F_2 = (c, 0)$.

1. Let $a > c$ and $b^2 = a^2 - c^2$. The points $P$ with $|PF_1| + |PF_2| = 2a$ form the ellipse $x^2/a^2 + y^2/b^2 = 1$.
2. Let $0 < a < c$ and $b^2 = c^2 - a^2$. The points $P$ with $\bigl| |PF_1| - |PF_2| \bigr| = 2a$ form the hyperbola $x^2/a^2 - y^2/b^2 = 1$.
:::

::: proof
Let $P = (x, y)$, $r_1 = |PF_1|$ and $r_2 = |PF_2|$. Then $r_1^2 = (x + c)^2 + y^2$ and $r_2^2 = (x - c)^2 + y^2$, so
$$r_1^2 - r_2^2 = 4cx.$$
(1) Let $P$ be on the ellipse. Then $y^2 = b^2 - b^2 x^2 / a^2$, and with $b^2 = a^2 - c^2$ we get $r_2^2 = c^2 x^2 / a^2 - 2cx + a^2 = (a - cx/a)^2$. Since $|x| \le a$ and $c < a$, the number $a - cx/a$ is positive, so $r_2 = a - cx/a$. In the same way $r_1 = a + cx/a$, and $r_1 + r_2 = 2a$. Conversely, let $r_1 + r_2 = 2a$. The displayed equation gives $r_1 - r_2 = 4cx / (2a)$, so $r_1 = a + cx/a$. Square this and put $r_1^2 = (x + c)^2 + y^2$. The terms $2cx$ cancel, and $a^2 - c^2 = x^2 (1 - c^2/a^2) + y^2$. This is $b^2 = b^2 x^2 / a^2 + y^2$, the equation of the ellipse.

(2) The same computation with $b^2 = c^2 - a^2$ gives $r_2^2 = (cx/a - a)^2$ and $r_1^2 = (cx/a + a)^2$. On the hyperbola $|x| \ge a$, so $|cx/a| \ge c > a$. Then $r_1$ and $r_2$ are $|cx/a + a|$ and $|cx/a - a|$, and their difference is $\pm 2a$. The converse is the computation of (1) with $r_1 + r_2 = \pm 2cx/a$.
:::

The proof also shows the link to the directrix: on the ellipse $r_2 = a - cx/a = e (a/e - x)$, which is $e$ times the distance from $P$ to the line $x = a/e$.

## The reflective property

A ray of light from one focus of an elliptic mirror passes through the other focus after one reflection. In the language of geometry, the two lines from a point of the ellipse to the foci make equal angles with the tangent line. @fig:cnq-reflective shows this property, and the property of the parabola that @exr:cnq-parabola-reflect asks you to prove.

::: figure fig:cnq-reflective {fig=g2-cnq-reflective width=1.0}
Left: the ellipse $x^2/4 + y^2 = 1$ with foci $F_{1,2} = (\pm\sqrt{3}, 0)$; the segments $PF_1$ and $PF_2$ make equal angles with the tangent at $P$. Right: the parabola $x^2 = 4y$ with focus $F = (0, 1)$; a vertical ray to $P$ and the segment $PF$ make equal angles with the tangent.
:::

::: proposition prop:cnq-reflective (Reflective property of the ellipse)
Let $P$ be a point of an ellipse with foci $F_1$ and $F_2$, and let $t$ be the tangent line at $P$. Then the segments $PF_1$ and $PF_2$ make equal angles with $t$, on the two sides of the normal at $P$.
:::

::: proof
The ellipse is the level curve $g = 2a$ of $g(X) = |XF_1| + |XF_2|$. The gradient of $X \mapsto |XF_i|$ at $P$ is the unit vector $u_i$ from $F_i$ to $P$, so the gradient of $g$ at $P$ is $u_1 + u_2$. This vector is not zero: $u_1 = -u_2$ would put $P$ on the segment $F_1 F_2$, where $g = 2c < 2a$. So $t$ is orthogonal to $u_1 + u_2$. Let $w$ be a direction vector of $t$. Then $w \cdot u_1 = w \cdot (-u_2)$. The vector $-u_2$ points from $P$ to $F_2$, and $u_1$ points from $F_1$ to $P$. So the angle between $w$ and the ray from $P$ to $F_2$ is the angle between $-w$ and the ray from $P$ to $F_1$.
:::

## Sections of a cone

Now we return to the cone. A right circular cone $K$ has a vertex $O$, an axis through $O$ and a half angle $\alpha$ with $0 < \alpha < 90^\circ$. It is the union of the lines through $O$ that make the angle $\alpha$ with the axis; these lines are the generators of $K$. A sphere inside $K$ with its centre on the axis touches $K$ along a circle. We call a sphere that touches $K$ along a circle and touches a plane $\Pi$ at one point a **Dandelin sphere** of $K$ and $\Pi$. @fig:cnq-dandelin shows the two Dandelin spheres of an ellipse.

::: figure fig:cnq-dandelin {fig=g2-cnq-dandelin width=0.58}
A cone with vertex $O$ and half angle $25^\circ$, cut by a plane in an ellipse. The small sphere and the large sphere touch the cone along the dashed circles and touch the plane at $F_1$ and $F_2$. The line of the cone through a point $P$ of the ellipse meets the circles at $Q_1$ and $Q_2$, and $|PF_1| + |PF_2| = |Q_1 Q_2|$.
:::

::: theorem thm:cnq-dandelin (Dandelin's theorem)
Let $K$ be a right circular cone with vertex $O$ and half angle $\alpha$, and let $\Pi$ be a plane that does not pass through $O$ and is not at right angles to the axis. Let $\gamma$ be the angle between $\Pi$ and a plane at right angles to the axis. Then $K \cap \Pi$ is a conic with eccentricity
$$e = \frac{\sin \gamma}{\cos \alpha}.$$
Its focus is the point where a Dandelin sphere touches $\Pi$, and its directrix is the line where $\Pi$ meets the plane of the circle of contact of the sphere and $K$.
:::

::: proof
Put $O$ at the origin and the axis on the $z$-axis. The generator in the direction $g(\varphi) = (\sin\alpha \cos\varphi, \sin\alpha \sin\varphi, \cos\alpha)$ is the line of the points $s \, g(\varphi)$. Let $\Pi$ be the plane $n \cdot x = d$ with a unit normal $n$. Since $O \notin \Pi$ we can take $d > 0$. Since $K$ does not change when $z$ becomes $-z$, we can also take $n_z \ge 0$, and then $n_z = \cos \gamma$.

The sphere with centre $C = (0, 0, t)$, $t > 0$, and radius $t \sin\alpha$ has the distance $t \sin \alpha$ from each generator, so it touches $K$. It touches each generator at the point $t \cos\alpha \, g(\varphi)$, at the height $t \cos^2 \alpha$. So the circle of contact lies in the plane $\Sigma$ given by $z = t \cos^2\alpha$. The sphere touches $\Pi$ when the distance $|t n_z - d|$ from $C$ to $\Pi$ is $t \sin \alpha$. The number $t = d / (n_z + \sin\alpha)$ solves this, so a Dandelin sphere exists. Let $F$ be its point of contact with $\Pi$. The planes $\Pi$ and $\Sigma$ are not parallel, so they meet in a line $\ell$.

Let $P$ be a point of $K \cap \Pi$, and let $Q$ be the point where the generator through $P$ meets the circle of contact. The segments $PF$ and $PQ$ are both tangent to the sphere from $P$, so they have the same length, $\sqrt{|PC|^2 - r^2}$ with $r = t\sin\alpha$. Let $h$ be the distance from $P$ to the plane $\Sigma$. The generator makes the angle $\alpha$ with the axis, so $|PQ| = h / \cos\alpha$. The plane $\Pi$ makes the angle $\gamma$ with $\Sigma$, so the distance from $P$ to $\ell$ inside $\Pi$ is $h / \sin\gamma$. Hence
$$|PF| = |PQ| = \frac{h}{\cos\alpha} = \frac{\sin\gamma}{\cos\alpha} \, d(P, \ell).$$
The point $F$ is not on $\ell$: otherwise $F$ would lie on the circle of contact, $\Pi$ would touch $K$ along a generator, and $\Pi$ would pass through $O$.
:::

So the section is an ellipse when $\gamma < 90^\circ - \alpha$, a parabola when $\gamma = 90^\circ - \alpha$ and the plane is parallel to a generator, and a hyperbola when $\gamma > 90^\circ - \alpha$. In the case of the ellipse, the equation $|t n_z - d| = t \sin\alpha$ has a second solution $t = d / (n_z - \sin\alpha)$, and the second sphere gives the second focus. @exr:cnq-dandelin-two-spheres asks you to prove the two-focus property with both spheres. A plane through $O$ cuts $K$ in the point $O$, in one generator or in two generators. These sets are the degenerate conics of the next section.

::: check chk:cnq-conics
1. Find the foci, the eccentricity and the directrices of the ellipse $x^2/25 + y^2/9 = 1$.
2. Find the equation of the conic with focus $(0, 0)$, directrix $x = 2$ and eccentricity $1$.
3. A cone with half angle $45^\circ$ is cut by a plane at the angle $30^\circ$ to the planes at right angles to the axis. Which conic is the section?
:::
