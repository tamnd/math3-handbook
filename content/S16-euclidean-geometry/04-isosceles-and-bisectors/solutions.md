---
title: Solutions
---

## Check yourself

::: answer chk:iso-converse
1. $\angle X = \angle Z$, so the sides opposite them are equal: $YZ = XY$. $\angle Y = 180^\circ - 144^\circ = 36^\circ$.
2. $180^\circ - 2 \cdot 35^\circ = 110^\circ$.
3. $4x + 40 = 180$, so $x = 35$, and the angles are $70^\circ$, $70^\circ$ and $40^\circ$. Two angles are equal, so the triangle is isosceles by @thm:iso-converse.
4. By @prop:iso-apex-line, the bisector of $\angle A$ is the line through the midpoint of $BC$ and is perpendicular to $BC$. So $BD = 5$ cm and $\angle ADB = 90^\circ$.
:::

::: answer chk:iso-larger-side
1. $\angle C = 180^\circ - 72^\circ - 54^\circ = 54^\circ$. The largest angle is $\angle A$, so the longest side is $BC$. Since $\angle B = \angle C$, the sides $AC$ and $AB$ are equal.
2. The angle opposite the side 8.
3. $KL = LM$, so $\angle M = \angle K$ (the angles opposite $KL$ and $LM$). The longest side is $KM = 9$, so the largest angle is $\angle L$.
:::

::: answer chk:iso-triangle-inequality
1. Yes: $6 + 7 = 13 > 12$. No: $6 + 7 = 13$ is not more than 13.
2. $7 - 3 < x < 7 + 3$, so $x$ is 5, 6, 7, 8 or 9.
3. $AB + BC = AC$, so the three points are collinear and $B$ is between $A$ and $C$.
:::

::: answer chk:iso-shortest
1. No: by @thm:iso-shortest every segment from $P$ to $\ell$ is at least 5 cm long. No: only the segment to the foot is 5 cm long, and the others are longer.
2. Yes, by RHS (@thm:iso-rhs).
3. Yes, by SAS: the right angle lies between the two legs. Match the leg 5 of one with the leg 5 of the other.
:::

::: answer chk:iso-perp-bisector
1. $MA = 5$ cm, and $\angle PMA = 90^\circ$ by @thm:iso-perp-bisector.
2. The circle with centre $O$ and radius 3 cm.
3. $90^\circ$, since the line $PQ$ is the perpendicular bisector of $AB$ (@cor:iso-two-points).
:::

::: answer chk:iso-angle-bisector
1. 4 cm, by @thm:iso-angle-bisector (a).
2. $35^\circ$. The angle is less than $90^\circ$, so the feet lie on the arms (@exr:iso-feet-on-arms), and by @thm:iso-angle-bisector (b), $P$ is on the bisector.
3. To show that the feet lie on the arms: a triangle cannot have a right angle and an obtuse angle.
:::

## Exercises

::: solution exr:iso-find-angles
(a) $\angle R = 180^\circ - 40^\circ - 70^\circ = 70^\circ = \angle Q$. The sides opposite $Q$ and $R$ are equal: $PR = PQ$ (@thm:iso-converse).

(b) $2\angle C + 2\angle C + \angle C = 180^\circ$, so $\angle C = 36^\circ$ and $\angle A = \angle B = 72^\circ$. The sides opposite $A$ and $B$ are equal: $BC = AC$.

(c) $\angle X = 180^\circ - 120^\circ = 60^\circ$ (a linear pair), so $\angle Z = 60^\circ$. All three angles are equal, and the triangle is equilateral by @cor:iso-equilateral.
:::

::: solution exr:iso-order-sides
(a) $\angle C = 70^\circ$. By @thm:iso-larger-side, the order of the sides is the order of the opposite angles: $BC < AC < AB$.

(b) The angle opposite $DE$ is $\angle F$, opposite $EF$ is $\angle D$, opposite $DF$ is $\angle E$. So $\angle F < \angle D < \angle E$.
:::

::: solution exr:iso-which-lengths
(a) No, $4 + 5 < 10$. No three points have these distances, because $AB + BC \ge AC$ for all points. (b) Yes, $6 + 6 > 11$. (c) No, $1.5 + 2.5 = 4$: the points are collinear, and the point with the distances 1.5 and 2.5 to the others is between them. (d) Yes, $7 + 24 > 25$.
:::

::: solution exr:iso-isosceles-third
By @cor:iso-difference, $9 < x < 21$, so $x$ is one of the 11 numbers from 10 to 20. If the triangle is isosceles, $x$ is 6 or 15, and only 15 is allowed. The perimeter is $6 + 15 + 15 = 36$ cm.
:::

::: solution exr:iso-locus-words
(a) The points lie on the perpendicular bisector of $AB$ and on the circle of radius 5 cm about $A$. There are two such points, one on each side of $AB$, each 4 cm from the midpoint of $AB$ (by Pythagoras, $\sqrt{25 - 9} = 4$).

(b) Two lines parallel to $\ell$, one on each side of it, each at the distance 2 cm.

(c) The bisector of the right angle, without its vertex, by @thm:iso-angle-bisector and @exr:iso-feet-on-arms.
:::

::: solution exr:iso-true-false
(a) True: two angles are equal (@thm:iso-converse). (b) True: $AB$ is opposite $\angle C$ and $AC$ is opposite $\angle B$ (@thm:iso-larger-side). (c) True, by @cor:iso-longest-side. (d) False: the largest angle is opposite the longest side, 5.
:::

::: solution exr:iso-distance-numbers
(a) No: every segment from $P$ to $\ell$ is at least 6 cm long (@thm:iso-shortest). For 6 cm, one point, the foot $F$. For 10 cm, two points, one on each side of $F$ (@ex:iso-rhs-use shows that they are equally far from $F$).

(b) $FQ = \sqrt{10^2 - 6^2} = 8$ cm.
:::

::: solution exr:iso-apex-bisector
Let $X$ be on the ray opposite to $AB$, so that $\angle XAC$ is the exterior angle at $A$, and let $AY$ be its bisector, with $AY \parallel BC$. Then $\angle YAC = \angle C$ (alternate angles) and $\angle XAY = \angle B$ (corresponding angles), by @thm:pll-parallel-alternate. Since $\angle XAY = \angle YAC$, we get $\angle B = \angle C$, and $AB = AC$ by @thm:iso-converse.
:::

::: solution exr:iso-equal-altitudes
The triangles $BEC$ and $CFB$ have right angles at $E$ and $F$, the common hypotenuse $BC$, and $BE = CF$. By @thm:iso-rhs, with $B \leftrightarrow C$, $E \leftrightarrow F$, $C \leftrightarrow B$, they are congruent. So $\angle ECB = \angle FBC$. Since $E$ is on the segment $AC$ and $F$ on $AB$, this says $\angle C = \angle B$, and $AB = AC$ by @thm:iso-converse.
:::

::: solution exr:iso-converse-alt
Let $\angle B = \angle C$, and assume $AB \ne AC$; say $AC > AB$ (the other case is the same with $B$ and $C$ exchanged). By @thm:iso-larger-side (a), $\angle B > \angle C$, a contradiction. So $AB = AC$.

The proof of @thm:iso-larger-side (a) uses Axiom 2, the base angles theorem, the exterior angle inequality and Axiom 4 (c). It does not use @thm:iso-converse, so the new proof is not circular.
:::

::: solution exr:iso-hypotenuse
$AB > AC$ and $AB > BC$ by @cor:iso-longest-side. $AB < AC + BC$ is the triangle inequality. Adding $AC < AB$ and $BC < AB$ gives $AC + BC < 2AB$.
:::

::: solution exr:iso-cevian-shorter
The angles $\angle ADB$ and $\angle ADC$ form a linear pair, so one of them is at least $90^\circ$. If $\angle ADB \ge 90^\circ$, it is the largest angle of $\triangle ADB$, so $AB > AD$ by @cor:iso-longest-side (or @thm:iso-larger-side if it is $90^\circ$). If $\angle ADC \ge 90^\circ$, then in the same way $AC > AD$, and $AB > AC > AD$.
:::

::: solution exr:iso-quadrilateral-diagonals
In the triangles $OAB$, $OBC$, $OCD$ and $ODA$, the triangle inequality gives $AB < OA + OB$, $BC < OB + OC$, $CD < OC + OD$ and $DA < OD + OA$. Adding, $p < 2(OA + OC) + 2(OB + OD) = 2(AC + BD)$, since $O$ is between $A$ and $C$ and between $B$ and $D$.

In the triangles $ABC$, $ACD$, $ABD$ and $BCD$: $AC < AB + BC$, $AC < CD + DA$, $BD < AB + DA$ and $BD < BC + CD$. Adding, $2(AC + BD) < 2p$.
:::

::: solution exr:iso-half-perimeter
The triangle inequality in the triangles $PAB$, $PBC$ and $PCA$ gives $PA + PB > AB$, $PB + PC > BC$ and $PC + PA > CA$. Adding, $2(PA + PB + PC) > AB + BC + CA$.
:::

::: solution exr:iso-three-villages
Assume that two points $P \ne Q$ are each equally far from $A$, $B$ and $C$. By @cor:iso-two-points, the line $PQ$ is the perpendicular bisector of $AB$ and also of $BC$. So the lines $AB$ and $BC$ are both perpendicular to $PQ$, and both pass through $B$. By @thm:pll-perpendicular-exists there is only one such line, so $A$, $B$ and $C$ are on one line. This contradicts the data.
:::

::: solution exr:iso-find-error
The first sentence takes $m$ through $P$. That is what we want to prove, so the proof is circular (@pit:prf-circular). Also the proof shows $PA = PB$, which was given. A correct proof is the second half of the proof of @thm:iso-perp-bisector: join $P$ to the midpoint $M$, prove $\triangle PMA \cong \triangle PMB$ by SSS, and conclude that $PM \perp AB$.
:::

::: solution exr:iso-feet-on-arms
Since $P$ is in the interior, $\angle AOP < \angle AOB \le 90^\circ$ by Axiom 4 (c). If $F = O$, then $\angle AOP = 90^\circ$, which is false. If $F$ is on the ray opposite to $OA$, then $\angle POF = 180^\circ - \angle AOP > 90^\circ$, and $\triangle POF$ has a right angle at $F$ and an obtuse angle at $O$, against @thm:pll-angle-sum. So $F$ lies on the ray $OA$ and $F \ne O$.
:::

::: hint exr:iso-two-lines-locus
Let $F$ and $G$ be the feet on $\ell_1$ and $\ell_2$. First show that $F \ne O$ and $G \ne O$ when $PF = PG$. Then use RHS in the triangles $OFP$ and $OGP$.
:::

::: solution exr:iso-two-lines-locus
Let $F$ and $G$ be the feet of the perpendiculars from $P$ to $\ell_1$ and $\ell_2$.

Let the line $OP$ bisect one of the four angles. The line $OP$ is made of two opposite rays. If one of them bisects an angle, the other bisects the vertically opposite angle, by @thm:prf-vertical-angles. So the ray $OP$ bisects one of the four angles, and @thm:iso-angle-bisector (a) gives $PF = PG$.

Conversely, let $PF = PG$. The point $P$ is on neither line: if $P$ were on $\ell_1$, then $PF = 0 = PG$ and $P$ would be on both lines, so $P = O$. So $P$ is in the interior of one of the four angles. Let $r_1$ on $\ell_1$ and $r_2$ on $\ell_2$ be its arms, let $\theta$ be its size, and let $a$ be the angle between $r_1$ and the ray $OP$. By Axiom 4 (c), the angle between the ray $OP$ and $r_2$ is $\theta - a$. If $F$ is on $r_1$, then $\angle FOP = a$; if $F$ is on the opposite ray, then $\angle FOP = 180^\circ - a$ (a linear pair). In the same way, $\angle GOP$ is $\theta - a$ or $180^\circ - \theta + a$.

The feet differ from $O$: if $F = O$, then $PG = PF = PO$, so $G = O$ by @thm:iso-shortest, and both lines are perpendicular to $OP$ at $O$, against @thm:prf-perpendicular-unique. So the right triangles $OFP$ and $OGP$ exist. They have the common hypotenuse $OP$ and $PF = PG$, so they are congruent by @thm:iso-rhs, and $\angle FOP = \angle GOP$. Of the four cases, two give $\theta = 180^\circ$, which is false. The other two give $a = \theta - a$ and $180^\circ - a = 180^\circ - \theta + a$. Both say $\theta = 2a$, so the ray $OP$ bisects the angle between $r_1$ and $r_2$.
:::

::: hint exr:iso-inside-point
Use the triangle inequality twice, in $\triangle PDC$ and in $\triangle BAD$.
:::

::: solution exr:iso-inside-point
In $\triangle PDC$, $PC < PD + DC$. So
$$PB + PC < PB + PD + DC = BD + DC,$$
because $P$ is between $B$ and $D$. In $\triangle BAD$, $BD < BA + AD$. So
$$BD + DC < BA + AD + DC = AB + AC,$$
because $D$ is between $A$ and $C$. Together, $PB + PC < AB + AC$. This is Euclid's Proposition I.21.
:::

::: hint exr:iso-ssa-larger
If $AC < DF$, choose $G$ on the ray $DF$ with $DG = AC$, and look at $\triangle EGF$.
:::

::: solution exr:iso-ssa-larger
If $AC = DF$, the triangles are congruent by SAS. Assume $AC \ne DF$, say $AC < DF$ (the other case is the same with the triangles exchanged). On the ray $DF$ choose $G$ with $DG = AC$; then $G$ is between $D$ and $F$. By SAS, $\triangle ABC \cong \triangle DEG$, so $EG = BC = EF$. In the isosceles $\triangle EGF$ the base angles $\angle EGF$ and $\angle EFG$ are equal, and their sum is less than $180^\circ$, so $\angle EGF < 90^\circ$. So $\angle EGD = 180^\circ - \angle EGF > 90^\circ$, and in $\triangle DEG$ the side $DE$ opposite this angle is the longest (@cor:iso-longest-side): $DE > EG$. That says $AB > BC$, against $BC \ge AB$. So $AC = DF$.
:::

::: hint exr:iso-polygon-inequality
Use induction on $n$, and the inequality $AB + BC \ge AC$ for any three points.
:::

::: solution exr:iso-polygon-inequality
For $n = 2$ both sides are $A_1A_2$. Assume the claim for $n$ points, and take $n + 1$ points. By the claim for $A_1, \ldots, A_n$,
$$A_1A_n \le A_1A_2 + \cdots + A_{n-1}A_n.$$
For any three points, $A_1A_{n+1} \le A_1A_n + A_nA_{n+1}$: this is the triangle inequality when the points are not collinear, and it follows from the ruler (Axiom 2) when they are. So
$$A_1A_{n+1} \le A_1A_2 + \cdots + A_{n-1}A_n + A_nA_{n+1}.$$
:::

::: hint exr:iso-heron-reflection
Reflect $B$ in $\ell$: let $H$ be the foot of the perpendicular from $B$, and $B'$ the point on the ray opposite to $HB$ with $HB' = HB$. Then $XB = XB'$ for each $X$ on $\ell$.
:::

::: solution exr:iso-heron-reflection
Let $H$ and $B'$ be as in the hint. The line $\ell$ is perpendicular to $BB'$ at its midpoint $H$, so it is the perpendicular bisector of $BB'$, and $XB = XB'$ for each $X$ of $\ell$ (@thm:iso-perp-bisector). The points $A$ and $B'$ are on different sides of $\ell$, so the segment $AB'$ meets $\ell$ at a point $X_0$ (Axiom 3). For any $X$ of $\ell$,
$$AX + XB = AX + XB' \ge AB' = AX_0 + X_0B' = AX_0 + X_0B,$$
and the inequality is strict unless $X$ is on the segment $AB'$, that is, unless $X = X_0$. So $X_0$ is the best point. At $X_0$ the lines $X_0A$ and $X_0B$ make equal angles with $\ell$: the angle of incidence equals the angle of reflection.
:::

::: hint exr:iso-median-half-sum
Extend $AM$ beyond $M$ to $D$ with $MD = AM$, and compare $\triangle AMB$ with $\triangle DMC$.
:::

::: solution exr:iso-median-half-sum
Choose $D$ on the ray opposite to $MA$ with $MD = MA$. The triangles $AMB$ and $DMC$ have $MA = MD$, $MB = MC$, and equal angles at $M$ (vertically opposite angles, @thm:prf-vertical-angles). By SAS they are congruent, so $DC = AB$. The point $C$ is not on the line $AD$, because that line meets the line $BC$ only at $M$. In $\triangle ACD$, $AD < AC + CD$, that is $2AM < AC + AB$.
:::

::: hint exr:iso-hinge
Copy $\triangle DEF$ onto $AB$: take $G$ on the same side of $AB$ as $C$ with $\angle BAG = \angle EDF$ and $AG = AC$. Then let the bisector of $\angle GAC$ meet $BC$ at $K$, and show $KG = KC$.
:::

::: solution exr:iso-hinge
By Axioms 4 (b) and 2, choose $G$ on the same side of the line $AB$ as $C$ with $\angle BAG = \angle D$ and $AG = DF = AC$. Since $\angle BAG < \angle BAC$, the ray $AG$ is in the interior of $\angle BAC$, and $G \ne C$. By SAS, $\triangle ABG \cong \triangle DEF$, so $BG = EF$.

The bisector of $\angle GAC$ lies in the interior of $\angle BAC$, so it meets the segment $BC$ at a point $K$. The triangles $AGK$ and $ACK$ have $AG = AC$, the common side $AK$ and equal angles at $A$, so they are congruent by SAS, and $KG = KC$. Then
$$BC = BK + KC = BK + KG \ge BG = EF.$$
Equality would need $K$ on the segment $BG$. Then $G$ is on the line $BC$, on the ray $KC$, with $KG = KC$, so $G = C$, which is false. So $BC > EF$.

The converse: if $AB = DE$, $AC = DF$ and $BC > EF$, then $\angle A > \angle D$. If $\angle A = \angle D$, SAS gives $BC = EF$; if $\angle A < \angle D$, the theorem gives $BC < EF$. Both contradict $BC > EF$.
:::

::: hint exr:iso-steiner-lehmus
Assume $\angle B > \angle C$. In $\triangle DBC$ and $\triangle ECB$, use @exr:iso-hinge to get $CD > BE$. Then choose $F$ so that $BDFE$ is a parallelogram (Chapter 5), so that $DF = BE$ and $EF = BD = CE$. Compare the angles of the triangles $CEF$ and $CDF$ at $C$ and at $F$, and use @thm:iso-larger-side to get $CD < DF = BE$, a contradiction.
:::
