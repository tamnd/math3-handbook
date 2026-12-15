---
title: Solutions
---

## Check yourself

::: answer chk:pll-exterior
1. Each remote interior angle is less than $70^\circ$, by @thm:pll-exterior-inequality. The interior angle at the same vertex forms a linear pair with the exterior angle, so it is $180^\circ - 70^\circ = 110^\circ$.
2. No. The two angles add up to $185^\circ$, and by @cor:pll-two-angles any two angles of a triangle add up to less than $180^\circ$.
3. The triangle $CEM$, with the matching $A \leftrightarrow C$, $B \leftrightarrow E$, $M \leftrightarrow M$.
:::

::: answer chk:pll-alternate
1. Yes. Equal corresponding angles give parallel lines, by @cor:pll-corresponding-parallel.
2. The alternate partner of $\angle QPR$ at $Q$ lies on the other side of $t$ from $R$. To name it as an angle, we need a point of $m$ on that side, and $S$ is such a point. With $Q$ between $R$ and $S$, the ray $QS$ extends the side $RQ$, so $\angle SQP$ is an exterior angle of the triangle $PQR$.
3. The point $Q$ is on the other side of $\ell$ from $P$, by the construction. By @def:prf-axiom-plane, the segment joining two points on opposite sides of a line meets the line.
:::

::: answer chk:pll-postulate
1. Through a point not on a line there is at most one line parallel to the given line. @cor:pll-parallel-exists says that there is at least one, and it needs only Axioms 1 to 5. So there is exactly one.
2. If the $73^\circ$ angle lies between $\ell$ and $m$, the co-interior angle at $m$ on the same side is $180^\circ - 73^\circ = 107^\circ$, by @thm:pll-parallel-alternate.
3. They meet, because $85^\circ + 92^\circ = 177^\circ < 180^\circ$. By @thm:pll-euclid-fifth they meet on the side of the transversal where these two angles are.
:::

::: answer chk:pll-angle-sum
1. The third angle is $180^\circ - 38^\circ - 57^\circ = 85^\circ$. The exterior angles are $180^\circ$ minus each angle: $142^\circ$, $123^\circ$ and $95^\circ$.
2. $90^\circ - 24^\circ = 66^\circ$, by @cor:pll-angle-facts (a).
3. Steps 2 and 3, which use @thm:pll-parallel-alternate. Step 1 uses @cor:pll-parallel-exists, and step 4 uses the protractor axiom, so they do not need Axiom 6.
4. No. First reason: the two base angles are equal, so both would be $90^\circ$, and @cor:pll-one-obtuse forbids two such angles. Second reason: by the angle sum the third angle would be $180^\circ - 90^\circ - 90^\circ = 0^\circ$, and an angle of a triangle is more than $0^\circ$. The first reason does not need Axiom 6.
:::

::: answer chk:pll-polygons
1. The angle sum is $6 \cdot 180^\circ = 1080^\circ$, and each angle of a regular octagon is $1080^\circ / 8 = 135^\circ$.
2. The exterior angles of a regular polygon with $n$ sides are each $360^\circ / n$. For $25^\circ$ we would need $n = 360/25 = 14.4$, which is not a whole number, so no. For $24^\circ$, $n = 15$, so yes.
3. We use it to know that each diagonal $A_1 A_k$ lies inside the angle of the polygon at $A_1$ and inside the angle at $A_k$. Then the angles of the triangles add up exactly to the angles of the polygon, by angle addition.
:::

::: answer chk:pll-aas
1. Yes, by AAS. The side $AB$ is opposite the angle $C$, and $DE$ is opposite the matching angle $F$. The matching is $A \leftrightarrow D$, $B \leftrightarrow E$, $C \leftrightarrow F$.
2. No. The distance from $B$ to the line $AC$ is $3.5$, half of $AB$, because the angle at $A$ is $30^\circ$. The radius 5 is more than $3.5$ and less than $AB = 7$. So the circle about $B$ with radius 5 meets the ray from $A$ twice, as in @fig:pll-ssa. There are two triangles, with $AC \approx 9.6$ and $AC \approx 2.5$.
3. An enlargement keeps all the angles and changes the lengths. For example, the equilateral triangles with sides 1 and 2 have the same three angles, $60^\circ$ each, and they are not congruent.
:::

## Exercises

::: solution exr:pll-eight-angles
At the crossing where the $72^\circ$ angle is, the vertically opposite angle is $72^\circ$ (@thm:prf-vertical-angles), and the other two angles are $180^\circ - 72^\circ = 108^\circ$ (linear pairs, @eq:pll-linear-pair). The lines are parallel, so each angle at the other crossing equals its corresponding angle at the first crossing, by @thm:pll-parallel-alternate. So the seven angles are three of $72^\circ$ and four of $108^\circ$.
:::

::: solution exr:pll-exterior-numbers
By @cor:pll-exterior-angle the other remote interior angle is $125^\circ - 50^\circ = 75^\circ$. The angle at the vertex of the exterior angle is $180^\circ - 125^\circ = 55^\circ$. Check: $50^\circ + 75^\circ + 55^\circ = 180^\circ$.
:::

::: solution exr:pll-ratio-angles
Let the angles be $x$, $2x$ and $3x$. Then $6x = 180^\circ$, so $x = 30^\circ$, and the angles are $30^\circ$, $60^\circ$ and $90^\circ$. It is a right triangle.
:::

::: solution exr:pll-polygon-numbers
(a) $(10 - 2) \cdot 180^\circ = 1440^\circ$.

(b) $1440^\circ / 10 = 144^\circ$.

(c) The exterior angles add up to $360^\circ$ by @cor:pll-exterior-sum, so there are $360 / 24 = 15$ sides.
:::

::: solution exr:pll-which-parallel
(a) Yes, because $100^\circ + 80^\circ = 180^\circ$, by @cor:pll-corresponding-parallel.

(b) No, they are not parallel. If they were parallel, the alternate angles would be equal by @thm:pll-parallel-alternate.

(c) Yes, equal corresponding angles give parallel lines, by @cor:pll-corresponding-parallel.
:::

::: solution exr:pll-isosceles-apex
Both base angles are $34^\circ$ by @thm:cgr-base-angles. The angle between the equal sides is $180^\circ - 2 \cdot 34^\circ = 112^\circ$. The exterior angle at that vertex is $180^\circ - 112^\circ = 68^\circ$, which is also $34^\circ + 34^\circ$, as @cor:pll-exterior-angle says.
:::

::: solution exr:pll-zigzag
Let $k$ be the line through $X$ parallel to the line through $U$ (@cor:pll-parallel-exists). By @cor:pll-transitive, $k$ is parallel to the line through $V$ too. Let $Y$ be a point of $k$ on the side of $U$ and $V$, as in the figure. The line $k$ lies between the two parallels, so $U$ and $V$ are on opposite sides of $k$, and the ray $XY$ lies inside the angle $\angle UXV$.

| Statement | Reason |
| --- | --- |
| 1. $\angle UXY = a$ | alternate angles of the transversal $UX$ of two parallels, @thm:pll-parallel-alternate |
| 2. $\angle YXV = b$ | alternate angles of the transversal $VX$, @thm:pll-parallel-alternate |
| 3. $x = \angle UXY + \angle YXV$ | $Y$ is inside $\angle UXV$; angle addition |
| 4. $x = a + b$ | 1, 2 and 3 |
:::

::: solution exr:pll-co-interior-columns
Let the transversal $t$ meet the parallels $\ell$ at $P$ and $m$ at $Q$. Let $\alpha$ be an angle at $P$ between the lines, and $\beta$ its co-interior partner at $Q$. Let $\gamma$ be the other angle at $Q$ between the lines.

| Statement | Reason |
| --- | --- |
| 1. $\ell$ and $m$ are parallel | given |
| 2. $\gamma = \alpha$ | $\alpha$ and $\gamma$ are alternate angles; 1 and @thm:pll-parallel-alternate |
| 3. $\beta + \gamma = 180^\circ$ | $\beta$ and $\gamma$ form a linear pair, @eq:pll-linear-pair |
| 4. $\alpha + \beta = 180^\circ$ | 2 and 3 |
:::

::: solution exr:pll-isosceles-parallel
Let $F$ be a point on the ray opposite to $AB$, so that $\angle CAF$ is the exterior angle at $A$. Let $E$ be the point of $\ell$ on the other side of the line $AC$ from $B$. Then the ray $AE$ lies inside $\angle CAF$.

| Statement | Reason |
| --- | --- |
| 1. $\angle EAC = \angle ACB$ | alternate angles of the transversal $AC$, @thm:pll-parallel-alternate |
| 2. $\angle FAE = \angle ABC$ | corresponding angles of the transversal $BF$, @thm:pll-parallel-alternate |
| 3. $\angle ABC = \angle ACB$ | $AB = AC$ and @thm:cgr-base-angles |
| 4. $\angle FAE = \angle EAC$ | 1, 2 and 3 |

So $\ell$ bisects the exterior angle at $A$.
:::

::: solution exr:pll-median-right
| Statement | Reason |
| --- | --- |
| 1. $MA = MB = MC$ | given, and $M$ is the midpoint of $BC$ |
| 2. $\angle MAB = \angle B$ | 1, triangle $MAB$ and @thm:cgr-base-angles |
| 3. $\angle MAC = \angle C$ | 1, triangle $MAC$ and @thm:cgr-base-angles |
| 4. $\angle BAC = \angle MAB + \angle MAC$ | $M$ is between $B$ and $C$, so it is inside $\angle BAC$; angle addition |
| 5. $\angle BAC = \angle B + \angle C$ | 2, 3 and 4 |
| 6. $\angle B + \angle C + \angle BAC = 180^\circ$ | @thm:pll-angle-sum |
| 7. $2\angle BAC = 180^\circ$, so $\angle BAC = 90^\circ$ | 5 and 6 |
:::

::: solution exr:pll-quadrilateral-sum
| Statement | Reason |
| --- | --- |
| 1. $C$ is inside $\angle DAB$, and $A$ is inside $\angle BCD$ | $ABCD$ is convex; the fact after @def:pll-convex |
| 2. $\angle DAB = \angle DAC + \angle CAB$ | 1 and angle addition |
| 3. $\angle BCD = \angle BCA + \angle ACD$ | 1 and angle addition |
| 4. $\angle CAB + \angle B + \angle BCA = 180^\circ$ | triangle $ABC$, @thm:pll-angle-sum |
| 5. $\angle DAC + \angle ACD + \angle D = 180^\circ$ | triangle $ACD$, @thm:pll-angle-sum |
| 6. $\angle DAB + \angle B + \angle BCD + \angle D = 360^\circ$ | add 4 and 5, then use 2 and 3 |

Convexity is used in step 1. Without it the diagonal $AC$ can lie outside the quadrilateral, as @exr:pll-dart shows.
:::

::: solution exr:pll-find-error
The proof uses @thm:pll-polygon-sum, and the proof of that theorem uses @thm:pll-angle-sum. So the "proof" assumes what it must prove. It is circular, as in @pit:pll-circular. There is a smaller gap too: it does not show that $ABDC$ is convex, which @thm:pll-polygon-sum needs.
:::

::: solution exr:pll-aas-use
Compare the triangles $ABD$ and $ACD$. They have $\angle ABD = \angle ACD$ (given), $\angle ADB = \angle ADC = 90^\circ$, and the common side $AD$. In both triangles the side $AD$ is opposite the angle at $B$ or $C$. By AAS, @thm:pll-aas, with the matching $B \leftrightarrow C$, $D \leftrightarrow D$, $A \leftrightarrow A$, the triangles are congruent, so $BD = CD$. ASA does not apply directly, because the known side $AD$ is not between the two known angles.
:::

::: solution exr:pll-ssa-numbers
The circle about $B$ with radius 4 cm meets the second side of the angle at $A$ twice. The two triangles have $AC \approx 6.2$ cm and $AC \approx 1.4$ cm. When $BC = 6$ cm, the point $A$ is inside the circle about $B$ with radius 6 cm, because $AB = 5 < 6$. Suppose that two points $C$ and $C'$ of the ray from $A$ have $BC = BC' = 6$, with $C$ between $A$ and $C'$. The triangle $BCC'$ is isosceles, so $\angle BCC'$ is acute by @cor:pll-one-obtuse. Then $\angle BCA$, its partner in a linear pair, is obtuse. Chapter 4 proves that the side opposite the larger angle of a triangle is the longer side, so in the triangle $ABC$ we get $AB > BC$, that is, $5 > 6$. This is false, so there is only one triangle.
:::

::: solution exr:pll-star
Name the five crossing points that we need. Let $P$ be the point where $AC$ crosses $BE$, and $Q$ the point where $AD$ crosses $BE$. Then $P$ is between $A$ and $C$, $Q$ is between $A$ and $D$, and $P$, $Q$ are both between $B$ and $E$, with $P$ nearer to $B$.

In the triangle $PCE$, the angle at $C$ is the tip angle $\angle ACE$, and the angle at $E$ is the tip angle $\angle CEB$. The angle $\angle APE$ is an exterior angle of this triangle at $P$, so by @cor:pll-exterior-angle, $\angle APQ = \angle APE = \angle C + \angle E$. In the same way, in the triangle $QDB$, the angles at $D$ and $B$ are the tip angles there, and $\angle AQP = \angle AQB = \angle D + \angle B$. Now the triangle $APQ$ has the angle sum $180^\circ$:
$$ \angle A + (\angle C + \angle E) + (\angle D + \angle B) = 180^\circ. $$
:::

::: hint exr:pll-bisectors-angle
In the triangle $BIC$ the angles at $B$ and $C$ are $\tfrac12 \angle B$ and $\tfrac12 \angle C$. Use the angle sum twice, once for $BIC$ and once for $ABC$.
:::

::: hint exr:pll-exterior-bisectors
The exterior angles at $B$ and $C$ are $180^\circ - \angle B$ and $180^\circ - \angle C$. In the triangle $BJC$ the angles at $B$ and $C$ are half of these. Then $\angle BJC = 180^\circ - \tfrac12 (360^\circ - \angle B - \angle C) = \tfrac12(\angle B + \angle C)$.
:::

::: hint exr:pll-proclus
For the first part, suppose that a line $n$ meets $\ell$ at $P$ and does not meet $m$. Then $\ell$ and $n$ are two parallels to $m$ through $P$. For the second part, suppose that $\ell$ and $\ell'$ are two parallels to $m$ through $P$. Then $\ell'$ meets $\ell$ and is not $\ell$, so S says that $\ell'$ meets $m$.
:::

::: hint exr:pll-dart
Extend $BD$ beyond $D$ to a point $E$. By @cor:pll-exterior-angle in the triangles $ABD$ and $CBD$, $\angle ADE = \angle DAB + \angle ABD$ and $\angle EDC = \angle DCB + \angle DBC$. Add, and show that $\angle ADC = \angle DAB + \angle ABC + \angle BCD$. Then add the reflex angle $360^\circ - \angle ADC$.
:::

::: hint exr:pll-aas-neutral
Let $G$ be the point of the ray $BA$ with $BG = ED$. Show that $\triangle GBC \cong \triangle DEF$ by SAS, so $\angle BGC = \angle D = \angle A$. If $G$ is between $B$ and $A$, then $\angle BGC$ is an exterior angle of the triangle $AGC$, and $\angle A$ is a remote interior angle of it. If $A$ is between $B$ and $G$, swap the roles. Each case contradicts @thm:pll-exterior-inequality.
:::

::: hint exr:pll-saccheri
(a) Show $\triangle DAB \cong \triangle CBA$ by SAS, so $BD = AC$. Then show $\triangle ADC \cong \triangle BCD$ by SSS. (b) The lines $AD$ and $BC$ are both perpendicular to $AB$, so they are parallel by @cor:pll-corresponding-parallel. With the transversal $DC$, the angles at $D$ and $C$ are co-interior, so by @thm:pll-parallel-alternate they add up to $180^\circ$. They are equal by (a).
:::

::: hint exr:pll-legendre
Let $M$ be the midpoint of $BC$, and $E$ the point of the ray $AM$ beyond $M$ with $ME = AM$. Then $\triangle AMB \cong \triangle EMC$ by SAS. Show that the triangle $AEC$ has the same angle sum as $ABC$, and that its angles at $A$ and $E$ add up to $\angle A$, so one of them is at most $\tfrac12 \angle A$. Repeat $n$ times to get an angle of at most $\angle A / 2^n$. If the sum were $180^\circ + \varepsilon$, choose $n$ with $\angle A / 2^n < \varepsilon$. The other two angles would then add up to more than $180^\circ$, against @cor:pll-two-angles.
:::
