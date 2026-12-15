---
title: Congruence in quadrilaterals
---

In S7 you met the family of quadrilaterals: the [[parallelogram]], the [[rectangle]], the [[rhombus]], the [[kite]] and the [[square]]. You found facts about their sides, angles and [[diagonal|diagonals]] by folding and measuring. Now a diagonal cuts each shape into two triangles, and the tests prove the facts.

## The parallelogram

In S7, @prop:shp-para-opposite said that the opposite sides of a parallelogram are equal, and so are its opposite angles. The reason there was to cut along a diagonal and turn one half. Now we have a proof.

::: theorem thm:cng-parallelogram (Sides, angles and diagonals of a parallelogram)
Let $ABCD$ be a parallelogram.

1. Its opposite sides are equal: $AB = CD$ and $BC = DA$.
2. Its opposite angles are equal: $\angle A = \angle C$ and $\angle B = \angle D$.
3. Its diagonals halve each other.
:::

@fig:cng-parallelogram shows the two steps of the proof.

::: figure fig:cng-parallelogram {fig=s12-cng-parallelogram width=0.8}
(a) The diagonal $AC$ cuts the parallelogram into the triangles $ABC$ and $CDA$. One and two arcs show the two pairs of alternate angles. (b) The diagonals cross at $M$, and each one is cut into two equal halves.
:::

::: proof
Parts 1 and 2. The diagonal $AC$ crosses the parallel lines $AB$ and $DC$. By @thm:apl-alternate, $\angle BAC = \angle DCA$. It also crosses the parallel lines $AD$ and $BC$, so $\angle BCA = \angle DAC$. The triangles $ABC$ and $CDA$ have the common side $AC$ and the equal angles at its ends. By @thm:cng-asa, $ABC \cong CDA$. So $AB = CD$, $BC = DA$ and $\angle B = \angle D$. The angle $A$ is the sum of the angles $BAC$ and $CAD$, and the angle $C$ is the sum of the two angles equal to them. So $\angle A = \angle C$.

Part 3. Let the diagonals cross at $M$. Compare the triangles $ABM$ and $CDM$. By Part 1, $AB = CD$. The diagonal $AC$ gives $\angle BAM = \angle DCM$, and the diagonal $BD$ gives $\angle ABM = \angle CDM$, both by @thm:apl-alternate. By @thm:cng-asa, $ABM \cong CDM$. So $AM = CM$ and $BM = DM$.
:::

The converse of Part 1 is also true. If a quadrilateral $ABCD$ has $AB = CD$ and $BC = DA$, then $ABC \cong CDA$ by @thm:cng-sss. So $\angle BAC = \angle DCA$, and @thm:apl-parallel-test gives $AB \parallel DC$. In the same way $AD \parallel BC$, so $ABCD$ is a parallelogram.

There is a second test for a parallelogram, which uses only one pair of sides.

::: proposition prop:cng-para-test (One pair of equal parallel sides)
If a quadrilateral $ABCD$ has $AB = DC$ and $AB \parallel DC$, then it is a parallelogram.
:::

::: proof
The diagonal $AC$ crosses the parallel lines $AB$ and $DC$, so $\angle BAC = \angle DCA$ by @thm:apl-alternate. The triangles $ABC$ and $CDA$ have $AB = CD$, the common side $AC$, and the equal angles between them. By @thm:cng-sas, $ABC \cong CDA$. So $\angle BCA = \angle DAC$. These are alternate angles of the lines $BC$ and $AD$ with the transversal $AC$. By @thm:apl-parallel-test, $AD \parallel BC$.
:::

A slide gives such a quadrilateral. Slide a segment $AB$ to $DC$. The segments are equal, and they are parallel or on one line. If they are not on one line, @prop:cng-para-test shows that $ABCD$ is a parallelogram.

## Rectangles, rhombuses, kites and squares

A rectangle has four right angles. Two opposite sides are both perpendicular to a third side, so they are parallel by @cor:apl-test-forms. So a rectangle is a parallelogram, and @thm:cng-parallelogram holds for it.

::: proposition prop:cng-rectangle (The diagonals of a rectangle)
The diagonals of a rectangle are equal.
:::

::: proof
Let $ABCD$ be a rectangle. Compare the triangles $ABC$ and $BAD$. They have the common side $AB$. The angles at $B$ and at $A$ are both right angles. And $BC = AD$, because a rectangle is a parallelogram. By @thm:cng-sas, $ABC \cong BAD$. So $AC = BD$.
:::

::: proposition prop:cng-kite (The diagonals of a kite)
Let $ABCD$ be a kite with $AB = AD$ and $CB = CD$. Then the line $AC$ is the perpendicular bisector of the diagonal $BD$. So the diagonals cross at a right angle, and $AC$ halves $BD$.
:::

::: proof
The point $A$ is as far from $B$ as from $D$. By @thm:cng-equidistant, $A$ is on the perpendicular bisector of $BD$. So is $C$. Two different points fix one line, so the line $AC$ is that bisector.
:::

A rhombus has four equal sides. So it is a kite in two ways, with $AB = AD$ and $CB = CD$, and also with $BA = BC$ and $DA = DC$. By @prop:cng-kite, each diagonal is the perpendicular bisector of the other. Also, its opposite sides are equal, so a rhombus is a parallelogram.

A square has four right angles and four equal sides. So it is both a rectangle and a rhombus, and it has all the facts above. @fig:cng-special shows the three cases.

::: figure fig:cng-special {fig=s12-cng-special width=0.9}
A rectangle with four equal halves of its diagonals, a rhombus whose diagonals cross at a right angle, and a kite $ABCD$ with $AB = AD$ and $CB = CD$.
:::

::: pitfall pit:cng-converse (A fact and its converse)
The diagonals of a rectangle are equal. A learner reads this backwards: "a quadrilateral with equal diagonals is a rectangle". This is false. Draw two segments of 6 cm that cross at a right angle at the midpoint of one of them, 1 cm from an end of the other. The four ends make a kite with equal diagonals, and it has no right angle. The converse holds only for a parallelogram, as @exr:cng-rectangle-test shows.
:::

::: example ex:cng-rhombus (A diagonal of a rhombus)
A rhombus $ABCD$ has sides of 5 cm, and its diagonal $AC$ is 8 cm. How long is the diagonal $BD$?

Step 1. The diagonals cross at a point $M$, at a right angle, and they halve each other. So $AM = 4$ cm.

Step 2. The triangle $ABM$ has a right angle at $M$, with $AB = 5$ cm and $AM = 4$ cm. Draw $AM$, the perpendicular to it at $M$, and an arc of radius 5 cm about $A$. The arc cuts the perpendicular at $B$, and you measure $BM = 3$ cm. Chapter 9 finds this length by a calculation (@thm:pyth-theorem).

Step 3. So $BD = 2\,BM = 6$ cm.
:::

::: check chk:cng-quadrilaterals
1. In a parallelogram $ABCD$, $AB = 7$ and $\angle A = 65^\circ$. Find $CD$ and $\angle C$.
2. The diagonals of a parallelogram are 10 and 6. How long are the four halves?
3. Is every rhombus a kite? Is every kite a rhombus?
:::
