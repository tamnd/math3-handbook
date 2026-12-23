---
title: Parallels
---

Playfair's axiom allows at most one parallel through a point off a line (@def:hax-playfair, [@playfair1795]). In $\mathbf{H}^2$ there are infinitely many. In this section we count them, measure the angle at which the first ones leave the point, and show that the parallel postulate does not follow from the other axioms of a Hilbert plane.

## Ends of lines

The central projection $\kappa(x) = (x_1 / x_3, x_2 / x_3)$ maps $\mathbf{H}^2$ onto the open unit disc, since $x_1^2 + x_2^2 < x_3^2$. Divide $n_1 x_1 + n_2 x_2 = n_3 x_3$ by $x_3$: the line $L_n$ goes to the chord $n_1 u + n_2 v = n_3$. At the centre $\kappa(e_3) = 0$ the angles are true. Chapter 12 studies this picture as a model of its own.

The ends of the chords come from the light cone. On the line $\gamma(t) = \cosh t \, p + \sinh t \, u$ of @sec:hyb-model, $2 e^{-t} \gamma(t) \to p + u$ as $t \to \infty$, and $\langle p + u, p + u \rangle = 0$.

::: definition def:hyb-ideal-point (Ideal point)
An **ideal point** is a ray $\{ t \ell : t > 0 \}$ of a lightlike vector $\ell$ with $\ell_3 > 0$. The line $\gamma$ has the ideal points of $p + u$ and $p - u$, its ends.
:::

::: lean def:hyb-ideal-point
:::

The map $\kappa$ sends the ideal point of $\ell$ to the point $(\ell_1 / \ell_3, \ell_2 / \ell_3)$ of the unit circle. Two lines that do not meet can still share an end.

::: definition def:hyb-limiting-parallel (Limiting parallel)
Two distinct lines of $\mathbf{H}^2$ are **limiting parallel** if they do not meet and have a common ideal point.
:::

::: lean def:hyb-limiting-parallel
:::

::: definition def:hyb-ultraparallel (Ultraparallel lines)
Two lines of $\mathbf{H}^2$ are **ultraparallel lines** if they do not meet and have no common ideal point.
:::

::: lean def:hyb-ultraparallel
:::

::: proposition prop:hyb-two-reflections (Two lines and two reflections) {lean="none: the proof is long and is left to a later pass"}
Let $m \ne \pm n$ be unit normals, and let $c = \langle m, n \rangle$. Then $\operatorname{tr}(r_m r_n) = 4 c^2 - 1$, and:

1. If $|c| < 1$, the lines $L_m$ and $L_n$ meet at the angle $\theta$ with $\cos \theta = |c|$, and $r_m r_n$ is a rotation by $2 \theta$ about the common point.
2. If $|c| = 1$, the lines are limiting parallel, and $r_m r_n$ is parabolic.
3. If $|c| > 1$, the lines are ultraparallel, and $r_m r_n$ is a translation by $2 \delta$ with $\cosh \delta = |c|$.
:::

::: proof
Expand $(I - 2 m m^{\mathsf{T}} J)(I - 2 n n^{\mathsf{T}} J)$ and use $\operatorname{tr}(a b^{\mathsf{T}} J) = \langle b, a \rangle$: the trace is $3 - 2 - 2 + 4 c^2$. The common vectors of $m^{\perp}$ and $n^{\perp}$ form the line $V^{\perp}$, where $V$ is spanned by $m$ and $n$, with the Gram determinant $1 - c^2$. If $|c| < 1$, the form is positive definite on $V$. Then $V^{\perp}$ is timelike and holds a common point $p$. In $p^{\perp}$ the form is a dot product, the lines run perpendicular to $m$ and $n$, and $r_m r_n$ is the product of two reflections at the angle $\theta$. If $|c| > 1$, the form on $V$ has signature $(1, 1)$, so $V^{\perp}$ is spacelike: the lines neither meet nor share an end. The trace is $1 + 2 \cosh 2 \delta$, so @thm:hyb-classification applies. If $|c| = 1$, the vector $m - c n$ is lightlike and orthogonal to $m$ and $n$, so $V^{\perp}$ is a common ideal point, and the trace is $3$.
:::

In case 3 the line with the normal $J(m \times n)$ is perpendicular to both lines, and $\delta$ is the distance between them along it (@exr:hyb-ultraparallel-distance).

::: proposition prop:hyb-distance-to-line (Distance to a line) {lean="none: this library has not stated it yet"}
The distance $d$ from a point $p$ to the nearest point of $L_n$ satisfies $\sinh d = |\langle p, n \rangle|$.
:::

::: proof
Let $s = \langle p, n \rangle$ and $q = (p - s n) / \sqrt{1 + s^2}$. Then $q$ lies on $L_n$, and for each point $q'$ of $L_n$,
$$\cosh d(p, q') = -\langle p, q' \rangle = -\sqrt{1 + s^2} \, \langle q, q' \rangle = \sqrt{1 + s^2} \, \cosh d(q, q').$$
This is smallest at $q' = q$, where $\cosh d = \sqrt{1 + s^2}$.
:::

## Many parallels

::: proposition prop:hyb-many-parallels (Many parallels) {lean="none: the proof is long and is left to a later pass"}
Let $p$ lie at the distance $d > 0$ from a line $L$. Through $p$ pass exactly two lines that are limiting parallel to $L$, and infinitely many that are ultraparallel to $L$.
:::

::: proof
By @lem:hyb-transitive and @prop:hyb-distance-to-line we may take $p = e_3$ and $L = L_n$ with $n = (0, \cosh d, \sinh d)$. The lines through $e_3$ have the normals $m_\phi = (\cos \phi, \sin \phi, 0)$, $0 \le \phi < \pi$, and $\langle m_\phi, n \rangle = \cosh d \sin \phi$. By @prop:hyb-two-reflections the line meets $L$ when $\sin \phi < 1 / \cosh d$. It is limiting parallel for the two angles with $\sin \phi = 1 / \cosh d$, and ultraparallel for each $\phi$ between them.
:::

The line $\phi = 0$ is the perpendicular from $e_3$ to $L$. @fig:hyb-parallels draws the case $d = 0.9$, where $L$ becomes the chord $v = \tanh d$.

::: figure fig:hyb-parallels {fig=g2-hyb-parallels width=0.5}
A point $p$ at the distance $0.9$ from a line $L$, drawn by the central projection. The perpendicular $d$ meets $L$ at a right angle. The two limiting parallels end at the ends of $L$ and leave $p$ at the angle $\Pi$ to the perpendicular. The grey lines between them are ultraparallel to $L$.
:::

::: definition def:hyb-angle-of-parallelism (Angle of parallelism) {lean="none: the definition uses the distance from a point to a line, which this library has not defined yet"}
Let $p$ lie at the distance $d > 0$ from a line $L$. The **angle of parallelism** $\Pi(d)$ is the angle at $p$ between the perpendicular to $L$ and a limiting parallel to $L$.
:::

::: theorem thm:hyb-angle-of-parallelism (Lobachevsky's formula) {lean="none: the statement uses the angle of parallelism, which this library has not defined yet"}
For each $d > 0$, $\sin \Pi(d) = 1 / \cosh d$. Equivalently, $\tan(\Pi(d) / 2) = e^{-d}$.
:::

::: proof
At $e_3$ the angle between two lines is the angle between their normals in the plane $x_3 = 0$. So $\Pi(d)$ is the angle $\phi < \pi / 2$ with $\sin \phi = 1 / \cosh d$. Then $\cos \Pi = \tanh d$ and
$$\tan \frac{\Pi}{2} = \frac{\sin \Pi}{1 + \cos \Pi} = \frac{1}{\cosh d + \sinh d} = e^{-d}.$$
:::

Lobachevsky found the second form in 1840 [@lobachevsky1840]. The angle tends to $\pi / 2$ as $d \to 0$ and to $0$ as $d \to \infty$. At $d = 1$ it is about $0.71$.

## Independence of the parallel postulate

::: theorem thm:hyb-independence (A Hilbert plane without Playfair's axiom) {lean="none: the proof needs a check of each axiom of a Hilbert plane, and it is long"}
Take the points and lines of $\mathbf{H}^2$. Let $y$ be between $x$ and $z$ when the three points are distinct and $d(x, y) + d(y, z) = d(x, z)$. Let segments be congruent when they have the same length, and angles when they have the same measure. This is a Hilbert plane in which Playfair's axiom fails.
:::

::: proof
We sketch the steps. The incidence axioms hold by @prop:hyb-unique-line. Each line is a copy of $\mathbb{R}$, and by @thm:hyb-triangle-inequality betweenness is the order of $\mathbb{R}$ on it. This gives B1 to B3 and the laying off of segments. For B4 (@def:hax-pasch), along a line $\langle \gamma(t), n \rangle = a \cosh t + b \sinh t$ has at most one zero unless it is $0$. So a segment meets $L_n$ exactly when the signs of $\langle x, n \rangle$ at its ends differ, and B4 follows by a count of signs (@exr:hyb-plane-separation). For the angle axioms, move the vertex to $e_3$, where angles are Euclidean angles in $e_3^{\perp}$. For SAS, @lem:hyb-transitive gives an isometry that moves one triangle onto the other. Playfair's axiom fails by @prop:hyb-many-parallels.
:::

The Cartesian plane is a Hilbert plane in which Playfair's axiom holds (@thm:hax-cartesian-model). So neither the [[parallel-postulate]] nor its negation follows from the other axioms.

::: check chk:hyb-parallels
1. Find $\langle m, n \rangle$ for $m = (1, 0, 0)$ and $n = (\cosh 1, 0, \sinh 1)$. Do the lines meet?
2. Find the distance from $e_3$ to the line with the normal $(0, \cosh 2, \sinh 2)$.
3. Find $\Pi(d)$ for $d = \ln 3$.
:::
