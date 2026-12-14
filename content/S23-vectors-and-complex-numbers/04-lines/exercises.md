---
title: Exercises
---

::: exercise exr:line-points-on {level=1}
The line $\ell$ has the vector equation $\mathbf{r} = (2, -1) + t(3, 2)$.

(a) Find the points of $\ell$ with $t = 0$, $t = 1$ and $t = -2$.

(b) Is the point $(8, 3)$ on $\ell$? Is the point $(5, 2)$ on $\ell$?
:::

::: exercise exr:line-through-two {level=1}
Let $A = (1, 4)$ and $B = (3, -2)$. Write a vector equation and parametric equations of the line $AB$. Which value of $t$ gives the midpoint of $AB$? Which point has $t = 2$?
:::

::: exercise exr:line-normal-read {level=1}
For the line $2x - 5y = 7$, give a normal vector, a direction vector and one point. Then write a vector equation of the line.
:::

::: exercise exr:line-to-normal-form {level=1}
Write each line as an equation $n_1 x + n_2 y = c$.

(a) $\mathbf{r} = (1, 2) + t(3, -1)$

(b) $\mathbf{r} = (0, -2) + t(1, 4)$
:::

::: exercise exr:line-parallel-perp {level=1}
Four lines are given: $\ell_1$ is $\mathbf{r} = (0, 1) + t(2, 3)$, $\ell_2$ is $3x - 2y = 5$, $\ell_3$ is $\mathbf{r} = (4, 0) + t(-3, 2)$, and $\ell_4$ is $2x + 3y = 1$. Which pairs are parallel, and which pairs are perpendicular?
:::

::: exercise exr:line-distance-compute {level=1}
(a) Find the distance from $(1, 2)$ to the line $5x - 12y = 6$.

(b) Find the distance from the origin to the line $x + y = 4$.
:::

::: exercise exr:line-meet-compute {level=2}
Find the meeting point of the lines $\mathbf{r} = (1, 0) + t(1, 2)$ and $\mathbf{r} = (0, 5) + s(1, -1)$, and check it on both lines.
:::

::: exercise exr:line-same-or-not {level=2}
Let $\ell$ be the line $\mathbf{r} = (1, 1) + t(2, -1)$. Decide for each line whether it is $\ell$, is parallel to $\ell$ and different, or meets $\ell$ in one point.

(a) $\mathbf{r} = (5, -1) + s(-4, 2)$

(b) $\mathbf{r} = (3, 1) + s(-4, 2)$

(c) $\mathbf{r} = (3, 1) + s(1, 1)$
:::

::: exercise exr:line-angle-compute {level=2}
Show that the angle between two lines is the angle between their normal vectors, taken to be at most $90^\circ$. Then find the angle between the lines $x - 2y = 3$ and $3x + y = 1$.
:::

::: exercise exr:line-ship-speed {level=2}
A ship leaves the point $(2, -1)$ at 12:00, and in each hour it moves by the vector $(3, 4)$, in km.

(a) Where is the ship at 14:30?

(b) How fast does it go, in km/h?

(c) The coast is the line $y = 11$. When and where does the ship reach it?

(d) Write a vector equation of the path in which the parameter is the distance travelled, in km.
:::

::: exercise exr:line-foot-compute {level=2}
Find the foot of the perpendicular from $P = (5, 0)$ to the line $\mathbf{r} = (0, 1) + t(1, 1)$. Find the distance from $P$ to the line in two ways: with the foot, and with @thm:distance-point-line.
:::

::: exercise exr:line-parallel-distance {level=2}
(a) Find the distance between the parallel lines $3x + 4y = 2$ and $3x + 4y = 17$, that is, the distance from a point of one line to the other line.

(b) Show that the distance between the lines $n_1 x + n_2 y = c_1$ and $n_1 x + n_2 y = c_2$ is $|c_1 - c_2| / \lVert \mathbf{n} \rVert$.
:::

::: exercise exr:line-reflect {level=2}
The mirror image $P'$ of a point $P$ in a line is the point with the same foot $F$ and $\overrightarrow{FP'} = -\overrightarrow{FP}$. Find the mirror image of $P = (5, 0)$ in the line $x - y = -1$.
:::

::: exercise exr:line-two-ships {level=3}
Two ships move at constant velocities. At time $t$, in hours after noon, ship 1 is at $(0, 0) + t(3, 1)$ and ship 2 is at $(6, -2) + t(1, 3)$, in km.

(a) Do the paths cross? If so, where?

(b) Do the ships meet?

(c) When are the ships closest to each other, and how close do they come?
:::

::: exercise exr:line-bisectors {level=3}
Find all the points that have the same distance from the line $3x + 4y = 12$ and from the $x$-axis. Show that they form two lines, and that these two lines are perpendicular.
:::

::: exercise exr:line-triangle-area {level=3}
(a) Find the area of the triangle with vertices $A = (1, 1)$, $B = (5, 2)$ and $C = (2, 6)$, as half the base $AB$ times the distance from $C$ to the line $AB$.

(b) Prove that a triangle with $\overrightarrow{AB} = (u_1, u_2)$ and $\overrightarrow{AC} = (v_1, v_2)$ has the area $\tfrac{1}{2}|u_1 v_2 - u_2 v_1|$.
:::

::: exercise exr:line-sides {level=3}
Two points $P$ and $Q$ not on a line $\ell$ lie on the same side of $\ell$ when the segment $PQ$ does not meet $\ell$. Let $\ell$ be the line $\mathbf{n} \cdot \mathbf{r} = c$. Prove that $P$ and $Q$ lie on the same side of $\ell$ if and only if the numbers $\mathbf{n} \cdot \mathbf{p} - c$ and $\mathbf{n} \cdot \mathbf{q} - c$ have the same sign.
:::

::: exercise exr:line-perp-bisector {level=3}
Let $A$ and $B$ be different points. Prove that the points $P$ with $PA = PB$ form the line
$$ 2(\mathbf{b} - \mathbf{a}) \cdot \mathbf{r} = \lVert \mathbf{b} \rVert^2 - \lVert \mathbf{a} \rVert^2, $$
which passes through the midpoint of $AB$ and is perpendicular to $AB$. Find this line for $A = (1, 2)$ and $B = (5, 4)$.
:::

::: exercise exr:bisectors-meet {level=4 source=coxeter1967}
Prove that the perpendicular bisectors of the three sides of a triangle $ABC$ pass through one point $M$, and that the circle with centre $M$ through $A$ passes through $B$ and $C$ too. Find $M$ for $A = (0, 0)$, $B = (4, 0)$ and $C = (0, 2)$.
:::

## Talk about it

1. A line can be given by a vector equation or by an equation $n_1 x + n_2 y = c$. For which tasks of this chapter is each form better? Make a list with a partner.
2. Explain to a friend, with a drawing and no formulas, why the numbers 3 and 4 in $3x + 4y = 12$ give a direction across the line and not along it.
3. Two ships whose paths cross need not meet. What must a radar operator compute to warn of a collision, and why is the meeting point of the two paths not enough?
4. Project: on a city map, choose a straight road and a house near it. Put a grid on the map, write the road as a vector equation, and compute the shortest distance from the house to the road. Measure it on the map and compare.
