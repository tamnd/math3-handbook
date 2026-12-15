---
title: The parallelogram, the triangle and the trapezoid
---

This section proves the three formulas of S7, Chapter 7, from Axiom 7. The proofs use Chapters 1 to 5 only. They do not use similar triangles, the intercept theorem or the theorem of Pythagoras, because the proofs of those facts in Chapters 6 and 7 used the formulas that we prove here.

## Base and height

Let $ABCD$ be a parallelogram, and take the side $AB$ as its base. The opposite side $DC$ lies on a line parallel to $AB$. By @cor:pgm-parallel-segments, all segments perpendicular to the line $AB$ with one end on each of the two lines have the same length. This length is the height of the parallelogram on the base $AB$. It is the distance from any point of the line $DC$ to the line $AB$ (@def:iso-distance-to-line).

For a triangle $ABC$ with the base $AB$, the height is the distance from the opposite vertex $C$ to the line $AB$. The foot of the perpendicular may lie outside the segment $AB$, when the triangle has an obtuse angle at $A$ or at $B$. Each side can be the base, so a triangle has three heights.

## The parallelogram

::: theorem thm:ara-parallelogram (The area of a parallelogram)
A parallelogram with the base $b$ and the height $h$ has the area $bh$.
:::

::: proof
Let $ABCD$ be the parallelogram with the base $AB = b$. If its angle at $A$ is a right angle, it is a rectangle, and Axiom 7 (d) gives the area $bh$. Otherwise one of the angles at $A$ and $B$ is acute, and we name the vertices so that the angle at $A$ is acute, as in @fig:ara-parallelogram.

Let $D'$ and $C'$ be the feet of the perpendiculars from $D$ and $C$ to the line $AB$. The segments $DD'$ and $CC'$ have the length $h$, and they are parallel, since both are perpendicular to the line $AB$ (@thm:pll-alternate-parallel). So $D'C'CD$ is a parallelogram with right angles at $D'$ and $C'$, which is a rectangle, and its side $D'C'$ equals $DC = AB = b$ (@thm:pgm-properties). The right triangles $AD'D$ and $BC'C$ have $AD = BC$ (@thm:pgm-properties) and $DD' = CC' = h$, so they are congruent by RHS (@thm:iso-rhs). By Axiom 7 (b) they have the same area; call it $t$.

Now look at the trapezoid $AC'CD$ in the figure. The segment $BC$ cuts it into the parallelogram $ABCD$ and the triangle $BC'C$. The segment $DD'$ cuts it into the triangle $AD'D$ and the rectangle $D'C'CD$. The pieces do not overlap, so Axiom 7 (c) gives
$$ \operatorname{area}(ABCD) + t = \operatorname{area}(AC'CD) = t + bh , $$
and $\operatorname{area}(ABCD) = bh$.
:::

::: figure fig:ara-parallelogram {fig=s16-ara-parallelogram width=0.9}
The parallelogram $ABCD$ with the triangle $BC'C$ makes the trapezoid $AC'CD$, and so does the rectangle $D'C'CD$ with the congruent triangle $AD'D$. (a) A parallelogram that leans a little. (b) One that leans far: $D'$ lies beyond $B$, the two triangles overlap, and the proof does not change.
:::

The proof is the cut-and-move picture of S7 written with care. There the triangle $AD'D$ is cut off and moved to the other end. That picture works only when $D'$ falls between $A$ and $B$. Here we add a triangle instead of moving one, and the case of @fig:ara-parallelogram (b) needs no extra work.

## The triangle

::: theorem thm:ara-triangle (The area of a triangle)
A triangle with the base $b$ and the height $h$ on that base has the area $\tfrac12 bh$.
:::

::: proof
Let $ABC$ be the triangle with the base $AB = b$, and let $M$ be the midpoint of $BC$. Extend the median $AM$ beyond $M$ to the point $D$ with $MD = AM$ (Axiom 2), as in @fig:ara-triangle (a). The diagonals $AD$ and $BC$ of the quadrilateral $ABDC$ bisect each other at $M$, so $ABDC$ is a parallelogram by @thm:pgm-tests (c). Its side $CD$ is parallel to $AB$, so its height on the base $AB$ is the distance from $C$ to the line $AB$, which is $h$. By @thm:ara-parallelogram its area is $bh$.

By @lem:pgm-convex and @lem:pgm-diagonals, $A$ and $D$ lie on opposite sides of the line $BC$, so the diagonal $BC$ cuts the parallelogram into the triangles $ABC$ and $DCB$, which do not overlap. These triangles are congruent by SSS, since $AB = DC$ and $AC = DB$ (@thm:pgm-properties) and $BC$ is common. By Axiom 7 (b) and (c), each has half the area of the parallelogram, $\tfrac12 bh$.
:::

::: figure fig:ara-triangle {fig=s16-ara-triangle width=0.85}
(a) The triangle $ABC$ is half of the parallelogram $ABDC$, whose diagonals bisect each other at $M$. (b) In a triangle with an obtuse angle at $B$, the height on the base $AB$ falls outside the segment $AB$. The proof does not use the foot of the height at all.
:::

A triangle has three bases and three heights, and the theorem holds for each pair. Three expressions for one number must be equal, and this gives a fact about lengths that has nothing to do with area on its face.

::: corollary cor:ara-heights (Sides and heights)
In a triangle with the sides $a$, $b$, $c$ and the heights $h_a$, $h_b$, $h_c$ on these sides,
$$ a h_a = b h_b = c h_c . $$
So the longest side has the shortest height.
:::

::: example ex:ara-heights (Three heights)
A triangle has the sides $AB = 10$, $BC = 8$ and $CA = 6$, in centimetres, and the height from $C$ to $AB$ is $4.8$ cm. Its area is $\tfrac12 \cdot 10 \cdot 4.8 = 24$ cm². The height on $BC$ is $2 \cdot 24 / 8 = 6$ cm, and the height on $CA$ is $2 \cdot 24 / 6 = 8$ cm. The height on $BC$ equals the side $CA$, and the height on $CA$ equals the side $BC$: the triangle has a right angle at $C$.
:::

## The trapezoid

::: theorem thm:ara-trapezoid (The area of a trapezoid)
A trapezoid with the parallel sides $a$ and $c$ and the distance $h$ between them has the area $\tfrac12 (a + c) h$.
:::

::: proof
Let $ABCD$ be the trapezoid with $AB \parallel DC$, $AB = a$ and $DC = c$. A trapezoid whose sides do not cross is convex; we take this from the figure. So by @lem:pgm-diagonals the diagonal $AC$ cuts it into the triangles $ABC$ and $ACD$, which do not overlap (@fig:ara-trapezoid). The triangle $ABC$ has the base $AB = a$, and its height is the distance from $C$ to the line $AB$, which is $h$. The triangle $ACD$ has the base $DC = c$, and its height is the distance from $A$ to the line $DC$, which is again $h$ (@cor:pgm-parallel-segments). By @thm:ara-triangle and Axiom 7 (c),
$$ \operatorname{area}(ABCD) = \tfrac12 ah + \tfrac12 ch = \tfrac12 (a + c) h . $$
:::

::: figure fig:ara-trapezoid {fig=s16-ara-trapezoid width=0.5}
The diagonal $AC$ cuts the trapezoid into two triangles with the bases $a$ and $c$ and the same height $h$.
:::

A parallelogram is a trapezoid with $c = a$, and the formula gives $\tfrac12 (a + a) h = ah$. A triangle is the limit case $c = 0$, which gives $\tfrac12 ah$. The factor $\tfrac12 (a + c)$ is the mean of the parallel sides. It is also the length of the midsegment of the trapezoid (@exr:pgm-trapezoid-midsegment), so the area is the midsegment times the height.

::: proposition prop:ara-diagonals (Perpendicular diagonals)
A convex quadrilateral whose diagonals are perpendicular and have the lengths $d_1$ and $d_2$ has the area $\tfrac12 d_1 d_2$. In particular this holds for every rhombus and every convex kite.
:::

::: proof
Let the diagonals $AC = d_1$ and $BD = d_2$ meet at $O$ (@lem:pgm-diagonals). The diagonal $AC$ cuts the quadrilateral into the triangles $ABC$ and $ACD$ with the common base $AC$. Their heights on this base are $BO$ and $OD$, because $BD$ is perpendicular to $AC$. So the area is $\tfrac12 d_1 \cdot BO + \tfrac12 d_1 \cdot OD = \tfrac12 d_1 (BO + OD) = \tfrac12 d_1 d_2$.
:::

::: remark rem:ara-promise (The promises of Chapters 6 and 7)
The proofs in this section used Axiom 7 and Chapters 1 to 5, nothing more. So the proof of the intercept theorem in Chapter 6, which rests on @thm:ara-triangle, now rests on the axioms. The same holds for the proofs of Euclid and Garfield in Chapter 7: the four facts that @sec:pyt-euclid listed are Axiom 7 (b), (c), (d) and @thm:ara-triangle, and Garfield's proof adds @thm:ara-trapezoid. From now on we may use similar triangles and the theorem of Pythagoras with area as freely as before.
:::

::: check chk:ara-formulas
1. A parallelogram has the sides 10 cm and 6 cm, and the height on the side 10 cm is 4 cm. Find its area and its height on the side 6 cm.
2. A trapezoid has the parallel sides 7 cm and 13 cm and the area 60 cm². How far apart are the parallel sides?
3. In the proof of @thm:ara-triangle, which fact shows that the triangles $ABC$ and $DCB$ do not overlap?
:::
