---
title: Solutions
---

## Check yourself

::: answer chk:ctr-concurrent
1. One point, if the lines are concurrent, or three points, one for each pair of lines.
2. A drawing shows the point only up to the width of a pencil line, and only for the triangle drawn. Lines can miss one point by less than 1 mm (@pit:ctr-drawing).
3. $D$ is between $A$ and $C$, and $E$ is between $A$ and $B$, so @lem:ctr-cevians-cross applies.
4. From Axiom 3, the two sides of a line (@def:prf-axiom-plane).
:::

::: answer chk:ctr-circumcentre
1. The hypotenuse is $\sqrt{25 + 144} = 13$ cm, and by @prop:ctr-right-triangle the circumradius is 6.5 cm.
2. @prop:cir-three-points, for the step that the perpendicular bisectors $m$ of $AB$ and $n$ of $BC$ meet.
3. We show that the point $O$ of $m$ and $n$ lies on the third bisector. Then the third bisector passes through $O$, and so it meets $m$ and $n$ there.
4. $PA = PC$, because both are radii. By @thm:iso-perp-bisector, $P$ lies on the perpendicular bisector of $AC$.
:::

::: answer chk:ctr-incentre
1. $s = 15$ cm, so $r = 30 / 15 = 2$ cm.
2. To use @thm:iso-angle-bisector (b) at $A$, the feet on the lines $AB$ and $AC$ must lie on the arms. For an angle less than $90^\circ$ this holds by @exr:iso-feet-on-arms. For an obtuse angle, a foot of a point in the interior can fall outside the arms, and a further argument is needed (@rem:iso-feet).
3. $\angle BIC = 90^\circ + 40^\circ = 130^\circ$.
4. The circumcircle passes through the vertices. The incircle touches the sides.
:::

::: answer chk:ctr-centroid
1. $CG = 6$ cm and $GF = 3$ cm.
2. The midpoint theorem (@thm:pgm-midpoint) in the triangle $ABC$.
3. $E$ is between $A$ and $C$, and $F$ is between $A$ and $B$, so @lem:ctr-cevians-cross applies.
4. $\left(\tfrac{1 + 5 + 3}{3}, \tfrac{2 + 2 + 8}{3}\right) = (3, 4)$.
:::

::: answer chk:ctr-orthocentre
1. At $B$: the legs $BA$ and $BC$ are two of the altitudes, and they meet at $B$.
2. The opposite sides of the parallelogram $ABA'C$ are equal (@thm:pgm-properties).
3. No property such as equal distances describes the points of an altitude, so we cannot check that a point lies on the third altitude in this way.
4. Let $D$ be the midpoint of $BC$. Then $AD \perp BC$ and $AD = \sqrt{25 - 9} = 4$ cm. The centroid is on $AD$ with $GD = \tfrac{1}{3} AD = \tfrac{4}{3}$ cm, and this is its distance from $BC$.
:::

::: answer chk:ctr-euler-line
1. $GH = 6$ cm and $OH = 9$ cm.
2. The test SAS (@thm:smr-sas). The sides $GA$ and $GH'$ are twice the sides $GD$ and $GO$.
3. If $O$ is on the line $AD$, then the triangles $GAH'$ and $GDO$ do not exist: their vertices are collinear.
4. They are one point (@ex:ctr-isosceles-centres).
:::

## Exercises

::: solution exr:ctr-match
(a) The circumcentre, where the perpendicular bisectors of the sides meet. (b) The incentre, where the angle bisectors meet. (c) The centroid, where the medians meet. (d) The orthocentre, where the altitudes meet.
:::

::: solution exr:ctr-right-numbers
(a) $AB = \sqrt{81 + 144} = 15$ cm, and $R = 7.5$ cm by @prop:ctr-right-triangle.

(b) At $C$, as in @sec:ctr-orthocentre.

(c) The median from $C$ goes to the midpoint $M$ of $AB$, and $CM = MA = 7.5$ cm. So $CG = \tfrac{2}{3} \cdot 7.5 = 5$ cm.

(d) The area is $\tfrac{1}{2} \cdot 9 \cdot 12 = 54\ \text{cm}^2$ and $s = 18$ cm, so $r = 3$ cm.
:::

::: solution exr:ctr-median-lengths
(a) $GD = 5$ cm and $AD = 15$ cm. (b) $BG = 5$ cm, so $BE = 7.5$ cm. (c) $CG = \tfrac{2}{3} \cdot 13.5 = 9$ cm.
:::

::: solution exr:ctr-inradius-numbers
(a) The triangle has a right angle, since $25 + 144 = 169$. Its area is $\tfrac{1}{2} \cdot 5 \cdot 12 = 30\ \text{cm}^2$ and $s = 15$ cm, so $r = 2$ cm.

(b) $s = 21$ cm, so $r = 84 / 21 = 4$ cm.

(c) $s = 9$ cm, so $r = 9\sqrt{3} / 9 = \sqrt{3} \approx 1.73$ cm.
:::

::: solution exr:ctr-draw
A careful drawing gives $OG \approx 0.7$ cm and $GH \approx 1.4$ cm, so $GH : OG \approx 2$. The exact values are $OG \approx 0.715$ cm and $GH \approx 1.430$ cm. The triangle is acute, since $8^2 < 6^2 + 7^2$, so all three points lie inside it.
:::

::: solution exr:ctr-folds
(a) The crease is the perpendicular bisector of $AB$: the fold lays $A$ onto $B$, so each point of the crease is equally far from $A$ and $B$. The three creases meet at the circumcentre.

(b) The crease is the bisector of $\angle A$, because the fold lays one arm onto the other. The three creases meet at the incentre.

(c) First find the midpoint of each side by folding one end onto the other. Then fold a line through each vertex and the midpoint of the opposite side. The three creases meet at the centroid.
:::

::: solution exr:ctr-euler-coordinates
(a) $G = \left(\tfrac{0 + 8 + 2}{3}, \tfrac{0 + 0 + 6}{3}\right) = \left(\tfrac{10}{3}, 2\right)$.

(b) The perpendicular bisector of $AB$ is the line $x = 4$. The midpoint of $AC$ is $(1, 3)$, and $AC$ has the slope 3, so its perpendicular bisector is $y - 3 = -\tfrac{1}{3}(x - 1)$. At $x = 4$ this gives $y = 2$, so $O = (4, 2)$.

(c) The altitude from $C$ is the line $x = 2$. The side $BC$ has the slope $\tfrac{6 - 0}{2 - 8} = -1$, so the altitude from $A$ has the slope 1 and is the line $y = x$. So $H = (2, 2)$.

(d) The three points lie on the line $y = 2$. $GH = \tfrac{10}{3} - 2 = \tfrac{4}{3}$ and $OG = 4 - \tfrac{10}{3} = \tfrac{2}{3}$, so $GH = 2\,OG$, and $G$ is between $H$ and $O$.
:::

::: solution exr:ctr-collinear
The midpoints of $AB$ and $BC$ are different points, because $A \ne C$. The perpendicular bisectors of $AB$ and $BC$ are both perpendicular to $\ell$, and they pass through different points of $\ell$, so they are different lines. By @cor:pll-corresponding-parallel they are parallel, so they have no common point. The centre of a circle through $A$, $B$, $C$ would be equally far from the three points, so by @thm:iso-perp-bisector it would lie on both bisectors. So there is no such circle.
:::

::: solution exr:ctr-right-converse
$OA = OC$, so $\angle OCA = \angle OAC = \angle A$ by the base angles theorem (@thm:cgr-base-angles). In the same way $\angle OCB = \angle B$. The point $O$ is between $A$ and $B$, so it is in the interior of $\angle ACB$, and $\angle C = \angle OCA + \angle OCB = \angle A + \angle B$ by Axiom 4. With the angle sum, $180^\circ = \angle A + \angle B + \angle C = 2 \angle C$, so $\angle C = 90^\circ$.
:::

::: solution exr:ctr-six-triangles
The triangles $GBD$ and $GDC$ have the equal bases $BD = DC$ on the line $BC$ and the same height, the distance from $G$ to $BC$. So their areas are equal; call each of them $x$. The same argument gives two triangles of area $y$ at $E$ and two of area $z$ at $F$. The triangles $ABD$ and $ADC$ also have equal bases and the same height, so $\operatorname{area}(ABD) = \operatorname{area}(ADC)$, that is, $2z + x = 2y + x$, and $y = z$. In the same way, the medians $BE$ and $CF$ give $x = z$ and $x = y$. So all six areas are equal, each one sixth of the area of $ABC$.
:::

::: solution exr:ctr-median-strips
In the triangle $ABD$, the segment $PR$ is parallel to $BD$. By @cor:smr-intercept-third, $PR / BD = AR / AD$. In the triangle $ADC$, the segment $RQ$ is parallel to $DC$, so $RQ / DC = AR / AD$. Since $BD = DC$, we get $PR = RQ$.
:::

::: solution exr:ctr-centroid-mean
The midpoint of $BC$ is $D = \left(\tfrac{1}{2}(x_2 + x_3), \tfrac{1}{2}(y_2 + y_3)\right)$. The point two thirds of the way from $A$ to $D$ has the first coordinate
$$ x_1 + \tfrac{2}{3} \left(\tfrac{1}{2}(x_2 + x_3) - x_1\right) = \tfrac{1}{3} x_1 + \tfrac{1}{3}(x_2 + x_3) , $$
and the second coordinate in the same way.
:::

::: solution exr:ctr-obtuse-h
The point $P$ is not $C$: otherwise $\angle ACB = 90^\circ$. Suppose that $P$ is on the ray $CB$. Then $\angle ACP = \angle ACB$ is obtuse, and the triangle $ACP$ has a right angle at $P$ and an obtuse angle at $C$. This is impossible by @cor:pll-one-obtuse. So $P$ is on the ray opposite to $CB$.
:::

::: solution exr:ctr-incentre-euler
By @ex:ctr-isosceles-centres, the four centres lie on the line $AD$, where $D$ is the midpoint of $BC$. The triangle is not equilateral, so $O \ne G$ by @thm:ctr-euler-line, and the Euler line is the line $OG$, which is $AD$. So $I$ lies on it.
:::

::: solution exr:ctr-student-gap
Part (b) needs the feet of $I$ on the lines $AB$ and $AC$ to lie on the rays $AB$ and $AC$ and to differ from $A$. For an obtuse angle a point in the interior can fail this test: when the point is near one arm, its foot on the other line falls on the opposite ray. For $120^\circ$ this happens when the angle between the ray to the point and one arm is more than $90^\circ$. Then the proof of part (b) does not work. The conclusion of the student is still true, because @rem:iso-feet shows that such a point is not equally far from the two lines. But the student has to give this argument. The text names the vertices so that $\angle A$ is acute, and uses part (b) only at that vertex. At the other two vertices it uses part (a), which has no such condition.
:::

::: solution exr:ctr-circumcentre-position
The angle $\angle AOB$ is an angle of the triangle $OAB$, so $\angle AOB < 180^\circ$. The points $C$ and $O$ are not on the line $AB$, so they are on the same side of it or on opposite sides. If they are on the same side, then $\angle C = \tfrac{1}{2} \angle AOB < 90^\circ$ by @thm:cir-inscribed (a). If they are on opposite sides, then $\angle C = 180^\circ - \tfrac{1}{2} \angle AOB > 90^\circ$ by @thm:cir-inscribed (b). So $\angle C < 90^\circ$ excludes the second case, and $\angle C > 90^\circ$ excludes the first.

Now let the triangle be acute. If $O$ were on the line $AB$, it would be on $AB$ and on the perpendicular bisector of $AB$, so it would be the midpoint of $AB$. Then $AB$ would be a diameter of the circumcircle, and $\angle C = 90^\circ$ by @cor:cir-semicircle (a), which is false. So $O$ is not on the line $AB$, and by the first part, $O$ is on the same side of $AB$ as $C$. In the same way, $O$ is on the same side of $BC$ as $A$ and on the same side of $CA$ as $B$. So $O$ is inside the triangle.
:::

::: solution exr:ctr-centroid-parallelogram
By the midpoint theorem in the triangle $ABC$, $FE \parallel BC$ and $FE = \tfrac{1}{2} BC$. In the triangle $GBC$, $PQ \parallel BC$ and $PQ = \tfrac{1}{2} BC$. So $FE = PQ$, and $FE \parallel PQ$ by @cor:pll-transitive. By @thm:pgm-tests (d), $FPQE$ is a parallelogram. Its diagonals $PE$ and $FQ$ lie on the lines $BE$ and $CF$, so they meet at $G$, and they bisect each other (@thm:pgm-properties). So $GE = GP = PB$, and $BG = 2\,GE$. In the same way $CG = 2\,GF$.
:::

::: solution exr:ctr-orthocentre-swap
The triangle is acute, so $H$ is inside it and is not on a side. In the triangle $HBC$, the altitude from $H$ is the line through $H$ perpendicular to $BC$, which is the line $AH$; it passes through $A$. The altitude from $B$ is perpendicular to $HC$. The line $HC$ is the altitude of $ABC$ from $C$, so it is perpendicular to $AB$, and the line through $B$ perpendicular to $HC$ is the line $BA$. It passes through $A$. In the same way the altitude from $C$ is the line $CA$. So $A$ is the orthocentre of $HBC$. In the same way $B$ is the orthocentre of $HCA$, and $C$ of $HAB$.
:::

::: solution exr:ctr-equal-centres
Let $D$ be the midpoint of $BC$. In each case we show $AB = AC$. The same argument at the other vertices gives $BA = BC$, so the triangle is equilateral.

(a) The line $AG$ is the median line $AD$, and the line $AH$ is the altitude from $A$. If $G = H$, they are the same line, so $AD \perp BC$. The triangles $ADB$ and $ADC$ are congruent by SAS, and $AB = AC$.

(b) If $O = H$ and $O \ne D$, then the line $OD$ is the perpendicular bisector of $BC$ and also the line through $O$ perpendicular to $BC$, which is the altitude from $A$. So $A$ is on the perpendicular bisector of $BC$, and $AB = AC$. If $O = D$, the angle at $A$ is a right angle (@exr:ctr-right-converse), so $H = A \ne D = O$, which is false.

(c) If $I = G$, then the bisector of $\angle A$ passes through $G$, so it meets $BC$ at $D$. By the angle bisector theorem of Chapter 6 (@thm:smr-angle-bisector), $AB / AC = BD / DC = 1$.
:::

::: solution exr:ctr-tangent-lengths
(a) The triangles $AYI$ and $AZI$ have right angles at $Y$ and $Z$, the common hypotenuse $AI$ and $IY = IZ$. By RHS (@thm:iso-rhs) they are congruent, so $AY = AZ$. The other two equations follow in the same way.

(b) Let $x = AY = AZ$, $y = BZ = BX$ and $z = CX = CY$. The points $X$, $Y$, $Z$ lie on the sides, so $x + y = c$, $y + z = a$ and $z + x = b$. Adding gives $x + y + z = s$, so $x = s - a$, $y = s - b$ and $z = s - c$. So $BX = s - b$ and $CX = s - c$.

(c) With $a = 5$, $b = 12$, $c = 13$ and $s = 15$: $AY = AZ = 10$, $BZ = BX = 3$ and $CX = CY = 2$. Each side is the sum of its two pieces: $5 = 3 + 2$, $12 = 10 + 2$, $13 = 10 + 3$.
:::

::: solution exr:ctr-largest-circle
The point $P$ cuts the triangle into the triangles $PBC$, $PCA$ and $PAB$, with the heights $d_a$, $d_b$, $d_c$ on the bases $a$, $b$, $c$. Adding their areas gives $\operatorname{area}(ABC) = \tfrac{1}{2}(a\, d_a + b\, d_b + c\, d_c)$. If the circle lies inside the triangle, then $d_a \ge \rho$. Otherwise the foot of $P$ on $BC$ is inside the circle. Then the point of the circle on the ray from $P$ through this foot lies beyond the line $BC$, outside the triangle. In the same way $d_b \ge \rho$ and $d_c \ge \rho$. So $2 \operatorname{area}(ABC) \ge \rho\,(a + b + c) = 2 \rho s$. Since $\operatorname{area}(ABC) = r s$, we get $\rho \le r$.
:::

::: hint exr:ctr-nine-point
In (a), $FL$ is parallel to $AH$, which is perpendicular to $BC$. In (e), $AK = \tfrac{1}{2} AH = OD$.
:::

::: solution exr:ctr-nine-point
(a) By the midpoint theorem in the triangles $ABC$ and $HBC$, the lines $FE$ and $LM$ are parallel to $BC$, so $FE \parallel LM$. In the triangles $ABH$ and $CAH$, the lines $FL$ and $EM$ are parallel to $AH$, so $FL \parallel EM$. So $FEML$ is a parallelogram. The line $AH$ is perpendicular to $BC$, so by @cor:pll-perp-to-parallel each of $FL$ and $EM$ is perpendicular to each of $FE$ and $LM$. The four angles are right angles, and $FEML$ is a rectangle.

(b) In the triangles $ABC$ and $AHC$, the lines $FD$ and $KM$ are parallel to $AC$. In the triangles $ABH$ and $CBH$, the lines $FK$ and $DM$ are parallel to $BH$, which is perpendicular to $AC$. As in (a), $DFKM$ is a rectangle.

(c) The diagonals of a rectangle are equal and bisect each other, so the four vertices are at the distance $\tfrac{1}{2} FM$ from the midpoint $N$ of $FM$. Both rectangles have the diagonal $FM$, so all six points lie on the circle with the centre $N$ and the radius $\tfrac{1}{2} FM$. The other diagonal $DK$ of the second rectangle also has the midpoint $N$, so it is a diameter.

(d) If $P$ is $D$ or $K$, it lies on the circle by (c). Otherwise $P$ is on the line $AH$, which is perpendicular to $BC$, so the triangle $KPD$ has a right angle at $P$. By @prop:ctr-right-triangle, the midpoint $N$ of its hypotenuse $DK$ has $NP = ND$. So $P$ lies on the circle.

(e) $AK = \tfrac{1}{2} AH = OD$ and $AK \parallel OD$. In the proof of @thm:ctr-euler-line, $H$ and $O$ are on opposite sides of the line $AD$, and $K$ is on the side of $H$. So $AKDO$ is a convex quadrilateral with a pair of opposite sides that are equal and parallel, and it is a parallelogram by @thm:pgm-tests (d). So $KD = AO = R$, and the radius is $\tfrac{1}{2} KD = \tfrac{1}{2} R$. In the same way $KH = OD$ and $KH \parallel OD$, so $KHDO$ is a parallelogram. Its diagonals $KD$ and $HO$ bisect each other, so the midpoint $N$ of $KD$ is the midpoint of $OH$.
:::
