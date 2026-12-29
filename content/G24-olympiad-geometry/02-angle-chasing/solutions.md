---
title: Solutions
---

## Answers to the checks

::: answer chk:cyq-altitudes
1. Four circles pass through $E$: the circles with the diameters $BC$, $AB$, $AH$ and $CH$. The point $E$ is a foot on $CA$, so the two circles on the diameters $CA$ and $BH$ do not contain it.
2. Both angles are $130^\circ$. In an acute triangle $\angle BHC = 180^\circ - \angle A$ (@ex:dan-bhc, @ex:dan-orthocentre), and the reflection in $BC$ keeps ordinary angles, so $\angle BH_aC = \angle BHC$. This agrees with @thm:cyq-reflect-orthocentre: $H_a$ is a point of $\Gamma$ on the other side of $BC$ from $A$, and there the chord $BC$ is seen at $180^\circ - 50^\circ$.
3. In one place. The reflection fixes the points of $BC$ and no other points, so $H$ off $BC$ gives $H'$ off $BC$. The last step needs this, because @thm:dan-concyclic with the chord $BC$ needs both points $H'$ and $A$ off the line $BC$. The angle $\measuredangle BHC$ needs only $H \ne B$ and $H \ne C$.
4. $\angle AFE = 70^\circ$. The triangle is acute, so $F$ is between $A$ and $B$ and $E$ is between $A$ and $C$. Then $BCEF$ is a convex quadrilateral on one circle, so $\angle BFE = 180^\circ - \angle C$ by @thm:cir-cyclic, and $\angle AFE = 180^\circ - \angle BFE = \angle C = 70^\circ$. In the language of (1): $\measuredangle AFE \equiv \measuredangle BCA$, and the triangles $AFE$ and $BCA$ run in the same sense, so the ordinary angles are equal. The fact of position is that $F$ lies on the ray $AB$ and $E$ on the ray $AC$.
:::

::: answer chk:cyq-antiparallel
1. Yes to both, and $\angle AQP = 50^\circ$. The angle at $A$ is $70^\circ$. As $P$ and $Q$ are inner points of the sides, $\angle BPQ = 180^\circ - 60^\circ = 120^\circ$, and $\angle BPQ + \angle QCB = 180^\circ$. The quadrilateral $BPQC$ is convex, so it is cyclic by @thm:cir-cyclic-converse, and $PQ$ is antiparallel by @prop:cyq-antiparallel (c). The angle sum in $APQ$ gives $\angle AQP = 180^\circ - 70^\circ - 60^\circ = 50^\circ = \angle B$.
2. Exactly when $\lvert AB \rvert = \lvert AC \rvert$. By @prop:cyq-antiparallel (b), the tangent is parallel to $BC$ exactly when $BC$ is antiparallel to itself, that is, $\measuredangle(AB, BC) \equiv \measuredangle(BC, CA)$. This says $\measuredangle ABC \equiv \measuredangle BCA$, and @prop:dan-isosceles turns it into $\lvert AB \rvert = \lvert AC \rvert$.
3. $20^\circ$. Here $\angle A = 60^\circ$, and $D$ is between $B$ and $C$, so $\angle BAD = 90^\circ - 50^\circ = 40^\circ$. By @prop:cyq-circumradius-altitude, $\angle BAO = \angle DAC = 90^\circ - 70^\circ = 20^\circ$. So the angle between $AO$ and $AD$ is $40^\circ - 20^\circ = 20^\circ$, which is $\lvert \angle B - \angle C \rvert$.
:::

::: answer chk:cyq-arc-midpoint
1. $\angle BIC = 90^\circ + 40^\circ = 130^\circ$. The point $L$ is on $\Gamma$, on the other side of $BC$ from $A$, so $ABLC$ is a convex cyclic quadrilateral and $\angle BLC = 180^\circ - 80^\circ = 100^\circ$ by @thm:cir-cyclic.
2. From $\cos A = 1 - 2\sin^2(A/2)$ we get $\sin^2(A/2) = 16/65$, so $\sin(A/2) = 4/\sqrt{65}$. The angle $\angle BAL$ is $A/2$, and the law of sines in the triangle $ABL$, whose circumcircle is $\Gamma$, gives $\lvert LB \rvert = 2R\sin(A/2) = \tfrac{65}{4} \cdot \tfrac{4}{\sqrt{65}} = \sqrt{65}$. The incircle touches $AB$ at a point $T$ with $\lvert IT \rvert = r$ and $\angle TAI = A/2$, so $\lvert AI \rvert = r/\sin(A/2) = \sqrt{65}$. So $\lvert AI \rvert = \lvert IL \rvert$, and $I$ is the midpoint of $AL$ in this triangle. In coordinates with $B = (0, 0)$ and $C = (14, 0)$ one finds $A = (5, 12)$, $I = (6, 4)$ and $L = (7, -4)$, and indeed $I = \tfrac12(A + L)$.
3. In three places. The angle splits $\angle PBA + \angle PBC = \angle B$ and $\angle PCA + \angle PCB = \angle C$ need $P$ in the interior of the angles at $B$ and $C$. The step from $\angle BPC = \angle BIC$ to directed angles needs $P$ and $I$ on the same side of $BC$.
:::

::: answer chk:cyq-miquel
1. The orthocentre $H$. By @prop:cyq-six-circles the circles $AFHE$, $BDHF$ and $CEHD$ exist, and they are the circles $AEF$, $BFD$ and $CDE$.
2. The circumcentre $O$. The point $O$ is on the perpendicular bisector of $AB$ (@thm:iso-perp-bisector), which passes through $F$, so $OF \perp AB$ when $O \ne F$. Also $OE \perp CA$ when $O \ne E$. If $O \ne E, F$, then $\angle AFO = \angle AEO = 90^\circ$, and @cor:cir-semicircle (b) puts $F$ and $E$ on the circle with the diameter $AO$; this circle is $AEF$. If $O = F$ or $O = E$, then $O$ is on the circle $AEF$ at once. The same holds at $B$ and $C$.
3. If, for example, $B$ were on the line $CD$, then the lines $AB$, $BC$, $CD$ would all pass through $B$, and the four lines would not form a complete quadrilateral. Then @thm:cyq-miquel does not apply.
:::

::: answer chk:cyq-method
1. The step $\measuredangle FRA \equiv \measuredangle FEA$ needs four different points $R$, $A$, $E$, $F$ of one circle; this is why we showed that $R$ is not $A$, $E$ or $F$. The last step needs $F \ne K$ and the points $B$ and $R$ off the line $FK$; the case $R = K$ was settled first.
2. With a fourth point: find a chord $XY$ of $\omega$ and a point $Z$ of $\omega$, and prove $\measuredangle XPY \equiv \measuredangle XZY$ with @thm:dan-concyclic. With a phantom point: let $P'$ be the second point of a line through $P$ on $\omega$, and prove $P' = P$, for example because both points lie on two different lines.
:::

::: answer chk:cyq-olympiad
1. In two places. The pentagon lies on one side of the line $AB$, so the segment $CT$ does not meet this line, and $T$ is between $C$ and $Q$. And $T$ and the remaining vertices lie on one side of each side line, which gave the senses of the triangles $TBC$ and $TDE$.
2. The similar triangles $TBQ$ and $TES$ give $\lvert TQ \rvert / \lvert TS \rvert = \lvert TB \rvert / \lvert TE \rvert$. Use $\lvert TB \rvert = \lvert TD \rvert$ and $\lvert TE \rvert = \lvert TC \rvert$, and multiply out.
3. The point $T$. The rotation about $T$ that maps $B$ to $D$ maps the triangle $TBC$ to a triangle $TDC'$ that is congruent to $TBC$ and runs in the same sense. The proof showed that $TDE$ has these two properties too, so $C' = E$. Any centre of such a rotation lies on the perpendicular bisectors of $BD$ and $CE$, and $T$ lies on both.
:::

## Solutions to the exercises

::: solution exr:cyq-orthic-angles
The circle with the diameter $CA$ passes through $F$ and $D$ (@prop:cyq-six-circles). The triangle is acute, so $F$ and $D$ are inside the sides $AB$ and $BC$ (@lem:dan-foot), and $AFDC$ is a convex cyclic quadrilateral. By @thm:cir-cyclic, $\angle BDF = 180^\circ - \angle FDC = \angle A$. Also the circle with the diameter $AB$ gives $\angle CDE = \angle A$. So $\angle EDF = 180^\circ - 2\angle A = 100^\circ$, and likewise $\angle DEF = 180^\circ - 2\angle B = 50^\circ$ and $\angle EFD = 180^\circ - 2\angle C = 30^\circ$. The quadrilateral $AFHE$ has right angles at $E$ and $F$, so $\angle FHE = 180^\circ - \angle A$, and $\angle BHC = \angle FHE = 140^\circ$ as vertical angles.
:::

::: solution exr:cyq-antiparallel-numbers
The angle at $A$ is $180^\circ - 70^\circ - 40^\circ = 70^\circ$. The line $PQ$ is antiparallel to $BC$ by @prop:cyq-antiparallel (c), so in ordinary angles $\angle APQ = \angle C = 40^\circ$ and $\angle AQP = \angle B = 70^\circ$. By @prop:cyq-circumradius-altitude (b), $PQ \perp AO$, so the angle is $90^\circ$. The angles at $A$ and $Q$ are both $70^\circ$, so the triangle $APQ$ is isosceles with $\lvert PQ \rvert = \lvert AP \rvert$.
:::

::: solution exr:cyq-touch-points
By @thm:cir-tangent-radius, $IE \perp CA$ and $IF \perp AB$. So $\angle AEI = \angle AFI = 90^\circ$, and by @cor:cir-semicircle (b) the points $E$ and $F$ lie on the circle with the diameter $AI$. This circle passes through $A$, $E$, $F$, which are not collinear, so it is the circle $AEF$ (@prop:cir-three-points). It contains $I$, and its radius is $\tfrac12 \lvert AI \rvert$. In the same way the other two circles pass through $I$, with the radii $\tfrac12 \lvert BI \rvert$ and $\tfrac12 \lvert CI \rvert$. So $I$ is the common point of @thm:cyq-miquel-triangle for $D$, $E$, $F$.
:::

::: solution exr:cyq-no-other-circle
The seven points are different (@prop:cyq-six-circles). Six lines hold three of them each: $B$, $D$, $C$; $C$, $E$, $A$; $A$, $F$, $B$; $A$, $H$, $D$; $B$, $H$, $E$; and $C$, $H$, $F$. A line meets a circle at most twice (@cor:cir-line-twice), so a group that contains one of these triples is not on a circle. Each triple lies in $4$ groups. No group contains two triples, because two triples on different lines share at most one point. So $24$ of the $35$ groups drop out. Six of the other $11$ are the groups of @prop:cyq-six-circles. The remaining five are $D, E, F, A$ and $D, E, F, H$ and $D, E, F, B$ and $D, E, F, C$ and $A, B, C, H$.

The only circle through $A$, $E$, $F$ is the circle with the diameter $AH$, and it contains $H$. If $D$ were on it, it would contain the three points $A$, $H$, $D$ of one line. The circle through $E$, $F$, $H$ is the same circle, so $D, E, F, H$ fail too. In the same way the circle $BFD$ contains $H$, so it does not contain the point $E$ of the line $BH$. The circle $CDE$ contains $H$, so it does not contain the point $F$ of the line $CH$.

Last, suppose that $A$, $B$, $C$, $H$ lie on one circle. The point $H$ is not on the line $BC$, since otherwise it is on $BC$ and on $AD$, so $H = D$. By @thm:dan-concyclic, $\measuredangle BHC \equiv \measuredangle BAC$, and by @ex:dan-orthocentre, $\measuredangle BHC \equiv \measuredangle CAB \equiv -\measuredangle BAC$. So $2\measuredangle BAC \equiv 0$, and $\measuredangle BAC$ is $\equiv 0$ or $\equiv 90^\circ$. The first makes $A$, $B$, $C$ collinear, and the second is a right angle at $A$. Both are excluded.
:::

::: solution exr:cyq-area-orthic
The feet are inside the sides (@lem:dan-foot). By @lem:ctr-crossbar the ray $AO$ crosses $BC$ between $B$ and $C$, so $B$ and $C$, and hence $F$ and $E$, are on opposite sides of the line $AO$. By @prop:cyq-circumradius-altitude (b), $EF \perp AO$, so $EF$ meets $AO$ at a point $X$ between $E$ and $F$. The triangles $AOF$ and $AOE$ have the base $AO$ and the heights $\lvert FX \rvert$ and $\lvert XE \rvert$, so together they have the area $\tfrac12 R \lvert EF \rvert$. Cut the triangles $OAB$, $OBC$, $OCA$ at $F$, $D$, $E$; this gives six small triangles that fill $ABC$, because $O$ is inside. Group them in pairs at $A$, $B$ and $C$, and add.
:::

::: solution exr:cyq-arc-tangent
*(a)* By @thm:cyq-arc-midpoint, $L$ lies on the perpendicular bisector of $BC$, and so does $O$. As $L \ne O$, the line $OL$ is perpendicular to $BC$. The tangent at $L$ is perpendicular to $OL$ (@thm:cir-tangent-radius), so it is parallel to $BC$.

*(b)* The point $K$ is between $A$ and $L$, because $A$ and $L$ are on opposite sides of $BC$. The diagonals $AL$ and $BC$ of $ABLC$ cross at $K$, so $A$ and $B$ lie on the same side of the line $LC$, and @cor:cir-same-arc gives $\angle LBK = \angle LBC = \angle LAC = \tfrac12 \angle A = \angle LAB$. The triangles $LBK$ and $LAB$ also have the same angle at $L$, so they are similar by @thm:smr-aa. Hence $\lvert LB \rvert / \lvert LA \rvert = \lvert LK \rvert / \lvert LB \rvert$.
:::

::: solution exr:cyq-pivot
A common point of the three circles is not a vertex. For example, $A$ is not on the circle $BFD$, because this circle would then contain the three points $A$, $F$, $B$ of one line (@cor:cir-line-twice). So $M$, $A$, $E$, $F$ are four different points of the circle $AEF$, and no three of them are collinear. With the chord $MA$, @thm:dan-concyclic gives $\measuredangle MFA \equiv \measuredangle MEA$. As $F$ is on $AB$ and $E$ is on $CA$, this says $\measuredangle(MF, AB) \equiv \measuredangle(ME, CA)$. The circle $CDE$ with the chord $MC$ gives $\measuredangle MDC \equiv \measuredangle MEC$, that is, $\measuredangle(MD, BC) \equiv \measuredangle(ME, CA)$. If $MF \perp AB$, the common value is $90^\circ$, so $MD \perp BC$ and $ME \perp CA$.
:::

::: solution exr:cyq-outer-bisectors
Let $J'$ be the mirror image of $I$ in $L$. By @thm:cyq-arc-midpoint, $\lvert LB \rvert = \lvert LI \rvert = \lvert LC \rvert$, so $B$, $C$, $I$, $J'$ lie on the circle with the centre $L$ and the diameter $IJ'$. The point $J'$ is not $B$, since otherwise $\angle ICB = 90^\circ$, while this angle is $\tfrac12 \angle C$. So @cor:cir-semicircle (a) gives $BJ' \perp BI$, and $BJ'$ is the outer bisector at $B$. In the same way $CJ'$ is the outer bisector at $C$. The outer bisector at $B$ does not pass through $C$, since $\angle IBC = \tfrac12 \angle B$ is not $90^\circ$. So the two outer bisectors are different lines through $J'$, and $J = J'$. Thus $J$ is on the line $AI$, and $L$ is the midpoint of $IJ$.
:::

::: solution exr:cyq-pedal-line
The point $P$ is on no side line, so $P \ne X, Y, Z$. If two of the feet coincide, the claim holds. Otherwise we show $\measuredangle(YX, YP) \equiv \measuredangle(CB, CP)$. If $X$ and $Y$ differ from $C$, then $X$ and $Y$ lie on the circle with the diameter $PC$ (@cor:cir-semicircle), and this is @thm:dan-concyclic. If $Y = C$, then the line $YX$ is $CB$. If $X = C$, both sides are $90^\circ$. In the same way $\measuredangle(YZ, YP) \equiv \measuredangle(AB, AP)$. By @thm:dan-concyclic in $\Gamma$, $\measuredangle BCP \equiv \measuredangle BAP$. So $\measuredangle(YX, YP) \equiv \measuredangle(YZ, YP)$, and $X$, $Y$, $Z$ are collinear by @cor:dan-collinear.
:::

::: solution exr:cyq-doubled-orthic
*(a)* The line $HD$ is perpendicular to $BC$ and meets it at $D$, so $D$ is the midpoint of $HH_a$, and $H_a - H = 2(D - H)$. The same holds for $E$ and $F$. So $H_b - H_c = 2(E - F)$, and $H_bH_c \parallel EF$.

*(b)* The map $X \mapsto H + 2(X - H)$ keeps angles and maps each line through $H$ onto itself. It maps $DEF$ onto $H_aH_bH_c$. By @thm:cyq-orthic-incentre (a), the lines $HD$, $HE$, $HF$ halve the angles of $DEF$, so the same lines halve the angles of $H_aH_bH_c$, and $H$ is its incentre. The circumcircle of $H_aH_bH_c$ is $\Gamma$ (@thm:cyq-reflect-orthocentre). The bisector at $H_a$ is the line $AD$, and it meets $\Gamma$ again at $A$. By @thm:cyq-arc-midpoint, $A$ is the midpoint of the arc $H_bH_c$ without $H_a$.
:::

::: solution exr:cyq-brahmagupta
The point $X$ is not on $AD$, and $M \ne A$: otherwise $AC \perp BC$ and $AC \perp BD$, so $C$ would be on $BD$. The lines $XA$ and $XC$ are equal, and so are $XM$ and the perpendicular to $BC$. So
$$ \measuredangle AXM \equiv \measuredangle(AC, BC) + 90^\circ . $$
By @thm:dan-concyclic and $BD \perp AC$, $\measuredangle MAX = \measuredangle DAC \equiv \measuredangle DBC \equiv 90^\circ + \measuredangle(AC, BC)$. So $\measuredangle MAX \equiv \measuredangle AXM$, and $\lvert MA \rvert = \lvert MX \rvert$ by @prop:dan-isosceles. Exchange $A$ with $D$ and $B$ with $C$: the same steps give $\lvert MD \rvert = \lvert MX \rvert$. So $M$ is the point of the line $AD$ equally far from $A$ and $D$, the midpoint.
:::

::: hint exr:cyq-four-centres
Let $O_1$ and $O_3$ be the centres of two of the circles, with the common chord $MP$. The line $O_1O_3$ is the perpendicular bisector of $MP$. With the tangent at $M$ and @prop:dan-tangent, show that $\measuredangle(O_1M, O_1O_3) \equiv \measuredangle MXP$ for every other point $X$ of the first circle. Use this to prove that $M$ and the centres of any three of the four circles lie on a circle. Two such circles share $M$ and two centres.
:::

::: hint exr:cyq-quad-bisectors
Let $A$, $B$, $C$, $D$ run counterclockwise, and let $a$, $b$, $c$, $d$ be the bisectors. Then $\measuredangle(AB, a) \equiv \tfrac12\angle A$ and $\measuredangle(b, AB) \equiv \tfrac12\angle B$, so $\measuredangle SPQ = \measuredangle(a, b) \equiv -\tfrac12(\angle A + \angle B)$. Also $\measuredangle SRQ = \measuredangle(d, c) \equiv \tfrac12(\angle C + \angle D)$. The angles of $ABCD$ add up to $360^\circ$. Finish with @thm:dan-concyclic.
:::

::: solution exr:cyq-imo2014
The triangles $BPA$ and $BAC$ have the angle at $B$ in common and $\angle BAP = \angle BCA$, so they are similar (@thm:smr-aa). Also $AQC$ and $BAC$ are similar. So $\angle BPA = \angle AQC = \angle A$, and $\lvert BP \rvert / \lvert PA \rvert = \lvert AB \rvert / \lvert AC \rvert = \lvert AQ \rvert / \lvert QC \rvert$. With $\lvert PM \rvert = \lvert PA \rvert$ and $\lvert QN \rvert = \lvert QA \rvert$ this gives $\lvert BP \rvert / \lvert PM \rvert = \lvert NQ \rvert / \lvert QC \rvert$. Also $\angle BPM = 180^\circ - \angle A = \angle NQC$. By @thm:smr-sas, $BPM$ and $NQC$ are similar, so $\angle MBC = \angle MBP = \angle CNQ$.

The points $M$ and $N$ are on the side of $BC$ away from $A$. In the triangle $NQC$, $\angle CNQ + \angle NCQ = 180^\circ - \angle NQC = \angle A$. So $\angle MBC + \angle NCB = \angle A < 180^\circ$, the rays $BM$ and $CN$ meet at a point $S$ on that side, and $\angle BSC = 180^\circ - \angle A$. The triples $B$, $S$, $C$ and $B$, $A$, $C$ run in opposite senses (@lem:dan-orientation), so by @prop:dan-signed $\measuredangle BSC \equiv \measuredangle BAC$. By @thm:dan-concyclic, $S$ is on the circumcircle.
:::

::: hint exr:cyq-imo2018
Let the line $FD$ meet $\Gamma$ again at $X$. As $\lvert FB \rvert = \lvert FD \rvert$, @prop:dan-isosceles and @thm:dan-concyclic give $\measuredangle AXD \equiv \measuredangle XDA$, so $\lvert AX \rvert = \lvert AD \rvert$. In the same way the line $GE$ meets $\Gamma$ again at $Y$ with $\lvert AY \rvert = \lvert AE \rvert$. So $X$, $Y$, $D$, $E$ lie on the circle with the centre $A$ and the radius $\lvert AD \rvert$. Apply @thm:dan-reim to this circle and $\Gamma$.
:::

::: hint exr:cyq-imo2024
Let $A'$ be the mirror image of $A$ in $I$. The reflection in $I$ maps the line $AC$ to the other tangent of $\omega$ parallel to $AC$, so $A'$ is on the line through $X$. Thus $XA' \parallel AC$, and $\measuredangle(XA', XB) \equiv \measuredangle ACB \equiv \measuredangle APB$, so $B$, $X$, $A'$, $P$ lie on a circle. So do $C$, $Y$, $A'$, $P$. As $IK$ and $IL$ join midpoints in the triangles $AA'C$ and $AA'B$, they are parallel to $A'C$ and $A'B$, so $\angle KIL = \angle CA'B$. Finish with the angle sum of $A'BC$, and use $\lvert AB \rvert < \lvert AC \rvert < \lvert BC \rvert$ to fix the positions of $X$, $Y$ and $A'$.
:::
