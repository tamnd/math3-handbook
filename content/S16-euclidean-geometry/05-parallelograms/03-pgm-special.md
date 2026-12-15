---
title: Rectangles, rhombuses and squares
---

We use the names of S7, Chapter 3. A rectangle is a quadrilateral with four right angles. A rhombus is a quadrilateral with four equal sides. A square is a quadrilateral with four right angles and four equal sides, so it is both a rectangle and a rhombus. First we check that these shapes are parallelograms, so that @thm:pgm-properties applies to them.

::: proposition prop:pgm-special-parallelogram (Rectangles and rhombuses are parallelograms)
Every rectangle and every rhombus is a parallelogram.
:::

::: proof
Let $ABCD$ be a rectangle. The lines $AB$ and $DC$ are both perpendicular to the line $AD$, so they are parallel by @cor:pll-corresponding-parallel. In the same way the lines $AD$ and $BC$ are both perpendicular to $AB$, so they are parallel.

Let $ABCD$ be a rhombus, with all four sides equal to $s$. First we show that $B$ and $D$ are on opposite sides of the line $AC$. Suppose that they are on the same side. The triangles $ABC$ and $ADC$ have $AB = AD$, $BC = DC$ and the common side $AC$, so they are congruent by SSS, and $\angle CAB = \angle CAD$. The rays $AB$ and $AD$ are on the same side of the line $AC$ and make the same angle with the ray $AC$. By @def:prf-axiom-protractor (b) they are the same ray. On this ray there is one point at distance $s$ from $A$, by @def:prf-axiom-ruler, so $B = D$. This is false, so $B$ and $D$ are on opposite sides. Now the proof of @thm:pgm-tests (a) works word for word: SSS gives $\triangle ABC \cong \triangle CDA$, and the equal alternate angles give $AB \parallel DC$ and $BC \parallel AD$.
:::

So a rectangle and a rhombus have all the properties of a parallelogram. Each also has a property of its diagonals that a general parallelogram does not have, and that property is a test.

::: theorem thm:pgm-rectangle-rhombus (Diagonals of a rectangle, a rhombus and a square)
Let $ABCD$ be a parallelogram.

(a) $ABCD$ is a rectangle exactly when its diagonals are equal: $AC = BD$.

(b) $ABCD$ is a rhombus exactly when its diagonals are perpendicular: $AC \perp BD$.

(c) $ABCD$ is a rhombus exactly when the diagonal $AC$ bisects the angle $\angle A$.

(d) $ABCD$ is a square exactly when its diagonals are equal and perpendicular.
:::

@fig:pgm-family shows the three cases.

::: figure fig:pgm-family {fig=s16-pgm-family width=0.87}
The diagonals of (a) a rectangle, equal; (b) a rhombus, perpendicular, and each bisects two angles; (c) a square, equal and perpendicular.
:::

::: proof
In each part, the first half proves the property and the second half proves the test.

(a) Let $ABCD$ be a rectangle. The triangles $DAB$ and $CBA$ have $DA = CB$ by @thm:pgm-properties, the right angles $\angle DAB = \angle CBA$, and the common side $AB$. By SAS they are congruent, so $DB = CA$. Now let $ABCD$ be a parallelogram with $AC = BD$. The triangles $DAB$ and $CBA$ have $DA = CB$, $AB = BA$ and $DB = CA$, so by SSS they are congruent, and $\angle DAB = \angle CBA$. These are co-interior angles of the parallel lines $AD$ and $BC$, so they add up to $180^\circ$ by @thm:pll-parallel-alternate. So each of them is $90^\circ$. The opposite angles are equal, so $\angle C = \angle A = 90^\circ$ and $\angle D = \angle B = 90^\circ$, and $ABCD$ is a rectangle.

(b) Let the diagonals meet at $O$, which is the midpoint of each, by @thm:pgm-properties. Let $ABCD$ be a rhombus. Then $BA = BC$, and $O$ is the midpoint of $AC$. By @cor:cgr-isosceles-half, the segment $BO$ is perpendicular to $AC$. So $BD \perp AC$. Now let $ABCD$ be a parallelogram with $AC \perp BD$. The triangles $AOB$ and $COB$ have $AO = CO$, the right angles at $O$, and the common side $OB$. By SAS, $AB = CB$. The opposite sides are equal as well, so all four sides are equal.

(c) Let $ABCD$ be a rhombus. By SSS, $\triangle ABC \cong \triangle ADC$, so $\angle BAC = \angle DAC$, and $AC$ bisects $\angle A$. Now let $ABCD$ be a parallelogram with $\angle BAC = \angle DAC$. Alternate angles of parallel lines give $\angle DAC = \angle BCA$ and $\angle BAC = \angle DCA$. So $\angle BCA = \angle DAC = \angle BAC = \angle DCA$. In the triangles $ABC$ and $ADC$ we have $\angle BAC = \angle DAC$, the common side $AC$, and $\angle BCA = \angle DCA$. By ASA they are congruent, so $AB = AD$. With the equal opposite sides, all four sides are equal.

(d) A square is a rectangle and a rhombus, so its diagonals are equal by (a) and perpendicular by (b). If the diagonals of a parallelogram are equal and perpendicular, then it is a rectangle by (a) and a rhombus by (b), so it is a square.
:::

::: example ex:pgm-carpenter
A carpenter makes a frame for a door. She cuts the two long sides to the same length and the two short sides to the same length, and joins them. The frame is convex, so it is a parallelogram by @thm:pgm-tests (a). Then she measures the two diagonals with a tape. If they are equal, the frame is a rectangle by @thm:pgm-rectangle-rhombus (a), and its corners are right angles. One measurement checks all four corners. The first step matters: the theorem is about parallelograms, and the next pitfall shows a frame with equal diagonals that is not a rectangle.
:::

## False converses

A trapezoid, as in S7, is a quadrilateral with at least one pair of parallel sides. Let $ABCD$ be a trapezoid with $AB \parallel DC$. It is an **isosceles trapezoid** when its angles at the ends of $AB$ are equal: $\angle A = \angle B$. Every rectangle is an isosceles trapezoid. In @exr:pgm-isosceles-trapezoid you prove that an isosceles trapezoid has $AD = BC$ and $AC = BD$.

::: pitfall pit:pgm-false-converses (Tests that are not tests)
Each statement below sounds like a test, and each is false. @fig:pgm-false gives a counterexample to each.

1. "A quadrilateral with equal diagonals is a rectangle." An isosceles trapezoid that is not a rectangle has equal diagonals.
2. "A quadrilateral with one pair of parallel sides and the other pair equal is a parallelogram." The same isosceles trapezoid has $AB \parallel DC$ and $AD = BC$.
3. "A quadrilateral with perpendicular diagonals is a rhombus." A kite with sides 2, 2, 4 and 4 has perpendicular diagonals.
4. "A quadrilateral in which a diagonal bisects two angles is a rhombus." In the same kite, the diagonal through the vertices between equal sides bisects the angles at both ends.

The true tests in @thm:pgm-rectangle-rhombus begin with a parallelogram. Before you use one, prove that the quadrilateral is a parallelogram.
:::

::: figure fig:pgm-false {fig=s16-pgm-false width=0.75}
Counterexamples. (a) An isosceles trapezoid: $AB \parallel DC$, $AD = BC$ and $AC = BD$, but it is neither a parallelogram nor a rectangle. (b) A kite: its diagonals are perpendicular and $KM$ bisects the angles at $K$ and $M$, but it is not a rhombus.
:::

Statement 2 is a near miss of @thm:pgm-tests (d). There the equal sides are the parallel sides. If the equal pair and the parallel pair are different pairs, the quadrilateral may be a parallelogram or an isosceles trapezoid.

::: check chk:pgm-special
1. A parallelogram has diagonals of length 7 and 7. What kind of parallelogram is it?
2. The diagonals of a quadrilateral are perpendicular and bisect each other. What kind of quadrilateral is it, and which results show it?
3. A quadrilateral has four right angles and two neighbouring sides equal. Is it a square?
:::
