---
title: The area of any polygon
---

Every polygon can be cut into triangles, and its area is the sum of the areas of the triangles. For a convex polygon the cut is easy. For a polygon with dents it takes an argument.

## Convex polygons

::: proposition prop:ara-convex (The area of a convex polygon)
Let $A_1 A_2 \dots A_n$ be a convex polygon. The diagonals from $A_1$ cut it into the triangles $A_1 A_2 A_3$, $A_1 A_3 A_4$, $\dots$, $A_1 A_{n-1} A_n$, which do not overlap (@fig:ara-polygon (a)), and its area is the sum of their areas.
:::

::: proof
@sec:pll-polygons showed that each vertex $A_k$ with $3 \le k \le n - 1$ lies inside the angle $\angle A_2 A_1 A_n$, and that the rays $A_1 A_3, \dots, A_1 A_{n-1}$ follow each other in order. So the triangles lie in the angles between consecutive rays, which have no inner point in common, and they fill the polygon. Axiom 7 (c) adds their areas.
:::

::: figure fig:ara-polygon {fig=s16-ara-polygon width=0.8}
(a) The diagonals from one vertex cut a convex hexagon into 4 triangles. (b) A polygon with dents, cut into triangles by diagonals that lie inside it.
:::

There is a second way. If a point $O$ inside the convex polygon is joined to all the vertices, the polygon is cut into $n$ triangles $O A_1 A_2$, $O A_2 A_3$, $\dots$, $O A_n A_1$, one on each side. This cut gives a short formula when $O$ is equally far from all sides.

::: proposition prop:ara-inradius (A point equally far from all sides)
If a point $O$ inside a convex polygon has the same distance $r$ from the lines of all its sides, and the polygon has the perimeter $p$, then its area is $\tfrac12 p r$.
:::

::: proof
Each triangle $O A_k A_{k+1}$ has the base $A_k A_{k+1}$ and the height $r$. Add the areas $\tfrac12 \cdot A_k A_{k+1} \cdot r$ over all sides. The sum of the bases is $p$.
:::

Chapter 9 shows that every triangle has such a point, its incentre (@thm:ctr-incentre), and for a triangle the formula is $\operatorname{area}(ABC) = rs$ with the half perimeter $s$ (@sec:ctr-incentre). Every regular polygon has one too, its centre. For a square with the side $a$, the centre has $r = \tfrac12 a$, and the formula gives $\tfrac12 \cdot 4a \cdot \tfrac12 a = a^2$.

## Polygons with dents

::: remark rem:ara-diagonal (Every polygon can be cut into triangles)
Here is a sketch of the proof that every polygon whose sides do not cross can be cut into triangles by diagonals that lie inside it. It is enough to find one such diagonal, because a diagonal inside the polygon cuts it into two polygons with fewer vertices, and we can repeat. Take a vertex $V$ at which the inner angle is less than $180^\circ$; the lowest vertex in a drawing will do. Let $U$ and $W$ be its neighbours. If no other vertex lies in the triangle $UVW$, then $UW$ is a diagonal inside the polygon. If some do, take the one farthest from the line $UW$, say $X$. Then $VX$ is a diagonal inside the polygon. A polygon with $n$ vertices is cut in this way into $n - 2$ triangles, as in @fig:ara-polygon (b). In 1975 Gary Meisters gave a related proof: every such polygon with at least four vertices has an "ear", a vertex whose two neighbours can be joined by a diagonal inside the polygon [@meisters1975].
:::

So every polygon has an area, and we can compute it from any cut into triangles. In practice a different trick is often faster: put the polygon in a rectangle and take away the pieces outside it.

::: example ex:ara-coordinates (A polygon on a grid)
The pentagon with the vertices $(1, 0)$, $(5, 1)$, $(6, 4)$, $(3, 6)$ and $(0, 3)$, in centimetres, lies in the square with the corners $(0, 0)$ and $(6, 6)$, of area 36 (@fig:ara-coordinates). The part of the square outside the pentagon falls into six pieces along the lines of the grid. At the corner $(0, 0)$ there is a right triangle with the legs $1$ and $3$. Next to the vertex $(5, 1)$ there are right triangles with the legs $4$ and $1$ and with the legs $1$ and $3$, and the unit square between them. At $(6, 6)$ there is a right triangle with the legs $2$ and $3$, and at $(0, 6)$ one with the legs $3$ and $3$. Their areas add up to $1.5 + 2 + 1.5 + 1 + 3 + 4.5 = 13.5$. By @prop:ara-parts the pentagon has the area $36 - 13.5 = 22.5$ cm².
:::

::: figure fig:ara-coordinates {fig=s16-ara-coordinates width=0.42}
The pentagon in the square with the side 6. The six shaded pieces outside the pentagon have the area 13.5, so the pentagon has the area $36 - 13.5 = 22.5$.
:::

::: remark rem:ara-safe (Is Axiom 7 safe?)
@sec:ara-axioms asked whether two cuts of one region could give two different sums. If they could, no area function would exist, and Axiom 7 would contradict Axioms 1 to 6. It does not. David Hilbert proved in his *Foundations of Geometry* that the sum of $\tfrac12 \cdot \text{base} \cdot \text{height}$ over the triangles of a cut is the same for every cut of a polygon into triangles [@hilbert1902]. With coordinates there is a formula that gives the area directly from the vertices, and @exr:ara-shoelace proves it for a triangle. So we may trust the axiom: it describes a number that exists.
:::

::: check chk:ara-polygons
1. Into how many triangles do the diagonals from one vertex cut a convex octagon?
2. A convex polygon has the perimeter 30 cm, and a point inside it has the distance 4 cm from each side. What is its area?
3. Find the area of the quadrilateral with the vertices $(0, 0)$, $(4, 0)$, $(4, 3)$ and $(1, 4)$.
:::
