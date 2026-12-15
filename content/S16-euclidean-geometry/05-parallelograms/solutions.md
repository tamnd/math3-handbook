---
title: Solutions
---

## Check yourself

::: answer chk:pgm-properties
1. $\angle D = 107^\circ$, and $\angle A = \angle C = 180^\circ - 107^\circ = 73^\circ$.
2. 5, 5, 7 and 7. The diagonals bisect each other.
3. Rows 1, 2 and 9. They use @thm:pll-parallel-alternate, whose proof uses Axiom 6.
:::

::: answer chk:pgm-tests
1. No. The point $X$ is the midpoint of $KM$ but not of $LN$. In fact $KLMN$ is not a parallelogram at all, since by @thm:pgm-properties (c) the diagonals of a parallelogram bisect each other.
2. No. A kite $ABCD$ with $BA = BC$ and $DA = DC$ has $\angle A = \angle C$, and these angles can be $75^\circ$ while $\angle B = 120^\circ$ and $\angle D = 90^\circ$. Test (b) needs both pairs of opposite angles.
3. Test (c). The crossing point $O$ is given, and it shows that $B$ and $D$ are on opposite sides of the line $AC$. The other tests need convexity to get this fact from @lem:pgm-diagonals.
:::

::: answer chk:pgm-special
1. A rectangle, by @thm:pgm-rectangle-rhombus (a).
2. A rhombus. By @thm:pgm-tests (c) it is a parallelogram, and by @thm:pgm-rectangle-rhombus (b) a parallelogram with perpendicular diagonals is a rhombus.
3. Yes. It is a rectangle, so a parallelogram, and its opposite sides are equal. With two neighbouring sides equal, all four sides are equal.
:::

::: answer chk:pgm-midpoint
1. 3, 4 and 5.5.
2. $AX = 4.5$. By @thm:pgm-midpoint-converse, $X$ is the midpoint of $AC$.
3. Row 6 goes from equal alternate angles to parallel lines. This is the test @thm:pll-alternate-parallel, which needs only Axioms 1 to 5. Row 8 goes the other way, from parallel lines to equal angles, and this direction needs Axiom 6.
:::

::: answer chk:pgm-intercepts
1. 4 cm. The three pieces on the second transversal are equal, and they add up to 12 cm.
2. $10 + 16 = 26$.
3. A square. The diagonals of a square are equal and perpendicular, so the midpoint parallelogram is a rhombus and a rectangle.
:::

## Exercises

::: solution exr:pgm-angles
(a) $\angle C = 64^\circ$, and $\angle B = \angle D = 180^\circ - 64^\circ = 116^\circ$.

(b) $2 \cdot (11 + 6) = 34$.

(c) $AC = 2 \cdot 4.5 = 9$ and $OD = \tfrac{1}{2} \cdot 13 = 6.5$.

(d) $\angle A + 3 \angle A = 180^\circ$, so $\angle A = \angle C = 45^\circ$ and $\angle B = \angle D = 135^\circ$.
:::

::: solution exr:pgm-which-test
(a) Yes, test (d).

(b) No. An isosceles trapezoid that is not a rectangle has $AB \parallel DC$ and $AD = BC$.

(c) Yes, test (c).

(d) Yes, test (b).

(e) No. A kite with $AB = AD = 2$ and $CB = CD = 4$.

(f) No. The same kite has perpendicular diagonals.
:::

::: solution exr:pgm-midsegment-numbers
(a) $EF = \tfrac{1}{2} BC = 6$, $FD = \tfrac{1}{2} CA = 5$ and $DE = \tfrac{1}{2} AB = 4$.

(b) The perimeter of $DEF$ is $15$, half of the perimeter $30$ of $ABC$.

(c) $DE$ joins the midpoints of $BC$ and $CA$, so $DE \parallel AB$.
:::

::: solution exr:pgm-family-table
| Property | Parallelogram | Rectangle | Rhombus | Square |
| --- | --- | --- | --- | --- |
| The diagonals bisect each other | always | always | always | always |
| The diagonals are equal | not always | always | not always | always |
| The diagonals are perpendicular | not always | not always | always | always |
| Each diagonal bisects two angles | not always | not always | always | always |
| Neighbouring angles add up to $180^\circ$ | always | always | always | always |
:::

::: solution exr:pgm-intercepts-numbers
(a) All four pieces on the second transversal are equal to $4.2$, by @thm:pgm-equal-intercepts applied to each three lines in a row. So $B_1 B_5 = 4 \cdot 4.2 = 16.8$ and $B_2 B_4 = 2 \cdot 4.2 = 8.4$.

(b) No. Move the second transversal along the lines, keeping its direction. The pieces stay $4.2$, but $A_1 B_1$ changes.
:::

::: solution exr:pgm-true-false
(a) True. By @thm:pgm-tests (c) it is a parallelogram, and by @thm:pgm-rectangle-rhombus (a) a parallelogram with equal diagonals is a rectangle.

(b) False. Take $A = (0, 1)$, $C = (4, 1)$, $B = (1, 3)$ and $D = (1, -1)$. The diagonals have length 4 and are perpendicular, but $AB = \sqrt{5}$ and $BC = \sqrt{13}$. The diagonals do not bisect each other, so the quadrilateral is not even a parallelogram.

(c) True. Let $\angle A = 90^\circ$. Then $\angle C = 90^\circ$, and $\angle B = \angle D = 180^\circ - 90^\circ = 90^\circ$, by @thm:pgm-properties and the co-interior angles.

(d) True. Let $\angle A = \angle B = \angle C = 90^\circ$. The lines $AD$ and $BC$ are both perpendicular to $AB$, so they are parallel by @cor:pll-corresponding-parallel. The line $DC$ is perpendicular to $BC$, so it is perpendicular to $AD$ too by @cor:pll-perp-to-parallel. So $\angle D = 90^\circ$.

(e) False. A kite with sides 2, 2, 4 and 4.

(f) True. If $AB = BC$, then $CD = AB$ and $DA = BC$ by @thm:pgm-properties, so all four sides are equal.
:::

::: solution exr:pgm-bisectors
The angles $\angle A$ and $\angle B$ are co-interior angles of the parallel lines $AD$ and $BC$ with the transversal $AB$, so $\angle A + \angle B = 180^\circ$. In the triangle $ABX$, the angle at $A$ is $\tfrac{1}{2} \angle A$ and the angle at $B$ is $\tfrac{1}{2} \angle B$. By the angle sum (@thm:pll-angle-sum),
$$ \angle AXB = 180^\circ - \tfrac{1}{2} (\angle A + \angle B) = 180^\circ - 90^\circ = 90^\circ. $$
:::

::: solution exr:pgm-crossed-proof
(a) The triangles $ABC$ and $CDA$ have $AB = CD$, $BC = DA$ and the common side $AC$. By SSS, $\triangle ABC \cong \triangle CDA$, and so $\angle BAC = \angle DCA$.

(b) The angles $\angle BAC$ and $\angle DCA$ are alternate angles only when $B$ and $D$ are on opposite sides of the line $AC$. In the crossed frame $B$ and $D$ are on the same side, so the two angles are not alternate angles, and @thm:pll-alternate-parallel does not apply.
:::

::: solution exr:pgm-midpoint-parallelogram
The segments $AC$ and $MP$ have the same midpoint $N$. By @thm:pgm-tests (c), $AMCP$ is a parallelogram, so $CP \parallel AM$ and $CP = AM$ by @thm:pgm-properties. Since $M$ is on $AB$ and $AM = MB$, we get $CP \parallel MB$ and $CP = MB$. The quadrilateral $MBCP$ is convex, so by @thm:pgm-tests (d) it is a parallelogram. So $MP = BC$ and $MP \parallel BC$, and $MN = \tfrac{1}{2} MP = \tfrac{1}{2} BC$.

The assumption replaces rows 7 and 8. Test (d) uses @lem:pgm-diagonals to get the opposite sides of a diagonal, and then the equal alternate angles. Without the assumption we would prove row 7 again.
:::

::: solution exr:pgm-medial
By @thm:pgm-midpoint each midsegment is half of the side it is parallel to: $EF = \tfrac{1}{2} BC$, $FD = \tfrac{1}{2} CA$ and $DE = \tfrac{1}{2} AB$. Also $AF = FB = \tfrac{1}{2} AB$, $BD = DC = \tfrac{1}{2} BC$ and $CE = EA = \tfrac{1}{2} CA$. So each of the four triangles has sides $\tfrac{1}{2} AB$, $\tfrac{1}{2} BC$ and $\tfrac{1}{2} CA$. By SSS,
$$ \triangle AFE \cong \triangle FBD \cong \triangle EDC \cong \triangle DEF. $$
In each, the first letter is the vertex between the sides $\tfrac{1}{2} AB$ and $\tfrac{1}{2} CA$, and the second is the vertex between $\tfrac{1}{2} AB$ and $\tfrac{1}{2} BC$.
:::

::: solution exr:pgm-diagonal-points
Let $O$ be the midpoint of $AC$, where the diagonals of $ABCD$ meet. The point $E$ is on the ray $AB$ and $F$ is on the ray $CD$. So $E$ is on the side of the line $AC$ where $B$ is, and $F$ is on the side where $D$ is, by @lem:prf-ray-one-side. These are opposite sides, by @lem:pgm-diagonals. So $\angle OAE = \angle BAC$ and $\angle OCF = \angle DCA$ are alternate angles of the parallel lines $AB$ and $DC$, and they are equal. With $AO = CO$ and $AE = CF$, SAS gives $\triangle AOE \cong \triangle COF$. So $OE = OF$ and $\angle AOE = \angle COF$.

The ray opposite to $OE$ makes with $OC$ an angle equal to $\angle AOE$, by vertically opposite angles, and it lies on the side of $D$. By @def:prf-axiom-protractor (b), only one ray on that side makes this angle, and $OF$ is such a ray. So $F$ is on the ray opposite to $OE$, and $O$ is between $E$ and $F$. So $O$ is the midpoint of $EF$. The diagonals $AC$ and $EF$ of $AECF$ bisect each other, and @thm:pgm-tests (c) shows that $AECF$ is a parallelogram. The segment $EF$ passes through $O$.
:::

::: solution exr:pgm-varignon-shapes
(a) By @thm:pgm-varignon, $PQ \parallel AC$ and $QR \parallel BD$. If $AC \perp BD$, then by @cor:pll-perp-to-parallel the line $PQ$ is perpendicular to $BD$, and then to $QR$. So the parallelogram $PQRS$ has a right angle at $Q$. By @exr:pgm-true-false (c) it is a rectangle.

(b) $PQ = \tfrac{1}{2} AC$ and $QR = \tfrac{1}{2} BD$. If $AC = BD$, two neighbouring sides of $PQRS$ are equal, so it is a rhombus by @exr:pgm-true-false (f).

(c) For a square, both (a) and (b) apply, so $PQRS$ is a square. An isosceles trapezoid has equal diagonals (@exr:pgm-isosceles-trapezoid), so $PQRS$ is a rhombus.
:::

::: solution exr:pgm-construct
Draw a ray from one end $A$ of the segment $AB$. With the compasses, mark seven equal pieces $AP_1 = P_1 P_2 = \dots = P_6 P_7$ on the ray. Join $P_7$ to $B$. Through $P_1, \dots, P_6$ draw lines parallel to $P_7 B$, by copying the angle at $P_7$. They cut $AB$ at six points, which divide it into seven equal parts. The reason is @thm:pgm-equal-intercepts for eight parallel lines, with the line through $A$ parallel to $P_7 B$, as in @ex:pgm-divide.
:::

::: hint exr:pgm-isosceles-trapezoid
If $\angle A = 90^\circ$, the trapezoid is a rectangle. Otherwise drop the perpendiculars $DD'$ and $CC'$ to the line $AB$, and compare the triangles $AD'D$ and $BC'C$ with AAS.
:::

::: solution exr:pgm-isosceles-trapezoid
If $\angle A = \angle B = 90^\circ$, then $ABCD$ has $\angle C = \angle D = 90^\circ$ by co-interior angles, so it is a rectangle, and @thm:pgm-properties and @thm:pgm-rectangle-rhombus give the result. Otherwise let $D'$ and $C'$ be the feet of the perpendiculars from $D$ and $C$ to the line $AB$ (@thm:pll-perpendicular-exists). The segments $DD'$ and $CC'$ are perpendicular segments between the parallel lines $AB$ and $DC$, so $DD' = CC'$ by @cor:pgm-parallel-segments. In the triangle $AD'D$, the angle at $A$ is $\angle A$ if $D'$ is on the ray $AB$, and $180^\circ - \angle A$ if it is on the opposite ray. If $\angle A < 90^\circ$, the second case is impossible, since the triangle would have two angles of at least $90^\circ$. If $\angle A > 90^\circ$, the first case is impossible for the same reason. The same holds at $B$, and $\angle A = \angle B$. So in both cases the angles of the triangles at $A$ and at $B$ are equal. The triangles $AD'D$ and $BC'C$ have these equal angles, right angles at $D'$ and $C'$, and $DD' = CC'$. By AAS (@thm:pll-aas) they are congruent, so $AD = BC$.

Now the triangles $DAB$ and $CBA$ have $DA = CB$, $\angle DAB = \angle CBA$ and the common side $AB$. By SAS they are congruent, so $DB = CA$.
:::

::: hint exr:pgm-trapezoid-midsegment
Let $K$ be the midpoint of the diagonal $AC$. Use the midpoint theorem in the triangles $ACD$ and $CAB$, and then Axiom 6 to show that $M$, $K$ and $N$ are on one line.
:::

::: solution exr:pgm-trapezoid-midsegment
Let $K$ be the midpoint of $AC$. In the triangle $ADC$, $MK$ is a midsegment, so $MK \parallel DC$ and $MK = \tfrac{1}{2} DC$. In the triangle $CBA$, $KN$ is a midsegment, so $KN \parallel AB$ and $KN = \tfrac{1}{2} AB$. The line $MK$ is parallel to $DC$, and $DC \parallel AB$, so $MK \parallel AB$ by @cor:pll-transitive. The lines $MK$ and $KN$ pass through $K$ and are parallel to $AB$, so by Axiom 6 they are the same line. So $M$, $K$ and $N$ are on one line, parallel to $AB$.

By @lem:pgm-diagonals, $B$ and $D$ are on opposite sides of the line $AC$. The point $M$ is on the ray $AD$ and $N$ is on the ray $CB$, so $M$ and $N$ are on opposite sides too, by @lem:prf-ray-one-side. So the segment $MN$ meets the line $AC$, and the meeting point is $K$, the only common point of the lines $MN$ and $AC$. So $K$ is between $M$ and $N$, and
$$ MN = MK + KN = \tfrac{1}{2} DC + \tfrac{1}{2} AB = \tfrac{1}{2} (AB + DC). $$
:::

::: hint exr:pgm-third
Draw the line through $M$ parallel to $BQ$. It meets $AC$ at $Y$. Use @thm:pgm-midpoint-converse in the triangle $BCQ$ and then in the triangle $AMY$.
:::

::: solution exr:pgm-third
Let the line through $M$ parallel to $BQ$ meet $AC$ at $Y$. In the triangle $CBQ$, $M$ is the midpoint of $CB$, and the line $MY$ is parallel to $BQ$. By @thm:pgm-midpoint-converse, $Y$ is the midpoint of $CQ$, so $QY = YC$. In the triangle $AMY$, $P$ is the midpoint of $AM$, and the line $BQ$ passes through $P$ and is parallel to $MY$. By @thm:pgm-midpoint-converse again, the line $BQ$ meets $AY$ at its midpoint. The line $BQ$ meets the line $AC$ only at $Q$, so $Q$ is the midpoint of $AY$, and $AQ = QY$. So $AQ = QY = YC$, and $AQ = \tfrac{1}{3} AC$.
:::

::: hint exr:pgm-varignon-dent
Show first that the lines $QR$ and $PS$ are different, with the sides of the line $BD$. Then the lines $PQ$ and $SR$ cannot be the same line either.
:::

::: solution exr:pgm-varignon-dent
The first paragraph of the proof of @thm:pgm-varignon does not use convexity: it gives $PQ \parallel AC \parallel SR$ and $QR \parallel BD \parallel PS$ with the lengths. Only the proof that the lines are different must change, because $B$ and $D$ are now on the same side of the line $AC$.

Use the line $BD$. The point $Q$ is on the ray $BC$ and $R$ is on the ray $DC$, so both are on the side of $C$, by @lem:prf-ray-one-side. The points $P$ and $S$ are on the rays $BA$ and $DA$, so both are on the side of $A$. These sides are different, so the line $QR$, which does not meet $BD$, is on the side of $C$, and the line $PS$ is on the side of $A$. So the lines $QR$ and $PS$ are different, and parallel by @cor:pll-transitive. If the lines $PQ$ and $SR$ were one line, then $P$, $Q$, $R$ and $S$ would all lie on it, and the lines $QR$ and $PS$ would be this line too. This is false. So $PQ$ and $SR$ are different parallel lines, and $PQRS$ is a parallelogram.
:::

::: hint exr:pgm-square-inside
Show that the four triangles $HAE$, $EBF$, $FCG$ and $GDH$ are congruent. Then find the angle $\angle HEF$ from the angles at $E$ along the line $AB$.
:::

::: solution exr:pgm-square-inside
Let the side of the square be $a$ and $AE = x$. Then $EB = FC = GD = HA = a - x$. The triangles $HAE$, $EBF$, $FCG$ and $GDH$ have a right angle between sides $a - x$ and $x$, so they are congruent by SAS. So $HE = EF = FG = GH$, and $EFGH$ is a rhombus, so a parallelogram by @prop:pgm-special-parallelogram.

From $\triangle HAE \cong \triangle EBF$ we get $\angle AHE = \angle BEF$. In the triangle $HAE$, $\angle AHE + \angle AEH = 90^\circ$, by the angle sum. So $\angle AEH + \angle BEF = 90^\circ$. The angles $\angle AEH$, $\angle HEF$ and $\angle FEB$ fill the straight angle at $E$, so $\angle HEF = 180^\circ - 90^\circ = 90^\circ$. A parallelogram with a right angle is a rectangle, by @exr:pgm-true-false (c). A rectangle with four equal sides is a square.
:::

::: hint exr:pgm-centroid
Let $X$ and $Y$ be the midpoints of $BG$ and $CG$. Show that $MNYX$ is a parallelogram whose diagonals are $MY$ and $NX$, and that they meet at $G$.
:::

::: solution exr:pgm-centroid
Let $X$ and $Y$ be the midpoints of $GB$ and $GC$. In the triangle $ABC$, $MN \parallel BC$. In the triangle $GBC$, $XY \parallel BC$. In the triangle $BAG$, $MX \parallel AG$, and in the triangle $CAG$, $NY \parallel AG$. The lines $MN$ and $XY$ are different. Indeed, $X$ is on the line $BN$, and this line meets the line $MN$ only at $N$. But $X \ne N$, since $X$ is between $B$ and $G$ and $G$ is between $B$ and $N$. So $X$ is not on the line $MN$. So $MN \parallel XY$ by @cor:pll-transitive. In the same way $MX \parallel NY$. So $MNYX$ is a parallelogram.

Its diagonals are $MY$, which lies on the line $CM$, and $NX$, which lies on the line $BN$. These lines meet at $G$, so the diagonals meet at $G$. By @thm:pgm-properties (c), $GX = GN$ and $GY = GM$. Since $X$ is the midpoint of $BG$, $BG = 2 \, GX = 2 \, GN$. In the same way $CG = 2 \, GY = 2 \, GM$.

Now let the median from $A$, to the midpoint of $BC$, meet $BN$ at $G'$. The same argument for the medians from $A$ and from $B$ gives $BG' = 2 \, G'N$. So $G$ and $G'$ are points of the segment $BN$ with $BG = BG' = \tfrac{2}{3} BN$. By the ruler axiom there is only one such point, so $G' = G$. The three medians pass through $G$.
:::

::: hint exr:pgm-bimedians
Show that $PK$ and $LR$ are both parallel to $BC$, and that $PL$ and $KR$ are both parallel to $AD$. For the second part, use the diagonals of two parallelograms.
:::

::: solution exr:pgm-bimedians
In the triangle $ABC$, $PK$ is a midsegment, so $PK \parallel BC$. In the triangle $DBC$, $LR$ is a midsegment, so $LR \parallel BC$. In the triangle $BAD$, $PL \parallel AD$, and in the triangle $CAD$, $KR \parallel AD$. If the lines $PK$ and $LR$ were the same line, then $P$, $K$, $L$ and $R$ would lie on it, and this line would be parallel to $BC$ and, through $PL$, to $AD$. Then $AD \parallel BC$, which is false. So $PK$ and $LR$ are different lines, both parallel to $BC$, and they are parallel. In the same way $PL \parallel KR$. So $PKRL$ is a parallelogram. Its diagonals are $PR$ and $KL$, and they bisect each other by @thm:pgm-properties (c). So the midpoint of $KL$ is the midpoint of $PR$.

By @thm:pgm-varignon, $PQRS$ is a parallelogram, with diagonals $PR$ and $QS$. They bisect each other, so the midpoint of $QS$ is the midpoint of $PR$ too. So all three segments have the same midpoint.
:::

::: hint exr:pgm-ruler-only
Place the straightedge so that its two edges pass through $A$ and $B$, and draw both lines. Then place it the other way across $AB$ and draw two more lines. Look for a parallelogram with diagonal $AB$.
:::

::: solution exr:pgm-ruler-only
Place the straightedge so that one edge passes through $A$ and the other through $B$. This is possible since $AB > 3$ cm. Draw the line $\ell$ along the edge through $A$ and the line $m$ along the edge through $B$. Then place the straightedge across $AB$ at the other slant, again with $A$ on one edge and $B$ on the other, and draw the lines $\ell'$ through $A$ and $m'$ through $B$. Let $\ell$ meet $m'$ at $X$, and let $m$ meet $\ell'$ at $Y$. In the quadrilateral $AXBY$, $AX$ lies on $\ell$ and $BY$ on $m$, which are parallel, and $XB$ lies on $m'$ and $YA$ on $\ell'$, which are parallel. So $AXBY$ is a parallelogram. Draw the line $XY$ along an edge. By @thm:pgm-properties (c) it meets $AB$ at the midpoint of $AB$.
:::
