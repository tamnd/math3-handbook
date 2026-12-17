---
title: Four spaces to start
---

Before the definitions, we look at the four test spaces of @fig:smf-opening one at a time. For each one we ask two questions. Where does the space live? And how do we give a point of it a set of coordinates?

## The sphere

The unit sphere is
$$ S^2 = \{ (x, y, z) \in \mathbb{R}^3 : x^2 + y^2 + z^2 = 1 \} . $$
It lives in $\mathbb{R}^3$, and it gets its topology as a subspace of $\mathbb{R}^3$. Near the north pole $(0, 0, 1)$ the sphere is the graph of $z = \sqrt{1 - x^2 - y^2}$ over the open unit disc, so the map $(x, y, z) \mapsto (x, y)$ gives coordinates there. This map fails on the equator, where two points of the sphere lie over one point of the disc. Six such maps, one for each of the half-spaces $x > 0$, $x < 0$, $y > 0$, $y < 0$, $z > 0$ and $z < 0$, cover the sphere. Another way uses two maps: the stereographic projections from the north and the south pole (@sec:smf-atlases).

No single map can give coordinates on the whole sphere. Such a map would be a homeomorphism from $S^2$ onto an open set of $\mathbb{R}^2$. But $S^2$ is compact, and a nonempty open set of $\mathbb{R}^2$ is not compact. It is all of $\mathbb{R}^2$, which is not bounded, or it is not closed, since $\mathbb{R}^2$ is connected. So we always need at least two coordinate maps on the sphere, and we must ask how they fit together where they overlap.

## The torus

The torus of revolution with the radii $a > b > 0$ is the image of
$$ \mathbf{x}(u, v) = \big( (a + b\cos v)\cos u, \ (a + b\cos v)\sin u, \ b\sin v \big) . $$ {#eq:smf-torus}
The angle $u$ goes around the axis of revolution, and $v$ goes around the tube. A point of the torus has many pairs of angles: $(u, v)$, $(u + 2\pi, v)$, $(u, v + 2\pi)$ and so on. To get one pair, we choose an interval of length $2\pi$ for each angle. If we take $u \in (0, 2\pi)$ and $v \in (0, 2\pi)$, we lose the circle $u = 0$ and the circle $v = 0$. Four choices of the open intervals, $(0, 2\pi)$ or $(-\pi, \pi)$ for each angle, give four coordinate maps that together cover the torus (@fig:smf-torus-charts).

The torus has a second description: as the product $S^1 \times S^1$ of two circles. A point of $S^1 \times S^1$ is a pair $(e^{iu}, e^{iv})$ of unit complex numbers, and the map $(e^{iu}, e^{iv}) \mapsto \mathbf{x}(u, v)$ is a homeomorphism onto the torus of revolution. This second description does not use $\mathbb{R}^3$ at all. It lives in $\mathbb{C}^2 = \mathbb{R}^4$, and the numbers $a$ and $b$ play no part.

## The projective plane

The real projective plane $\mathbb{R}P^2$ is the set of lines through $0$ in $\mathbb{R}^3$. G1 made it a topological space as an [[orbit-space|orbit space]]: each line meets the unit sphere in two opposite points $\pm p$, and $\mathbb{R}P^2 = S^2/\{\pm 1\}$ (@def:spq-orbit-space). A point of $\mathbb{R}P^2$ is not a point of $\mathbb{R}^3$. It is a line, or a pair of points.

Coordinates come from a plane that the lines cross. A line through $0$ that is not in the plane $z = 0$ meets the plane $z = 1$ in exactly one point $(s, t, 1)$, and $(s, t)$ are coordinates of the line. The line through $(x, y, z)$ with $z \ne 0$ gets the coordinates $(x/z, y/z)$. The lines in the plane $z = 0$ have no coordinates in this map. They get coordinates from the plane $x = 1$ or the plane $y = 1$ (@fig:smf-projective). Each line meets at least one of the three planes, so three maps cover $\mathbb{R}P^2$.

The disc of @fig:smf-opening (c) is the lower hemisphere $z \le 0$ seen from below. Each line through $0$ meets the closed lower hemisphere: in one point if the line is not horizontal, and in two opposite points of the equator if it is. So $\mathbb{R}P^2$ is the closed disc with opposite boundary points glued.

## The rotation group

A rotation of $\mathbb{R}^3$ is a $3 \times 3$ matrix $A$ with $A^{\mathsf T} A = I$ and $\det A = 1$. These matrices form the group $SO(3)$, and they sit in the space $\mathbb{R}^9$ of all $3 \times 3$ matrices. The nine entries of a rotation are not free: the equation $A^{\mathsf T} A = I$ gives six conditions on them, since the matrix $A^{\mathsf T} A$ is symmetric. So we expect $9 - 6 = 3$ free numbers, and $SO(3)$ should look like a piece of $\mathbb{R}^3$ near each point.

Three good numbers come from geometry. Each rotation other than $I$ turns space about an axis, a unit vector $\mathbf{n}$, by an angle $t \in (0, \pi]$. The vector $t\mathbf{n}$ then lies in the closed ball of radius $\pi$, and the rotation $I$ goes to $\mathbf{0}$. The rotation by $\pi$ about $\mathbf{n}$ equals the rotation by $\pi$ about $-\mathbf{n}$. So $SO(3)$ is the closed ball of radius $\pi$ with opposite boundary points glued, as in @fig:smf-opening (d). @sec:smf-rotations proves this.

## What the four have in common

In each case we found coordinate maps that cover the space, and each map is one to one from a piece of the space onto an open set of $\mathbb{R}^2$ or $\mathbb{R}^3$. Where two maps overlap, a point has two sets of coordinates, and the change from one set to the other is a map between open sets of $\mathbb{R}^n$. On the sphere and the torus, these changes are smooth, as N2 can check. On $\mathbb{R}P^2$ the change from $(x/z, y/z)$ to $(y/x, z/x)$ is $(s, t) \mapsto (t/s, 1/s)$ on $s \ne 0$, also smooth.

The idea of this chapter is to make these smooth changes of coordinates the definition. A smooth manifold is a space with a family of coordinate maps whose changes are smooth. It need not sit in any $\mathbb{R}^N$. This matters for $\mathbb{R}P^2$ and $SO(3)$, and later for spaces that come from physics and from group theory. G3 worked with surfaces in $\mathbb{R}^3$, where the space around the surface did much of the work. From now on, the charts do all of it.

::: check chk:smf-four-examples
1. Find the coordinates $(x/z, y/z)$ of the line through $(2, -4, 2)$, and its coordinates $(y/x, z/x)$.
2. Which points of the torus @eq:smf-torus are missed by the map with $u \in (-\pi, \pi)$ and $v \in (0, 2\pi)$?
3. Why can no map from the torus onto an open set of $\mathbb{R}^2$ be a homeomorphism?
:::
