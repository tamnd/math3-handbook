---
title: A surface without an orientation
---

Three towns lie at the corners of a triangle. Roads from the towns meet at a point $p$ inside. Where must $p$ be if the total length of the roads is to be least? Let $a_1, a_2, a_3$ be the towns and let $u_i = \frac{a_i - p}{|a_i - p|}$ be the unit vector from $p$ to $a_i$. If $p$ moves with the velocity $v$, then the length $|a_i - p|$ changes at the rate $-u_i \cdot v$. So the total length changes at the rate
$$ - (u_1 + u_2 + u_3) \cdot v . $$ {#eq:vrfd-three-rate}
At the best point this is $0$ for every $v$. Three unit vectors have the sum $0$ if and only if the angles between them are $120°$ (@exr:vrfd-lean). The picture is (a) in @fig:vrfd-opening.

::: example ex:vrfd-junctions (Three segments and four segments)
*Three segments.* The function $p \mapsto \sum_i |a_i - p|$ is convex, since each term is. So a point where its derivative is $0$ is a minimum. The balance of three unit vectors finds the shortest star.

*Four segments.* The diagonals of the unit square cross at right angles. The four unit vectors at the center have the sum $0$, so the center is in balance too, and it gives the shortest star with four end points. The length is $2\sqrt2 = 2.8284$. But a star is not the only way to join four points. The network (c) in @fig:vrfd-opening has two triple points, each with angles of $120°$, and the middle segment is parallel to two sides of the square. A slanted segment has the horizontal width $\frac{1}{2\sqrt3}$ and the length $\frac{1}{\sqrt3}$. So the length of the network is
$$ 4 \cdot \frac{1}{\sqrt3} + \Big( 1 - 2 \cdot \frac{1}{2 \sqrt3} \Big) = 1 + \sqrt3 = 2.7321 . $$ {#eq:vrfd-square-network}
It is shorter than the two diagonals.
:::

So balance is a condition of first order. It says that a small smooth motion of the whole space does not change the length to first order. A motion cannot split a point with four segments into two points with three.

In space, the sheets of a soap film meet in threes along edges, with angles of $120°$. In 1873 Plateau described this from experiments [@plateau1873], and Taylor proved it a century later for a class of sets with least area [@taylor1976]. We want a theory that has these surfaces as its objects.

## Which measure describes it?

Sets of finite perimeter do not. Suppose that a set $E$ in a disc has the three segments of (a) as its boundary. Go once around the triple point on a small circle. The circle crosses the boundary three times, and at each crossing it goes from $E$ to the complement or back. After three changes we are on the other side of the boundary than at the start, although we are at the same point. So there is no such set.

Currents see an orientation. Give each segment a direction and the multiplicity $1$. In the boundary of the sum, the triple point has the coefficient $\pm 1 \pm 1 \pm 1$. This is an odd number, so it is not $0$. The figure has a boundary at the point where the film does not end.

The measure $\mathcal{H}^1$ on the three segments needs no orientation. But if we keep only this measure, we lose something under limits, as the next section shows with a zigzag line. The remedy is to keep the tangent line at each point as a part of the data. This gives a measure on pairs: a point and a line through $0$ without a direction.

::: check chk:vrfd-opening
1. Five unit vectors in the plane point to the corners of a regular pentagon. Is the star of five segments in balance? Can you guess whether it is the shortest network?
2. Three segments meet at $p$ with the angles $90°$, $135°$ and $135°$. In which direction does a small motion of $p$ make the total length smaller?
3. Why does the argument with the small circle not exclude the two diagonals of a square?
:::
