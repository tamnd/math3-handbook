---
title: Solutions
---

## Check yourself

::: answer chk:cir-chords
1. 5. The foot $M$ of the perpendicular from $O$ is the midpoint of the chord, so $MB = 12$, and $OM^2 = 13^2 - 12^2 = 25$.
2. @cor:cir-line-twice: a line and a circle have at most two common points, whatever the radius.
3. 9 cm, by @prop:cir-equal-chords.
:::

::: answer chk:cir-tangents
1. $PO = 13$. The triangle $OAP$ has a right angle at $A$ (@thm:cir-tangent-radius), so $PO^2 = 5^2 + 12^2 = 169$.
2. Two points, one point and no point, by @prop:cir-line-distance.
3. $50^\circ$. The angles of the kite $OAPB$ at $A$ and $B$ are right angles, and its four angles add up to $360^\circ$, so $\angle APB = 360^\circ - 90^\circ - 90^\circ - 130^\circ$.
:::

::: answer chk:cir-inscribed
1. $70^\circ$ on the major arc and $110^\circ$ on the minor arc, by @thm:cir-inscribed.
2. $56^\circ$. By @cor:cir-semicircle, $\angle ACB = 90^\circ$, so $\angle ABC = 90^\circ - 34^\circ$.
3. In Case 3 the centre is not inside the triangle $ABC$. So the angles of the triangle at $A$, $B$ and $C$ are not the sums of base angles, and the computation of Case 2 does not hold.
:::

::: answer chk:cir-cyclic
1. $\angle C = 180^\circ - 75^\circ = 105^\circ$ and $\angle D = 180^\circ - 110^\circ = 70^\circ$, by @thm:cir-cyclic.
2. Yes. The kite is convex, and $\angle B + \angle D = 90^\circ + 90^\circ = 180^\circ$, so it is cyclic by @thm:cir-cyclic-converse (applied to the pair $B$, $D$).
3. $40^\circ$ on the other side, by @thm:cir-tangent-chord, and $180^\circ - 40^\circ = 140^\circ$ on the same side, as in the proof of @thm:cir-cyclic.
:::

::: answer chk:cir-power
1. $PD = 6 \cdot 4 / 3 = 8$, by @thm:cir-intersecting-chords.
2. $\sqrt{5 \cdot 20} = 10$, by @prop:cir-tangent-secant.
3. The power is $3^2 - 5^2 = -16$, and $PA \cdot PB = 16$, by @prop:cir-power.
:::

## Solutions to the exercises

::: solution exr:cir-chord-numbers
By @thm:cir-chord-perp, the perpendicular from $O$ meets the chord at its midpoint, so $r^2 = d^2 + (c/2)^2$ by the theorem of Pythagoras.

(a) $d^2 = 169 - 25 = 144$, so $d = 12$.

(b) $(c/2)^2 = 625 - 49 = 576$, so $c/2 = 24$ and $c = 48$.

(c) $r^2 = 36 + 64 = 100$, so $r = 10$.
:::

::: solution exr:cir-words
(a) True: a diameter is a segment whose ends are on the circle.

(b) True, by the definition of a tangent to a circle (@def:cir-tangent).

(c) True, by @thm:cir-chord-perp (a).

(d) False. The inscribed angle is half the central angle, when they stand on the same minor arc (@thm:cir-inscribed).

(e) False. A rhombus that is not a square is not cyclic (@ex:cir-rectangle-cyclic). Only the rectangles are cyclic parallelograms (@exr:cir-parallelogram).

(f) True. The vertices of a triangle are not collinear, so @prop:cir-three-points applies.
:::

::: solution exr:cir-angle-numbers
(a) $\angle ACB = 42^\circ$ by @thm:cir-inscribed (a). The point $D$ is on the other side of $AB$ from $O$, so $\angle ADB = 180^\circ - 42^\circ = 138^\circ$ by @thm:cir-inscribed (b).

(b) $\angle AOB = 2 \cdot 62^\circ = 124^\circ$, and $\angle ADB = 180^\circ - 62^\circ = 118^\circ$.

(c) $\angle ACB = 90^\circ$ by @cor:cir-semicircle, so $\angle CBA = 90^\circ - 27^\circ = 63^\circ$.
:::

::: solution exr:cir-cyclic-numbers
(a) By @thm:cir-cyclic, $\angle C = 180^\circ - 68^\circ = 112^\circ$ and $\angle D = 180^\circ - 97^\circ = 83^\circ$.

(b) $2x + 3x = 180$, so $x = 36$, and the angles are $72^\circ$ and $108^\circ$.

(c) The angles $\angle ABC$ and $\angle CBE$ form a linear pair, so $\angle ABC = 106^\circ$. Then $\angle D = 180^\circ - 106^\circ = 74^\circ$. The exterior angle at $B$ equals the interior angle at the opposite vertex $D$.
:::

::: solution exr:cir-power-numbers
(a) $8 \cdot 3 = 4 \cdot PD$, so $PD = 6$, by @thm:cir-intersecting-chords.

(b) $PB = PA + AB = 16$, so $PT^2 = 4 \cdot 16 = 64$ and $PT = 8$, by @prop:cir-tangent-secant.

(c) $3 \cdot 10 = 5 \cdot PD$, so $PD = 6$ and $CD = PD - PC = 1$, by @prop:cir-secants.
:::

::: solution exr:cir-tangent-numbers
(a) The angle $\angle OAP$ is a right angle (@thm:cir-tangent-radius), so $PA^2 = 10^2 - 6^2 = 64$ and $PA = 8$.

(b) The angles of the kite $OAPB$ at $A$ and $B$ are right angles, so $\angle AOB = 360^\circ - 180^\circ - \angle APB \approx 180^\circ - 74^\circ = 106^\circ$. @exr:cir-tangent-angle proves this rule.
:::

::: solution exr:cir-diameter-longest
Every diameter has length $2r$. Let $AB$ be a chord that is not a diameter. Then $O$ is not on the line $AB$ (see the proof of @thm:cir-chord-perp), and $OAB$ is a triangle. By the triangle inequality (@thm:iso-triangle-inequality), $AB < OA + OB = 2r$.
:::

::: solution exr:cir-parallel-chords
In the convex quadrilateral $ABDC$ the sides are $AB$, $BD$, $DC$ and $CA$, and the four vertices lie on the circle, so it is cyclic. Its opposite angles at $A$ and $D$ give $\angle BAC + \angle BDC = 180^\circ$ (@thm:cir-cyclic). The lines $AB$ and $CD$ are parallel, and $B$ and $D$ are on the same side of their transversal $AC$, by convexity. So the interior angles on the same side add up to $180^\circ$: $\angle BAC + \angle ACD = 180^\circ$ (@thm:pll-parallel-alternate with a linear pair). Hence $\angle ACD = \angle BDC$.

The points $B$ and $D$ are on the same side of the line $AC$, so by @cor:cir-same-arc, $\angle ADC = \angle ABC$. The parallel lines give the equal alternate angles $\angle ABC = \angle BCD$ for the transversal $BC$, since $A$ and $D$ are on opposite sides of $BC$ (@lem:pgm-diagonals). So $\angle ADC = \angle BCD$.

The triangles $ACD$ and $BDC$ have the common side $CD$, $\angle ACD = \angle BDC$ and $\angle ADC = \angle BCD$. By ASA (@thm:cgr-asa), with $A \to B$, $C \to D$, $D \to C$, they are congruent. So $AC = BD$.
:::

::: solution exr:cir-tangent-angle
By @thm:cir-equal-tangents (c), the line $OP$ is the perpendicular bisector of $AB$; let it meet $AB$ at the midpoint $Y$. In the right triangle $OAP$ the angles at $O$ and $P$ are acute, so the foot $Y$ of the perpendicular from $A$ is between $O$ and $P$. If it were not, one of the triangles $AYO$ and $AYP$ would have two angles of at least $90^\circ$, against @cor:pll-one-obtuse. As $Y$ is between $A$ and $B$, it is inside both angles $\angle AOB$ and $\angle APB$, so
$$\angle AOB + \angle APB = (\angle AOY + \angle YOB) + (\angle APY + \angle YPB).$$
In the right triangles $OAP$ and $OBP$ the acute angles add up to $90^\circ$ (@cor:pll-angle-facts), so $\angle AOP + \angle APO = 90^\circ$ and $\angle BOP + \angle BPO = 90^\circ$. The sum is $180^\circ$.

If $C$ is on the major arc, it is on the side of $O$, so $\angle ACB = \tfrac{1}{2}\angle AOB$ by @thm:cir-inscribed (a), and $\angle APB = 180^\circ - 2\angle ACB$.
:::

::: solution exr:cir-pitot
Let the circle touch $AB$, $BC$, $CD$ and $DA$ at $K$, $L$, $M$ and $N$. By @thm:cir-equal-tangents (a), the two tangent segments from each vertex are equal: $AK = AN = a$, $BK = BL = b$, $CL = CM = c$ and $DM = DN = d$. Each point of contact lies on its side, so $AB = a + b$, $CD = c + d$, $BC = b + c$ and $DA = d + a$. Both sums $AB + CD$ and $BC + DA$ equal $a + b + c + d$.
:::

::: solution exr:cir-parallelogram
A parallelogram has equal opposite angles, $\angle A = \angle C$ (@thm:pgm-properties). If it is cyclic, then $\angle A + \angle C = 180^\circ$ (@thm:cir-cyclic), so $\angle A = \angle C = 90^\circ$, and in the same way $\angle B = \angle D = 90^\circ$. So it is a rectangle.

Let $ABCD$ be a trapezoid with $AB \parallel DC$; it is convex. The parallel lines give $\angle A + \angle D = 180^\circ$ and $\angle B + \angle C = 180^\circ$, as interior angles on the same side of the transversals $AD$ and $BC$. If $ABCD$ is cyclic, then $\angle A + \angle C = 180^\circ$, so $\angle C = \angle D$, and $\angle A = 180^\circ - \angle D = 180^\circ - \angle C = \angle B$. Conversely, if $\angle A = \angle B$, then $\angle A + \angle C = \angle B + \angle C = 180^\circ$, and $ABCD$ is cyclic by @thm:cir-cyclic-converse.
:::

::: solution exr:cir-median-right
The point $M$ is the midpoint of $AB$, so $MA = MB = \tfrac{1}{2}AB = MC$. So $A$, $B$ and $C$ are on the circle with centre $M$ and radius $MA$, and $AB$ is a diameter of it. By @cor:cir-semicircle (a), $\angle ACB = 90^\circ$.
:::

::: solution exr:cir-horizon
Work in kilometres, with $2R = 12\,742$. As in @ex:cir-horizon, the distance to the horizon from a height $h$ is $\sqrt{h(2R + h)}$. For the lighthouse, $\sqrt{0.045 \cdot 12\,742.045} \approx \sqrt{573.4} \approx 23.9$ km. For the ship, $\sqrt{0.010 \cdot 12\,742.01} \approx \sqrt{127.4} \approx 11.3$ km. The line of sight between the lamps must pass above the sea. At the greatest distance it touches the sea at one point of the horizon of both lamps, so the distance is about $23.9 + 11.3 = 35.2$ km.
:::

::: solution exr:cir-common-chord
The centres are different: two circles with the same centre and a common point have the same radius, so they are the same circle. The centre $O_1$ is equally far from $A$ and $B$, since both are on the first circle, and the same holds for $O_2$. By @thm:iso-perp-bisector, both centres are on the perpendicular bisector of $AB$. Two different points fix a line, so the line $O_1 O_2$ is this perpendicular bisector.
:::

::: solution exr:cir-altitudes
The angles $\angle BEC$ and $\angle BFC$ are right angles, so by @cor:cir-semicircle (b) the points $E$ and $F$ are on the circle with diameter $BC$. In an acute triangle the feet lie on the sides, so $E$ is between $A$ and $C$, and $F$ is between $A$ and $B$.

The points $E$ and $B$ are on opposite sides of the line $CF$. Indeed, $F$ is between $A$ and $B$, so $A$ and $B$ are on opposite sides, and $E$ is on the ray $CA$, so it is on the side of $A$. As in the proof of @thm:cir-cyclic, $\angle FEC + \angle FBC = 180^\circ$. The angles $\angle AEF$ and $\angle FEC$ form a linear pair, so $\angle AEF = 180^\circ - \angle FEC = \angle FBC = \angle ABC$.
:::

::: solution exr:cir-arc-locus
Let $M$ be the midpoint of $AB$. It is inside the circle (@lem:cir-inside), so the line $MP$ is a secant, and it meets the circle at a point $P'$ of the ray $MP$. The point $P'$ is on the side of $AB$ where $P$ and $C$ are (@lem:prf-ray-one-side), so $\angle AP'B = \angle ACB = \angle APB$ by @cor:cir-same-arc. If $P \ne P'$, one of them is between $M$ and the other, and the exterior angle argument in the proof of @thm:cir-cyclic-converse shows that the angles at $P$ and $P'$ are different. So $P = P'$.
:::

::: solution exr:cir-tangent-chord-converse
The tangent at $A$ is not the line $AB$, so it has points on both sides of $AB$; let $T'$ be one on the side of $T$. By @thm:cir-tangent-chord, $\angle T'AB = \angle ACB = \angle TAB$. The rays $AT$ and $AT'$ are on the same side of the line $AB$ and make the same angle with $AB$, so by Axiom 4 (b) they are the same ray. So $T$ is on the tangent at $A$.
:::

::: solution exr:cir-two-tangent-circles
Let $O_1$ and $O_2$ be the centres. Both radii $O_1 P$ and $O_2 P$ are perpendicular to $\ell$ (@thm:cir-tangent-radius), and the circles are on opposite sides of $\ell$, so $P$ is between $O_1$ and $O_2$ on one line $m \perp \ell$.

If the line $AB$ is $m$, then the tangents at $A$ and $B$ are both perpendicular to $m$, so they are parallel. Otherwise the triangles $O_1 PA$ and $O_2 PB$ are isosceles. Their angles at $P$ are vertically opposite angles, so they are equal, and so are their base angles: $\angle O_1 AP = \angle O_2 BP$. These are alternate angles for the lines $O_1 A$ and $O_2 B$ and the transversal $AB$, so $O_1 A \parallel O_2 B$ (@thm:pll-alternate-parallel). The tangent at $A$ is perpendicular to $O_1 A$, so it is perpendicular to $O_2 B$ too (@cor:pll-perp-to-parallel). The tangent at $B$ is also perpendicular to $O_2 B$. Two different lines perpendicular to one line are parallel (@cor:pll-corresponding-parallel), so it is enough to show that the two tangents are different lines. The tangent at $A$ meets the first circle only at $A$, and the line $AB$ also contains the point $P \ne A$ of that circle, so the tangent at $A$ is not the line $AB$. A line through both $A$ and $B$ is the line $AB$, so the tangent at $A$ does not pass through $B$, and it is not the tangent at $B$. So the tangents are different, and they are parallel.
:::

::: solution exr:cir-all-isosceles
(a) By @thm:cir-inscribed, an inscribed angle is half the measure of the arc on which it stands. The equal angles $\angle BAP$ and $\angle CAP$ stand on the arcs $BP$ and $CP$ that do not contain $A$, so these arcs have equal measures. Both are less than $180^\circ$, since each angle is half of $\angle A < 180^\circ$, so they are minor arcs with equal central angles $\angle BOP = \angle COP$. By @prop:cir-equal-chords, $PB = PC$, and by @thm:iso-perp-bisector, $P$ is on the perpendicular bisector of $BC$.

The angle bisector at $A$ and the perpendicular bisector of $BC$ are different lines. If they were the same, $A$ would be on the perpendicular bisector of $BC$, and $AB = AC$. Two different lines meet at most once, so $P$ is the point where they meet, the point $P$ of @pit:cgr-all-isosceles.

(b) The segment $BC$ meets the line $AP$ at $D$, so $B$ and $C$ are on opposite sides of the line $AP$. Both are on the circle, so, as in the proof of @thm:cir-cyclic with the chord $AP$, $\angle ABP + \angle ACP = 180^\circ$. If both were right angles, the triangles $ABP$ and $ACP$ would have right angles at $B$ and $C$, equal angles at $A$ and the common side $AP$. By AAS (@thm:pll-aas) they would be congruent, and $AB = AC$.

(c) By (b), one of the two angles is obtuse and the other is acute. Name the points so that $\angle ABP > 90^\circ > \angle ACP$.

The foot $E$ is not $B$, since $\angle ABP \ne 90^\circ$. If $E$ were on the ray $BA$, the triangle $PBE$ would have a right angle at $E$ and the obtuse angle $\angle PBE = \angle PBA$ at $B$, against @cor:pll-one-obtuse. So $E$ is on the ray opposite to $BA$: it lies on the line $AB$ beyond $B$, outside the side $AB$.

The foot $F$ is not $C$, since $\angle ACP \ne 90^\circ$, and it is not $A$, since $\angle PAC = \tfrac{1}{2}\angle A < 90^\circ$. If $F$ were beyond $C$, the triangle $PCF$ would have a right angle at $F$ and the angle $\angle PCF = 180^\circ - \angle ACP > 90^\circ$ at $C$. If $F$ were beyond $A$, the triangle $PAF$ would have a right angle at $F$ and the angle $\angle PAF = 180^\circ - \angle PAC > 90^\circ$ at $A$. Both are impossible, so $F$ is between $A$ and $C$, on its side.

So in step 4 of the false proof, $AC = AF + FC$ but $AB = AE - EB$, and the conclusion fails.
:::

::: solution exr:cir-power-line
The point $P$ is on the line $AB$ but not between $A$ and $B$, so by @lem:cir-inside it is outside both circles. Let $PT_1$ and $PT_2$ be tangent segments to the two circles. By @prop:cir-tangent-secant, $PT_1^2 = PA \cdot PB$ and $PT_2^2 = PA \cdot PB$. So $PT_1 = PT_2$.

Let a common tangent touch the circles at $T_1$ and $T_2$, and let it meet the line $AB$ at $M$. Each point of a tangent other than its point of contact is outside its circle, so $M$ is not between $A$ and $B$, by @lem:cir-inside. If $M$ were $A$, then $A$ would be on both tangents and so the point of contact of each, and $T_1 = T_2 = A$. This is impossible. Both centres would lie on the perpendicular to the tangent at $A$ (@thm:cir-tangent-radius). They also lie on the perpendicular bisector of $AB$, which does not contain $A$. These two lines are different, so they have at most one common point. Then the circles would have the same centre and both pass through $A$, so they would be the same circle. In the same way, $M$ is not $B$. So by the first part, $MT_1 = MT_2$. As $T_1 \ne T_2$ are on one line through $M$, and $M$ is equally far from them, $M$ is the midpoint of $T_1 T_2$.
:::
