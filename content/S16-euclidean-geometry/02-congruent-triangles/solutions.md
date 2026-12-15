---
title: Solutions
---

## Check yourself

::: answer chk:cgr-matching
1. $YZ = VW$, and $\angle W = \angle Z$.
2. Yes. Both send $A \to Q$, $B \to R$ and $C \to P$; only the order in which we list the pairs is different.
3. No. The second sends $C \to Q$, $A \to R$ and $B \to P$, which is a different matching.
:::

::: answer chk:cgr-sas
1. The angle $\angle PQR$ at $Q$, where the two sides meet.
2. Yes: $\angle B$ is between $AB$ and $BC$, and $\triangle ABC \cong \triangle XYZ$.
3. No. The angle at $A$ is not between the sides $AB$ and $BC$, so this is not SAS.
:::

::: answer chk:cgr-base-angles
1. $\angle Q = \angle R$, and the base is $QR$.
2. $\angle C = \angle B = 73^\circ$. The lengths are not needed.
3. The matching $A \to A$, $B \to B$, $C \to C$ gives only $\angle B = \angle B$. We need the matching that sends $B$ to $C$.
:::

::: answer chk:cgr-asa
1. $KM$.
2. $B \to Q$ and $C \to R$, so $A \to P$, and $\triangle ABC \cong \triangle PQR$.
3. On the opposite ray, $C'$ would make the angle $180^\circ - \angle EDF$ with $DE$, by the linear pair. Then row 2 would be false, and SAS would not apply.
:::

::: answer chk:cgr-sss
1. $A \to Y$, $B \to Z$ and $C \to X$, so $\triangle ABC \cong \triangle YZX$.
2. Then the segment $CG$ crosses the line $AB$ at a point $H$, by plane separation, and the two isosceles triangles $ACG$ and $BCG$ exist.
3. Yes. The diagonal cuts the frame into two triangles. By SSS the angles of each triangle are fixed, so the angles of the frame, which are angles of the triangles or sums of them, are fixed too.
:::

::: answer chk:cgr-using
1. SSS, with the common side $AC$.
2. No. The angle at $P$ is not between $PQ$ and $QR$. This is SSA, which is not a test.
3. Step 4. The point $E$ lies beyond $B$, so $AB = AE - EB$ and not $AE + EB$. The figure put $P$ inside the triangle, and the proof read this from the figure.
:::

## Exercises

::: solution exr:cgr-list-parts
(a) $PQ = ST$, $QR = TU$, $RP = US$, $\angle P = \angle S$, $\angle Q = \angle T$ and $\angle R = \angle U$.

(b) $\angle R = \angle U$, and $QR = TU$.

(c) $\triangle RPQ \cong \triangle UST$.
:::

::: solution exr:cgr-find-matching
(a) $K \to X$, $L \to Z$ and $M \to Y$.

(b) SAS: $KL = XZ$, $\angle L = \angle Z$ and $LM = ZY$, and the angle is between the two sides. So $\triangle KLM \cong \triangle XZY$.

(c) $\angle X$.
:::

::: solution exr:cgr-which-test
(a) SAS, $\triangle ABC \cong \triangle DEF$. (b) ASA, $\triangle ABC \cong \triangle DEF$. (c) No test: the angle at $A$ is not between $AB$ and $BC$. (d) No test. (e) SSS, $\triangle ABC \cong \triangle EFD$. (f) ASA with the matching $C \to E$, $A \to D$, $B \to F$, so $\triangle ABC \cong \triangle DFE$.
:::

::: solution exr:cgr-included
(a) $\angle HGI$, the angle at $G$. (b) $HI$. (c) The sides $HI$ and $IG$ meet at $I$. The angles at $G$ and at $H$ are not included.
:::

::: solution exr:cgr-letter-error
(a) The data match $A \to E$, $B \to F$ and $C \to D$, not $A \to D$, $B \to E$ and $C \to F$.

(b) $\triangle ABC \cong \triangle EFD$.

(c) No. The data give $\angle A = \angle E$. They say nothing about $\angle A$ and $\angle D$.
:::

::: solution exr:cgr-base-angle-values
(a) $\angle C = 52^\circ$ and $\angle A = 180^\circ - 104^\circ = 76^\circ$.

(b) $\angle B + \angle C = 140^\circ$ and $\angle B = \angle C$, so each is $70^\circ$.

(c) $\angle A = \angle B = \angle C$, so each is $60^\circ$.
:::

::: solution exr:cgr-perp-midpoint
The matching is $A \to B$, $M \to M$, $P \to P$.

| Statement | Reason |
| --- | --- |
| 1. $AM = BM$ | $M$ is the midpoint of $AB$ |
| 2. $\angle AMP = \angle BMP = 90^\circ$ | $PM$ is perpendicular to $AB$ |
| 3. $MP = MP$ | the same segment |
| 4. $\triangle AMP \cong \triangle BMP$ | SAS, with 1, 2 and 3 |
| 5. $PA = PB$ | corresponding parts of 4 |
:::

::: solution exr:cgr-bisect-other
Compare $\triangle AMD$ with $\triangle BMC$, with $A \to B$, $M \to M$, $D \to C$. We have $AM = BM$ and $DM = CM$, because $M$ is the midpoint of both segments. The angles $\angle AMD$ and $\angle BMC$ are vertically opposite angles, so they are equal by @thm:prf-vertical-angles. By SAS, $\triangle AMD \cong \triangle BMC$. So $AD = BC$ and $\angle MAD = \angle MBC$.
:::

::: solution exr:cgr-quad-diagonal
(a) The matching is $A \to C$, $B \to D$, $C \to A$. Then $AB = CD$ and $BC = DA$ are given, and $CA = AC$ is the same segment. By SSS, $\triangle ABC \cong \triangle CDA$.

(b) The angle $\angle ABC$ corresponds to $\angle CDA$, so they are equal.

(c) $\angle BAC$ corresponds to $\angle DCA$, and $\angle BCA$ corresponds to $\angle DAC$.
:::

::: solution exr:cgr-bisector-points
Compare $\triangle ABP$ with $\triangle ACP$, with $A \to A$, $B \to C$, $P \to P$. We have $AB = AC$, $\angle BAP = \angle CAP$ because $AP$ bisects the angle, and $AP = AP$. By SAS, $\triangle ABP \cong \triangle ACP$, so $PB = PC$ and $\angle ABP = \angle ACP$.
:::

::: solution exr:cgr-medians-isosceles
First proof. $AM = \tfrac{1}{2}AB = \tfrac{1}{2}AC = AN$. In $\triangle ABN$ and $\triangle ACM$, with $A \to A$, $B \to C$, $N \to M$: $AB = AC$, the angle at $A$ is the same angle in both, and $AN = AM$. By SAS the triangles are congruent, so $BN = CM$.

Second proof. $MB = \tfrac{1}{2}AB = \tfrac{1}{2}AC = NC$. The angles $\angle MBC$ and $\angle NCB$ are the base angles $\angle B$ and $\angle C$, so they are equal by @thm:cgr-base-angles. With $BC = CB$, SAS gives $\triangle MBC \cong \triangle NCB$, with $M \to N$, $B \to C$, $C \to B$. So $MC = NB$.
:::

::: solution exr:cgr-base-points
Compare $\triangle ABD$ with $\triangle ACE$, with $A \to A$, $B \to C$, $D \to E$. We have $AB = AC$ and $BD = CE$. The point $D$ is on the ray $BC$ and $E$ is on the ray $CB$, so $\angle ABD = \angle ABC$ and $\angle ACE = \angle ACB$. These are equal by @thm:cgr-base-angles. By SAS, $\triangle ABD \cong \triangle ACE$, so $AD = AE$.
:::

::: solution exr:cgr-overlap-columns
(a) The matching is $A \to A$, $B \to C$, $E \to D$.

| Statement | Reason |
| --- | --- |
| 1. $AB = AC$ | given |
| 2. $\angle BAE = \angle CAD$ | the same angle: $E$ is on the ray $AC$ and $D$ on the ray $AB$ |
| 3. $AE = AD$ | given |
| 4. $\triangle ABE \cong \triangle ACD$ | SAS, with 1, 2 and 3 |
| 5. $BE = CD$ | corresponding parts of 4 |

(b) $D$ is between $A$ and $B$, and $E$ is between $A$ and $C$, so by the ruler axiom $DB = AB - AD = AC - AE = EC$. In $\triangle DBC$ and $\triangle ECB$, with $D \to E$, $B \to C$, $C \to B$: $DB = EC$, $\angle DBC = \angle ECB$ by @thm:cgr-base-angles, and $BC = CB$. By SAS the triangles are congruent, so $\angle BDC = \angle CEB$.
:::

::: solution exr:cgr-circular
In this chapter the proof of SSS (@thm:cgr-sss) uses @thm:cgr-base-angles in each case. So a proof of the base angles theorem by SSS assumes what it must prove: it is circular. The student's argument is a correct proof in a book where SSS is proved in another way, or taken as an axiom.
:::

::: solution exr:cgr-pond
Compare $\triangle ACB$ with $\triangle DCE$, with $A \to D$, $C \to C$, $B \to E$. We have $CA = CD$ and $CB = CE$. The ray $CD$ is opposite to the ray $CA$, and the ray $CE$ is opposite to the ray $CB$, so $\angle ACB$ and $\angle DCE$ are vertically opposite angles, equal by @thm:prf-vertical-angles. By SAS the triangles are congruent, so $AB = DE = 46$ m.
:::

::: solution exr:cgr-ssa-draw
(a) Draw the arm of the angle at $A$, and draw a circle of radius 6 cm about $B$. It meets the arm in two points, so there are two triangles. They have $AC \approx 9.2$ cm and $AC \approx 3.0$ cm.

(b) Only one triangle, with $AC \approx 13.5$ cm. The circle of radius 9 cm meets the line of the arm twice, but the second point lies on the opposite ray, on the other side of $A$. There the angle at $A$ is $140^\circ$, not $40^\circ$.

(c) No triangle. The distance from $B$ to the line of the arm is about 5.1 cm, which is more than 4 cm, so the circle of radius 4 cm does not reach the arm.
:::

::: solution exr:cgr-bisect-construction
$AB = AC$, since $B$ and $C$ are on one circle about $A$. $BD = CD$, since the two circles have the same radius. $AD = AD$. By SSS, $\triangle ABD \cong \triangle ACD$, with $A \to A$, $B \to C$, $D \to D$. So $\angle BAD = \angle CAD$. As $D$ is inside the angle, the ray $AD$ bisects $\angle BAC$.
:::

::: hint exr:cgr-pentagon
Compare the triangles $ABC$, $BCD$, $CDE$, $DEA$ and $EAB$. Each has two sides of the pentagon and the angle between them.
:::

::: solution exr:cgr-pentagon
(a) In $\triangle ABC$ and $\triangle BCD$, with $A \to B$, $B \to C$, $C \to D$: $AB = BC$, $\angle ABC = \angle BCD$ and $BC = CD$. By SAS they are congruent, so $AC = BD$. In the same way $BD = CE$, $CE = DA$ and $DA = EB$. These are the five diagonals.

(b) The triangle $ABC$ has $BA = BC$, so $\angle BAC = \angle BCA$ by @thm:cgr-base-angles. The triangle $ACD$ has $AC = AD$ by (a), so it is isosceles with the apex $A$.
:::

::: hint exr:cgr-equilateral-outward
Compare $\triangle ABQ$ with $\triangle APC$. Each angle of an equilateral triangle is $60^\circ$, by @cor:cgr-equilateral and the angle sum. Show that $\angle BAQ = \angle PAC = \angle BAC + 60^\circ$.
:::

::: solution exr:cgr-equilateral-outward
The point $Q$ lies on the other side of the line $AC$ from $B$, and $\angle BAC + 60^\circ < 180^\circ$. So by the protractor axiom $C$ is inside the angle $\angle BAQ$, and $\angle BAQ = \angle BAC + \angle CAQ = \angle BAC + 60^\circ$. In the same way $\angle PAC = \angle PAB + \angle BAC = 60^\circ + \angle BAC$. So $\angle BAQ = \angle PAC$. Also $AB = AP$ and $AQ = AC$, as sides of the equilateral triangles. By SAS, with $A \to A$, $B \to P$, $Q \to C$, we get $\triangle ABQ \cong \triangle APC$. So $BQ = PC$.
:::

::: hint exr:cgr-two-isosceles
First use SSS to show that $AD$ bisects $\angle BAC$. Then let $M$ be the point where the segment $AD$ crosses the line $BC$, and compare $\triangle ABM$ with $\triangle ACM$.
:::

::: solution exr:cgr-two-isosceles
In $\triangle ABD$ and $\triangle ACD$ we have $AB = AC$, $DB = DC$ and $AD = AD$. By SSS, $\triangle ABD \cong \triangle ACD$, so $\angle BAD = \angle CAD$.

The points $A$ and $D$ lie on opposite sides of the line $BC$, so the segment $AD$ crosses this line at a point $M$, by @def:prf-axiom-plane. The line $AD$ does not pass through $B$ or $C$, so $M$ is neither of them. $M$ is on the ray $AD$, so $\angle BAM = \angle CAM$. With $AB = AC$ and $AM = AM$, SAS gives $\triangle ABM \cong \triangle ACM$. So $BM = CM$ and $\angle AMB = \angle AMC$.

$M$ is on the line $BC$ with $BM = CM$ and $B \ne C$. By the ruler axiom, the number of $M$ is halfway between the numbers of $B$ and $C$, so $M$ is the midpoint of $BC$. Then $\angle AMB$ and $\angle AMC$ form a linear pair, so they add to $180^\circ$. They are equal, so each is $90^\circ$.
:::

::: hint exr:cgr-hilbert
Use the axiom twice, once with the letters $B$ and $C$ swapped. For the third side, take the point $G$ on the ray $EF$ with $EG = BC$, and copy the proof of ASA.
:::

::: solution exr:cgr-hilbert
Let $AB = DE$, $AC = DF$ and $\angle A = \angle D$. The axiom gives $\angle B = \angle E$. Applied to the triangles $ACB$ and $DFE$, with $AC = DF$, $AB = DE$ and $\angle A = \angle D$, it gives $\angle C = \angle F$.

It remains to prove $BC = EF$. By the ruler axiom, the ray $EF$ has a point $G$ with $EG = BC$. Apply the axiom to the triangles $BAC$ and $EDG$: $BA = ED$, $BC = EG$, and $\angle ABC = \angle DEF = \angle DEG$, because $G$ is on the ray $EF$. So $\angle BAC = \angle EDG$. Then $\angle EDG = \angle EDF$. The points $G$ and $F$ lie on one ray from $E$, so they lie on the same side of the line $DE$, by @lem:prf-ray-one-side. By the protractor axiom, the rays $DG$ and $DF$ are the same ray. So $G$ lies on the lines $DF$ and $EF$, which meet only at $F$, by @thm:prf-lines-meet-once. So $G = F$, and $EF = EG = BC$. All six parts are equal.
:::

::: hint exr:cgr-quadrilateral-test
(b) Find each length with the distance formula. (c) Ask on which side of the line $AC$ the point $D$ can lie.
:::

::: solution exr:cgr-quadrilateral-test
(a) A square with sides of 1 cm, and a rhombus with sides of 1 cm and an angle of $60^\circ$.

(b) $AB = \sqrt{5}$ and $BC = \sqrt{13}$ in both. $CD = CD' = \sqrt{4.25}$ and $DA = D'A = \sqrt{4.25}$, and $AC = 4$. But $BD = \sqrt{1 + 6.25} = \sqrt{7.25} \approx 2.69$ and $BD' = \sqrt{1 + 2.25} = \sqrt{3.25} \approx 1.80$. The first quadrilateral is convex, and the second is a dart.

(c) By SSS the triangle $ABC$ is decided by $AB$, $BC$ and $CA$, and the triangle $ACD$ by $AC$, $CD$ and $DA$. But the two triangles can be joined along $AC$ in two ways: $D$ on the other side of the line $AC$ from $B$, or on the same side. The two ways give $D$ and its mirror image $D'$.
:::
