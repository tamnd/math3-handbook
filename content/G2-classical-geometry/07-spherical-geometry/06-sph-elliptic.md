---
title: The elliptic plane
---

On the sphere, two antipodal points lie on infinitely many great circles, so the incidence axiom I1 fails. We repair this by gluing each point to its antipode. Felix Klein called it the elliptic plane in 1871 [@klein1871].

::: definition def:sph-elliptic-plane (Elliptic plane)
The **elliptic plane** has as its points the pairs $\{ x, -x \}$ of antipodal points of $S^2$. Its lines are the great circles, each seen as the set of the pairs that it contains. The distance of the points $\{ x, -x \}$ and $\{ y, -y \}$ is $\arccos |\langle x, y \rangle|$.
:::

::: lean def:sph-elliptic-plane
:::

The distance is the smaller of $d(x, y)$ and $d(x, -y)$, so it lies in $[0, \pi/2]$, and it does not depend on the choice of $x$ and $y$ in their pairs. Each pair spans a line through $0$, so the elliptic plane is the set of the lines through $0$ in $\mathbb{R}^3$, and its lines are the planes through $0$. @fig:sph-elliptic shows two models. Chapter 8 studies this set as the real projective plane, without a distance.

::: proposition prop:sph-elliptic-lines (Lines of the elliptic plane) {lean="none: this library has not stated it yet"}
1. Two distinct points of the elliptic plane lie on exactly one line.
2. Two distinct lines of the elliptic plane meet in exactly one point.
3. The elliptic plane is an incidence geometry with no parallel lines.
:::

::: proof
(1) Two distinct points are pairs $\{ x, -x \}$ and $\{ y, -y \}$ with $y \ne \pm x$. By @prop:sph-great-circles-meet, exactly one great circle contains $x$ and $y$, and it also contains $-x$ and $-y$.

(2) By @prop:sph-great-circles-meet, two distinct great circles meet in the two points $\pm u$, which form one point of the elliptic plane.

(3) Part (1) is the axiom I1. Each line has infinitely many points, which gives I2. The pairs of $e_1$, $e_2$ and $e_3$ do not lie on one line, since $e_1$, $e_2$, $e_3$ do not lie in one plane, which gives I3. By (2), no two lines are parallel.
:::

::: figure fig:sph-elliptic {fig=g2-sph-elliptic width=1}
(a) A point of the elliptic plane is a pair $x$, $-x$, joined here by a dotted line through $0$. Two great circles meet at $u$ and $-u$, which form one point. (b) Each pair has a representative in the closed upper hemisphere, seen here from above as a disc. Opposite points of the rim, such as $P$ and $P'$, form one point. Each line is half of a great circle, from a point of the rim to the opposite point, and two lines meet once.
:::

## Not a Hilbert plane

The elliptic plane has no parallels, so Playfair's axiom holds. But it is not a Hilbert plane, since in each Hilbert plane the construction with alternate angles gives a parallel through each point off a line (@prop:hax-alternate-angles).

In fact the axioms of order fail. By @thm:hax-plane-separation, a line of a Hilbert plane cuts the plane into two sides, but a line of the elliptic plane does not. Let $\ell$ be the great circle with the pole $n$, and let $P$ and $Q$ be points not on $\ell$. Choose the representatives $x$ of $P$ and $y$ of $Q$ with $\langle x, n \rangle > 0$ and $\langle y, n \rangle > 0$. The arc $xy$ consists of the unit vectors $(\lambda x + \mu y)/|\lambda x + \mu y|$ with $\lambda, \mu \ge 0$, so it stays in the open hemisphere $\langle \cdot, n \rangle > 0$. So $P$ and $Q$ are joined by a path that does not meet $\ell$, and there are no two sides.

The points near $\ell$ come from the band $|\langle x, n \rangle| < \sin \varepsilon$ on the sphere, with $x$ glued to $-x$. Cut the band at two antipodal places and keep one half. The antipodal map glues its two ends and changes the sign of $\langle x, n \rangle$, so the gluing has a half twist. So the elliptic plane contains a Möbius band, and it is not orientable.

## Area and triangles

A small triangle in the elliptic plane comes from two antipodal triangles on the sphere with the same angles. The elliptic plane has the area $2\pi$, and Girard's theorem holds without change. So the angle sum of each triangle is greater than $\pi$. Chapters 10 and 11 build the hyperbolic plane, where it is less than $\pi$.

::: check chk:sph-elliptic
1. Find the elliptic distance of the points given by $(1, 0, 0)$ and $(-1, 1, 0)/\sqrt{2}$.
2. Find the point where the lines $x_1 = 0$ and $x_2 = x_3$ of the elliptic plane meet.
3. What is the largest distance of two points of the elliptic plane?
:::
