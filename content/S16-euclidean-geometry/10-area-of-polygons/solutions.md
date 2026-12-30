---
title: Solutions
---

## Check yourself

::: answer chk:ara-axioms
1. Axiom 7 (d) gives the areas 16 cm² and 12 cm², and (c) adds them, since the pieces do not overlap: 28 cm².
2. Yes. Each triangle is a triangular region, and the two meet in at most a common vertex.
3. Congruence was defined for triangles in Chapter 2. For two congruent polygons the equal areas follow: the same cut into triangles works for both, and (b) and (c) do the rest.
:::

::: answer chk:ara-formulas
1. The area is $10 \cdot 4 = 40$ cm², and the height on the side 6 cm is $40 / 6 \approx 6.67$ cm.
2. $\tfrac12 (7 + 13) h = 60$, so $h = 6$ cm.
3. $A$ and $D$ lie on opposite sides of the line $BC$, by @lem:pgm-convex and @lem:pgm-diagonals.
:::

::: answer chk:ara-same-base
1. The triangle has the base $AB$, and its height is the distance from $P$ to the line $AB$, which is the height $h$ of the parallelogram. So its area is $\tfrac12 \cdot AB \cdot h$.
2. $PQ \parallel AB$, or $P = Q$ (@thm:ara-same-base-converse).
3. Part (c): the diagonal $BD$ cuts the convex quadrilateral into two triangles that do not overlap.
:::

::: answer chk:ara-proofs
1. 15 cm² each (@prop:ara-median).
2. $\tfrac13 \cdot \tfrac12 = \tfrac16$, by @prop:ara-common-angle.
3. $9 - 2 - 3 = 4$ cm, by @prop:ara-viviani.
:::

::: answer chk:ara-polygons
1. $8 - 2 = 6$ triangles.
2. $\tfrac12 \cdot 30 \cdot 4 = 60$ cm² (@prop:ara-inradius).
3. The square with the corners $(0, 0)$ and $(4, 4)$ has the area 16. Take away the triangles with the legs 1 and 4 at $(0, 4)$ and 3 and 1 at $(4, 4)$: $16 - 2 - 1.5 = 12.5$.
:::

::: answer chk:ara-bolyai
1. Cut across the long side into two rectangles with the sides 4 cm and 2 cm, and put one on top of the other. The square has the side 4 cm.
2. 10 cm and 3 cm.
3. The areas 4 cm² and 5 cm² differ, and equidecomposable regions have equal areas (@prop:ara-equal-area).
:::

## Exercises

::: solution exr:ara-numbers
(a) $12 \cdot 5 = 60$ cm². (b) $\tfrac12 \cdot 9 \cdot 4 = 18$ cm². (c) $\tfrac12 (8 + 14) \cdot 6 = 66$ cm². (d) $\tfrac12 \cdot 10 \cdot 24 = 120$ cm² by @prop:ara-diagonals. The diagonals of a rhombus bisect each other at right angles, so the side is $\sqrt{5^2 + 12^2} = 13$ cm, and the height is $120 / 13 \approx 9.23$ cm.
:::

::: solution exr:ara-which-part
(a) Axiom 7 (b). (b) Axiom 7 (d). (c) Axiom 7 (c), with (d) for the pieces. (d) @thm:ara-triangle. (e) @thm:ara-same-base.
:::

::: solution exr:ara-heights
The area is $\tfrac12 \cdot 14 \cdot 12 = 84$ cm². By @cor:ara-heights, the height on 13 is $168 / 13 \approx 12.92$ cm, and the height on 15 is $168 / 15 = 11.2$ cm.
:::

::: solution exr:ara-grid
The rectangle with the corners $(1, 1)$ and $(7, 6)$ has the area 30. Outside the quadrilateral lie four triangles and the unit square at $(1, 5)$. The triangles have the legs 6 and 1 below, 4 and 1 on the right, 4 and 1 at the top, and 1 and 4 on the left. They have the area $3 + 2 + 2 + 2 + 1 = 10$, so the quadrilateral has the area 20. Check: the diagonal from $(1, 1)$ to $(6, 6)$ gives the triangles with the areas 12.5 and 7.5, for example with @exr:ara-shoelace.
:::

::: solution exr:ara-perimeter
(a) For example $1 \times 11$, $3 \times 9$ and $5 \times 7$, with the areas 11, 27 and 35 cm². The sides are $x$ and $12 - x$, and $x (12 - x) = 36 - (x - 6)^2$, so the square with the side 6 cm has the largest area, 36 cm².

(b) For example $0.24 \times 100$: the area is 24 cm², and the perimeter is 200.48 cm.
:::

::: solution exr:ara-parallelogram-point
Let $h$ be the height of the parallelogram on the base $AB$. The perpendicular through $P$ to the line $AB$ meets the lines $AB$ and $DC$, and $P$ lies between them, so the distances $x$ and $y$ from $P$ to these lines have $x + y = h$. The triangles $PAB$ and $PCD$ have the bases $AB = CD$ and the heights $x$ and $y$. So the sum of their areas is $\tfrac12 \cdot AB \cdot (x + y) = \tfrac12 \cdot AB \cdot h$, half the area of the parallelogram.
:::

::: solution exr:ara-butterfly
The triangles $ABD$ and $ABC$ have the same base $AB$, and $D$ and $C$ lie on a parallel to $AB$. By @thm:ara-same-base they have equal areas. The first is made of $ABO$ and $AOD$, the second of $ABO$ and $BOC$. Subtract the area of $ABO$ (@prop:ara-parts).
:::

::: solution exr:ara-varignon
In the triangle $ABD$, the segment $DP$ is a median, so $\operatorname{area}(APD) = \tfrac12 \operatorname{area}(ABD)$. In the triangle $APD$, the segment $PS$ is a median, so $\operatorname{area}(APS) = \tfrac12 \operatorname{area}(APD) = \tfrac14 \operatorname{area}(ABD)$. In the same way $\operatorname{area}(CRQ) = \tfrac14 \operatorname{area}(CDB)$, and the two corners at $A$ and $C$ have together a quarter of $\operatorname{area}(ABCD)$, since the diagonal $BD$ cuts $ABCD$ into $ABD$ and $CDB$. The diagonal $AC$ gives the same for the corners at $B$ and $D$. The four corners have half the area, so $PQRS$ has the other half.
:::

::: solution exr:ara-midpoint-triangle
The median $CF$ gives $\operatorname{area}(AFC) = \tfrac12 \operatorname{area}(ABC)$. In the triangle $AFC$, the segment $FE$ is a median, so $\operatorname{area}(AFE) = \tfrac14 \operatorname{area}(ABC)$. In the same way the triangles $BDF$ and $CED$ have a quarter of the area each. The four triangles fill $ABC$ without overlaps, so $DEF$ has the remaining quarter.
:::

::: solution exr:ara-dart
Let the line $BD$ meet $AC$ at $O$. With the dent at $D$, the point $D$ is inside the triangle $ABC$ and between $B$ and $O$. The quadrilateral is the triangle $ABC$ with the triangle $ADC$ taken away, so by @prop:ara-parts its area is $\tfrac12 \cdot AC \cdot BO - \tfrac12 \cdot AC \cdot DO = \tfrac12 \cdot AC \cdot BD$.
:::

::: solution exr:ara-divide
(a) The triangles have the same height from $A$, so their areas are in the ratio $2 : 3$ (@lem:smr-same-height).

(b) The small triangle has half the area, so $(AD / AB)^2 = \tfrac12$ by @thm:smr-area-ratio, and $AD = 10 / \sqrt2 = 5\sqrt2 \approx 7.07$ cm.

(c) $(AD / AB)^2 = \tfrac13$, so $AD = AB / \sqrt3 \approx 0.577 \cdot AB$.
:::

::: solution exr:ara-pentagon
Through $D$ draw the parallel to the diagonal $CE$, and let it meet the line $BC$ at $F$, beyond $C$. The triangles $CDE$ and $CFE$ have the same base $CE$ and their tops on a parallel to it, so they have the same area (@thm:ara-same-base). So the pentagon has the area of the quadrilateral $ABFE$. Now apply @ex:ara-quad-to-triangle to $ABFE$: through $F$ draw the parallel to $BE$, and let it meet the line $AB$ at $G$. The triangle $AGE$ has the area of the pentagon.
:::

::: solution exr:ara-hexagon
Each equilateral triangle with the side 6 cm has the height $\sqrt{36 - 9} = 3\sqrt3$ cm and the area $\tfrac12 \cdot 6 \cdot 3\sqrt3 = 9\sqrt3$ cm². The hexagon has the area $54\sqrt3 \approx 93.5$ cm². The distance from $O$ to each side is the height $3\sqrt3$ cm, and @prop:ara-inradius gives $\tfrac12 \cdot 36 \cdot 3\sqrt3 = 54\sqrt3$ cm².
:::

::: solution exr:ara-opposite-sides
Equal areas on the base $AB$ give equal heights: $PP' = QQ'$, where $P'$ and $Q'$ are the feet on the line $AB$. The segment $PQ$ meets the line $AB$ at a point $K$ (Axiom 3). If $P' = K$, then $PK$ is perpendicular to $AB$, so $Q' = K$ too, and $PK = QK$. Otherwise the right triangles $PP'K$ and $QQ'K$ have equal vertically opposite angles at $K$ and $PP' = QQ'$, so they are congruent by AAS (@thm:pll-aas), and $PK = QK$.
:::

::: hint exr:ara-equal-thirds
The triangles $PCA$ and $PCB$ have the common side $CP$. Use @exr:ara-opposite-sides with $CP$ as the base.
:::

::: solution exr:ara-equal-thirds
The line $CP$ passes through the point $P$ inside the triangle, so it separates $A$ from $B$. The triangles $CPA$ and $CPB$ have the base $CP$ and equal areas, so by @exr:ara-opposite-sides the line $CP$ bisects $AB$: it passes through the midpoint of $AB$. So $P$ lies on the median from $C$. In the same way it lies on the medians from $A$ and $B$.
:::

::: hint exr:ara-fractions
Write both sides with the denominator 12, and cut the unit square into squares with the side $\tfrac1{12}$.
:::

::: solution exr:ara-fractions
The unit square is made of 144 congruent squares with the side $\tfrac1{12}$. By (b) and (c) they have equal areas, which add up to 1, so each has the area $\tfrac1{144}$. The rectangle with the sides $\tfrac8{12}$ and $\tfrac{15}{12}$ is made of $8 \cdot 15 = 120$ of them, so by (c) its area is $\tfrac{120}{144} = \tfrac56$.
:::

::: hint exr:ara-heron
Let $c = AB$, let $H$ be the foot of the height $h$ from $C$, and let $x = AH$, counted negative if $H$ lies on the other side of $A$. Pythagoras in the two right triangles gives $b^2 - x^2 = h^2 = a^2 - (c - x)^2$. Solve for $x$, then write $4c^2h^2$ as a difference of two squares, twice.
:::

::: solution exr:ara-heron
From $b^2 - x^2 = a^2 - (c - x)^2$ we get $x = \frac{b^2 + c^2 - a^2}{2c}$. Then
$$ \begin{aligned} 4c^2 h^2 &= 4b^2c^2 - (b^2 + c^2 - a^2)^2 = (2bc - b^2 - c^2 + a^2)(2bc + b^2 + c^2 - a^2) \\ &= \bigl(a^2 - (b - c)^2\bigr)\bigl((b + c)^2 - a^2\bigr) , \end{aligned} $$
which is $(a - b + c)(a + b - c)(b + c - a)(a + b + c) = 16 (s - b)(s - c)(s - a) s$. The area squared is $\tfrac14 c^2 h^2 = s(s - a)(s - b)(s - c)$. For 13, 14, 15: $s = 21$, and $\sqrt{21 \cdot 8 \cdot 7 \cdot 6} = \sqrt{7056} = 84$, as in @exr:ara-heights.
:::

::: hint exr:ara-cut-parallelogram
The top side moves 2 to the left in each step.
:::

::: solution exr:ara-cut-parallelogram
(a) The top sides are $(5, 1)$ to $(7, 1)$, then $(3, 1)$ to $(5, 1)$, then $(1, 1)$ to $(3, 1)$. The last one shares the piece from $(1, 1)$ to $(2, 1)$ with the top side of the rectangle, from $(0, 1)$ to $(2, 1)$. So the chain has three parallelograms, and three steps of Case 1 lead to the rectangle.

(b) The parallelogram with the top side from $(1, 1)$ to $(3, 1)$ loses the triangle with the vertices $B$, $(2, 1)$ and $(3, 1)$ at its right end. Moved 2 to the left, this triangle fills the triangle with the vertices $A$, $(0, 1)$ and $(1, 1)$, and the pieces make the rectangle.
:::

::: hint exr:ara-two-squares
Put the corners at $(0, 0)$, $(4, 0)$, $(7, 0)$, so that $P = (3, 0)$. Turn each cut-off right triangle a quarter turn about its top vertex.
:::

::: solution exr:ara-two-squares
(a) The total area is $9 + 16 = 25$ cm², so by @thm:ara-bolyai the two squares are equidecomposable with the square with the side 5 cm.

(b) The large square has the corners $(0, 0)$ and $(4, 4)$, the small one $(4, 0)$ and $(7, 3)$. The cuts go from $P = (3, 0)$ to $G = (0, 4)$ and to $K = (7, 3)$, both of length 5 by Pythagoras. They cut off the right triangle $(0, 0)$, $P$, $G$ with the legs 3 and 4 and the right triangle $P$, $(7, 0)$, $K$ with the legs 4 and 3. A quarter turn about $G$ takes the first to the triangle $G$, $(4, 4)$, $(4, 7)$, and a quarter turn about $K$ takes the second to the triangle $K$, $(4, 3)$, $(4, 7)$. With the middle piece they fill the quadrilateral $P K (4, 7) G$. Its four sides have the length 5, and the diagonal from $P$ to $(4, 7)$ has the length $\sqrt{50}$, so its angles at $K$ and $G$ are right angles by the converse of Pythagoras (@thm:pyt-converse). A rhombus with a right angle is a square.
:::

::: hint exr:ara-shoelace
The triangle lies in the rectangle with the corners $(0, 0)$ and $(x_1, y_2)$. Take away three right triangles. For the second part, first move the triangle so that one vertex is at the origin.
:::

::: solution exr:ara-shoelace
The three right triangles outside $OPQ$ have the areas $\tfrac12 x_1 y_1$, $\tfrac12 x_2 y_2$ and $\tfrac12 (x_1 - x_2)(y_2 - y_1)$. So
$$ \operatorname{area}(OPQ) = x_1 y_2 - \tfrac12 x_1 y_1 - \tfrac12 x_2 y_2 - \tfrac12 (x_1 y_2 - x_1 y_1 - x_2 y_2 + x_2 y_1) = \tfrac12 (x_1 y_2 - x_2 y_1) . $$
Moving the triangle by $(-2, -1)$ gives a congruent triangle (SSS) with the vertices $(0, 0)$, $(5, 2)$ and $(2, 7)$, which fits the conditions. Its area is $\tfrac12 (35 - 4) = 15.5$.
:::
