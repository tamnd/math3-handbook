---
title: Triangles on the same base
---

Push the top vertex of a triangle along a line parallel to its base. The shape changes, and the triangle may lean far over, but its area stays the same. Euclid proved this as Proposition 37 of Book I, and its converse as Proposition 39 [@joyce1996c]. Both follow quickly from @thm:ara-triangle.

::: theorem thm:ara-same-base (Triangles on the same base between parallels)
Let $AB$ be a segment and $m$ a line parallel to the line $AB$. All triangles $ABP$ with $P$ on $m$ have the same area.
:::

::: proof
By @cor:pgm-parallel-segments, every point of $m$ has the same distance $h$ from the line $AB$. So each triangle $ABP$ with $P$ on $m$ has the base $AB$ and the height $h$, and the area $\tfrac12 \cdot AB \cdot h$ by @thm:ara-triangle (@fig:ara-same-base (a)).
:::

::: figure fig:ara-same-base {fig=s16-ara-same-base width=0.9}
(a) The triangles $ABP$, $ABQ$ and $ABR$ have their tops on a line $m$ parallel to $AB$, so they have the same area. (b) The line through $C$ parallel to $BD$ meets the line $AB$ at $E$. The triangle $AED$ has the same area as the quadrilateral $ABCD$.
:::

The same proof works for triangles on equal bases on one line, since only the length of the base enters the formula. For parallelograms, @thm:ara-parallelogram gives Euclid's Proposition 35: parallelograms on the same base and between the same parallels have equal areas.

::: theorem thm:ara-same-base-converse (Equal areas on the same base)
Let the points $P$ and $Q$ lie on the same side of the line $AB$. If $\operatorname{area}(ABP) = \operatorname{area}(ABQ)$, then $PQ \parallel AB$ or $P = Q$.
:::

::: proof
Let $h$ and $k$ be the heights of the triangles on the base $AB$. Equal areas give $\tfrac12 \cdot AB \cdot h = \tfrac12 \cdot AB \cdot k$, so $h = k$. Let $m$ be the line through $P$ parallel to $AB$ (@cor:pll-parallel-exists). Let $F$ be the foot of the perpendicular from $Q$ to the line $AB$. The line $QF$ is perpendicular to $AB$, so it is not parallel to $m$, and it meets $m$ at a point $Q'$. The point $Q'$ has the distance $h$ from $AB$, and it lies on the side of $AB$ where $P$ is, because $m$ does not meet the line $AB$. Now $Q$ and $Q'$ are both on the ray from $F$ towards that side, both at the distance $h$ from $F$. By Axiom 2 they are the same point. So $Q$ lies on $m$, and $PQ \parallel AB$ unless $P = Q$.
:::

The two points must be on the same side of the line $AB$. If $P$ and $Q$ are on opposite sides at the same distance, the triangles still have equal areas, but $PQ$ crosses the line $AB$. @exr:ara-opposite-sides shows that the line $AB$ then bisects the segment $PQ$.

::: example ex:ara-quad-to-triangle (A quadrilateral made into a triangle)
Let $ABCD$ be a convex quadrilateral, as in @fig:ara-same-base (b). Draw the line through $C$ parallel to the diagonal $BD$, and let it meet the line $AB$ at $E$. The triangles $BCD$ and $BED$ have the same base $BD$, and their tops $C$ and $E$ lie on a parallel to $BD$. By @thm:ara-same-base they have the same area. Now $ABCD$ is made of the triangles $ABD$ and $BCD$, and the triangle $AED$ is made of the triangles $ABD$ and $BED$. So
$$ \operatorname{area}(AED) = \operatorname{area}(ABD) + \operatorname{area}(BED) = \operatorname{area}(ABD) + \operatorname{area}(BCD) = \operatorname{area}(ABCD) . $$
The same step turns a polygon with $n$ sides into one with $n - 1$ sides and the same area. Repeat it, and every convex polygon becomes a triangle of the same area, with ruler and set square only (@exr:ara-pentagon).
:::

::: check chk:ara-same-base
1. In the parallelogram $ABCD$, let $P$ be any point of the side $DC$. Why is the area of the triangle $ABP$ half the area of the parallelogram?
2. The triangles $ABP$ and $ABQ$ both have the area 12 cm², and $P$ and $Q$ are on the same side of $AB$. What can you say about the line $PQ$?
3. In @ex:ara-quad-to-triangle, which part of Axiom 7 gives the equation $\operatorname{area}(ABCD) = \operatorname{area}(ABD) + \operatorname{area}(BCD)$?
:::
