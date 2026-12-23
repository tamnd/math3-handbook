---
title: The hyperboloid model
---

The unit sphere is the set of vectors with $x \cdot x = 1$. Its cousin for the Lorentz form is the set with $\langle x, x \rangle = -1$. This set has two sheets, and we keep one.

::: definition def:hyb-hyperboloid (Hyperboloid model)
The **hyperboloid model** of the hyperbolic plane is the set
$$\mathbf{H}^2 = \{ x \in \mathbb{R}^3 : \langle x, x \rangle = -1, \ x_3 > 0 \},$$
with the distance of @def:hyb-distance and the lines of @def:hyb-line.
:::

::: lean def:hyb-hyperboloid
:::

Above each point $(x_1, x_2)$ of the plane lies exactly one point $(x_1, x_2, \sqrt{1 + x_1^2 + x_2^2})$ of $\mathbf{H}^2$. The lowest point $e_3 = (0, 0, 1)$ plays the part of the origin.

## Distance

Let $x$ and $y$ lie in $\mathbf{H}^2$. By @thm:hyb-reverse-cauchy-schwarz, $\langle x, y \rangle^2 \ge 1$ and $\langle x, y \rangle < 0$, so $-\langle x, y \rangle \ge 1$. The function $\cosh$ maps $[0, \infty)$ onto $[1, \infty)$ and increases there (@def:cosh). Its inverse is $\operatorname{arcosh}$.

::: definition def:hyb-distance (Distance)
The distance of two points $x$ and $y$ of $\mathbf{H}^2$ is the number $d(x, y) \ge 0$ with
$$\cosh d(x, y) = -\langle x, y \rangle.$$
:::

::: lean def:hyb-distance
:::

The distance is $0$ exactly when equality holds in @thm:hyb-reverse-cauchy-schwarz. Then $y = a x$, and $\langle y, y \rangle = -1$ and $y_3 > 0$ force $a = 1$. The triangle inequality is @thm:hyb-triangle-inequality below.

::: example ex:hyb-distance (Points along a branch)
Let $p(t) = (\sinh t, 0, \cosh t)$, a point of $\mathbf{H}^2$ for each real $t$. Then
$$-\langle p(s), p(t) \rangle = \cosh s \cosh t - \sinh s \sinh t = \cosh(t - s),$$
so $d(p(s), p(t)) = |t - s|$. The branch of @fig:hyb-light-cone is traced at unit speed.
:::

## Lines

On the sphere a great circle is cut out by a plane through $0$. We take the same lines here.

::: definition def:hyb-line (Hyperbolic line)
A **hyperbolic line** is a nonempty set $\mathbf{H}^2 \cap W$, where $W$ is a plane through $0$.
:::

::: lean def:hyb-line
:::

A plane through $0$ is $\{ x : a \cdot x = 0 \}$ for some $a \ne 0$. With $n = J a$ it is $n^{\perp}$, and we call $n$ a normal of the line $\mathbf{H}^2 \cap n^{\perp}$.

::: proposition prop:hyb-line-normal (Normals of lines) {lean="none: this library has not stated it yet"}
Let $n \ne 0$. The plane $n^{\perp}$ meets $\mathbf{H}^2$ if and only if $n$ is spacelike.
:::

::: proof
If $n^{\perp}$ holds a point $x$ of $\mathbf{H}^2$, then $n$ lies in $x^{\perp}$, and $n$ is spacelike by @lem:hyb-complement. Conversely, let $n$ be spacelike. An orthogonal basis of $n^{\perp}$ (@thm:form-orthogonal-basis), together with $n$, is an orthogonal basis of $\mathbb{R}^3$. By Sylvester's law it has one vector $v$ with $\langle v, v \rangle < 0$, and $v \ne n$. A multiple of $v$ is a point of $\mathbf{H}^2$ in $n^{\perp}$.
:::

From now on a normal is a unit normal, with $\langle n, n \rangle = 1$. It is fixed up to sign, and we write $L_n$ for the line with the normal $n$ (@fig:hyb-lines).

::: figure fig:hyb-lines {fig=g2-hyb-lines width=0.72}
The plane with the normal $m = (\cosh 0.6, 0, \sinh 0.6)$ cuts the sheet in a hyperbolic line through $p = (\sinh 0.6, 0, \cosh 0.6)$. The normal lies outside the light cone. In the Euclidean sense it is not perpendicular to the plane.
:::

Let $p$ lie on $L_n$. The line $n^{\perp} \cap p^{\perp}$ holds a vector $u$ with $\langle u, u \rangle = 1$, by @lem:hyb-complement, and $p$ and $u$ span $n^{\perp}$. A vector $a p + b u$ lies in $\mathbf{H}^2$ when $b^2 - a^2 = -1$ and $a > 0$, by part 2 of @thm:hyb-reverse-cauchy-schwarz. So
$$L_n = \{ \gamma(t) = \cosh t \, p + \sinh t \, u : t \in \mathbb{R} \},$$
and as in @ex:hyb-distance, $d(\gamma(s), \gamma(t)) = |t - s|$. Each line is a copy of $\mathbb{R}$.

::: proposition prop:hyb-unique-line (The line through two points) {lean="none: this library has not stated it yet"}
Through two distinct points $x$ and $y$ of $\mathbf{H}^2$ passes exactly one hyperbolic line. A normal of it is $J(x \times y)$, scaled to $\langle n, n \rangle = 1$.
:::

::: proof
The points are not multiples of each other, so they span one plane through $0$. For $n = J(x \times y)$ we have $\langle n, x \rangle = (x \times y) \cdot x = 0$, and in the same way $\langle n, y \rangle = 0$. The cross product is not $0$ (@def:cross-product).
:::

## Angles and the triangle inequality

Let $x \ne y$ be points at the distance $a$. The vector $x + \langle x, y \rangle y$ lies in $y^{\perp}$, and its form with itself is $\langle x, y \rangle^2 - 1 = \sinh^2 a$. So
$$x = \cosh a \, y + \sinh a \, u$$
for a unit vector $u$ of $y^{\perp}$, the direction from $y$ to $x$. On $y^{\perp}$ the form is an inner product.

::: definition def:hyb-angle (Angle)
Let $x$ and $z$ be points other than $y$, with the directions $u$ and $v$ from $y$. The angle at $y$ between the segments to $x$ and to $z$ is the number $\theta$ in $[0, \pi]$ with $\cos \theta = \langle u, v \rangle$.
:::

::: lean def:hyb-angle
:::

::: theorem thm:hyb-triangle-inequality (Triangle inequality) {lean="none: the proof is long and is left to a later pass"}
For points $x$, $y$, $z$ of $\mathbf{H}^2$ with $a = d(y, x)$, $b = d(y, z)$ and the angle $\theta$ at $y$,
$$\cosh d(x, z) = \cosh a \cosh b - \sinh a \sinh b \cos \theta.$$
So $d(x, z) \le d(x, y) + d(y, z)$, with equality exactly when $y$ lies on the line through $x$ and $z$, between them.
:::

::: proof
For $a, b > 0$ write $x = \cosh a \, y + \sinh a \, u$ and $z = \cosh b \, y + \sinh b \, v$. Since $u$ and $v$ lie in $y^{\perp}$, the product $-\langle x, z \rangle$ is the right side. Now $\langle u, v \rangle \ge -1$, with equality only for $v = -u$. So $\cosh d(x, z) \le \cosh(a + b)$. Equality puts $x$ and $z$ on the line $\cosh t \, y + \sinh t \, u$, at $t = a$ and $t = -b$.
:::

So $d$ is a metric. The formula is the hyperbolic law of cosines, the base of @sec:hyb-trigonometry.

::: check chk:hyb-model
1. Find the point of $\mathbf{H}^2$ above $(0, 1)$, and its distance from $e_3$.
2. Find a unit normal of the line through $e_3$ and $(\sinh 1, 0, \cosh 1)$.
3. Is $(0, 0, 1)$ the normal of a hyperbolic line? Is $(1, 1, 1)$?
:::
