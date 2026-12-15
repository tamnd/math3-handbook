---
title: Solutions
---

## Check yourself

::: answer chk:cns-rules
1. Here $|r - s| = 3$ and $r + s = 11$. With $d = 2$ there is no common point, because $2 < 3$: the small circle lies inside the large one. With $d = 12$ there is none either, because $12 > 11$. With $d = 5$ there are two, by @prop:cns-two-circles.
2. Two common points $P$ and $Q$ on the same side give congruent triangles $ABP$ and $ABQ$ by SSS. Then $\angle BAP = \angle BAQ$ on the same side, so the rays $AP$ and $AQ$ coincide, and $AP = AQ$ gives $P = Q$.
3. No: $3 + 4 = 7 < 8$. Yes: $5 + 5 = 10 > 9$, and 9 is the longest side.
:::

::: answer chk:cns-basic
1. SSS (@thm:cgr-sss), for the triangles $BPQ$ and $EXY$.
2. Not with 3 cm: then $d = 6 = r + s$, and the circles touch only at the midpoint, so they give no line. With 4 cm, yes: $0 < 6 < 8$.
3. The transversal $m$ makes right angles with both lines, so the alternate angles are equal, and @thm:pll-alternate-parallel gives $n \parallel \ell$. The parallel axiom allows only one parallel through $P$.
:::

::: answer chk:cns-triangles-tangents
1. The angles have the sum $185^\circ \ge 180^\circ$. The two rays do not meet on the side where they are drawn, and there is no triangle, by the angle sum.
2. One. The circle with centre $B$ and radius 10 meets the line $AF$ at $A$ itself and at the point $C$ with $AC = 2 \cdot 5\sqrt3 = 10\sqrt3$. Only $C$ gives a triangle, and it is isosceles.
3. $\sqrt{13^2 - 5^2} = 12$ cm.
:::

::: answer chk:cns-lengths
1. Divide the unit into three equal parts with @prop:cns-divide and take two of them. Or use @prop:cns-fourth with $a = 3$, $b = 2$ and $c = 1$.
2. $HC = \sqrt{9 \cdot 1} = 3$.
3. Yes: $2 = 1 + 1$, then $\sqrt2$, then $1 + \sqrt2$, then its square root, by @thm:cns-field. No: if $\sqrt\pi$ were obtained in this way, so would $\pi = \sqrt\pi \cdot \sqrt\pi$, and then $\pi$ would be a root of a polynomial with whole-number coefficients, against @thm:cns-lindemann.
:::

::: answer chk:cns-impossible
1. The edge $3\sqrt[3]{2}$, because $(3\sqrt[3]{2})^3 = 2 \cdot 27$.
2. Yes. Its third is $15^\circ$, half of $30^\circ$, and $30^\circ$ is half of the angle of an equilateral triangle.
3. The 12-gon ($12 = 4 \cdot 3$), the 20-gon ($20 = 4 \cdot 5$) and the 51-gon ($51 = 3 \cdot 17$) can be constructed. The 14-gon cannot: $14 = 2 \cdot 7$, and 7 is not of the form $2^{2^k} + 1$.
:::

## Solutions to the exercises

::: solution exr:cns-which-meet
By @prop:cns-two-circles and @exr:cns-touching. (a) $2 < 7 < 8$: two points. (b) $9 > 8$: none. (c) $1 < 2$: none, the small circle is inside the large one. (d) $d = 2 = |r - s|$: one point, where the circles touch. (e) $0 < 0.5 < 8$: two points.
:::

::: solution exr:cns-words
(a) False. Two circles of radius $r$ with centres $d$ apart meet only when $d \le 2r$.

(b) True. For a radius $r > \frac12 AB$ the condition $0 < AB < 2r$ of Axiom 8 holds, and the proof of @prop:cns-perp-bisector goes through.

(c) True, by @prop:cns-angle-bisector.

(d) False. Some angles can be trisected, such as $90^\circ$. No construction works for every angle.

(e) True. A fraction $\frac{m}{n}$ is the quotient of two sums of units, so it is constructible by @thm:cns-field.

(f) False. Ruler and compasses cannot construct $\sqrt[3]{2}$ exactly. Other tools can: a marked ruler, or the curves of Menaechmus. And a cube that is close to twice the volume is easy to make.
:::

::: solution exr:cns-steps
(a) A right triangle with the legs 1 and 2 (perpendicular at the end of a segment of length 2) has the hypotenuse $\sqrt5$. Or @prop:cns-root with $a = 5$.

(b) @prop:cns-root with $a = 6$.

(c) Divide the unit into four equal parts (@prop:cns-divide, or bisect twice) and take three.

(d) The diagonal of the unit square is $\sqrt2$; copy the unit onto its extension.

(e) @prop:cns-root with $a = 3$ gives $\sqrt3$; @prop:cns-root again, with $a = \sqrt3$, gives $\sqrt{\sqrt3} = \sqrt[4]{3}$.
:::

::: solution exr:cns-angles
(a) An angle of the equilateral triangle of @prop:cns-equilateral. (b) Bisect $60^\circ$ (@prop:cns-angle-bisector). (c) Bisect $30^\circ$. (d) Construct a perpendicular (@prop:cns-perpendiculars) and bisect the right angle. (e) Put $45^\circ$ and $30^\circ$ side by side with @prop:cns-copy-angle, or take the angle between a perpendicular and a ray at $15^\circ$ from it. (f) Bisect $45^\circ$.
:::

::: solution exr:cns-touching
Let $d = r + s$, and let $X$ be a common point. If $X$ were not on the line $AB$, the triangle inequality in the triangle $ABX$ would give $d < r + s$. So $X$ is on the line. Put the ruler on it with $A$ at 0 and $B$ at $d$, and let $X$ have the number $x$. Then $|x| = r$ and $|x - d| = s$. If $x = -r$, then $s = r + d > d$, against $d = r + s$. So $x = r$, and indeed $|r - d| = d - r = s$. So there is exactly one common point, the point with the number $r$, and it lies between $A$ and $B$ because $0 < r < d$.

If $d = |r - s|$, say with $r > s$, the same argument gives exactly one common point, the point with the number $r$. Now $r > d$, so this point lies beyond $B$ on the ray $AB$. The small circle lies inside the large one and touches it there.
:::

::: solution exr:cns-same-side
We have $D'B = D'C$ and $AB = AC$. If $D' \ne A$, then by @cor:iso-two-points the line $AD'$ is the perpendicular bisector of $BC$. It passes through the midpoint $M$ of $BC$, and the ray $AM$ bisects the angle (@cor:cgr-isosceles-half). So the line $AD'$ contains the bisector. $D' = A$ happens when $AB = BC$, that is, when $ABC$ is equilateral and the angle is $60^\circ$.
:::

::: solution exr:cns-square
Construct the perpendiculars to $AB$ at $A$ and at $B$ (@prop:cns-perpendiculars (a)). On one side of $AB$, mark $D$ on the first and $C$ on the second with $AD = BC = AB$. The lines $AD$ and $BC$ are both perpendicular to $AB$, so they are parallel (@cor:pll-corresponding-parallel). So the sides $AD$ and $BC$ are equal and parallel, and $C$, $D$ are on the same side of $AB$, so $ABCD$ is a parallelogram (@thm:pgm-tests). Its opposite sides are equal, so all four sides equal $AB$. Its angles at $A$ and $B$ are right angles, and the opposite angles are equal (@thm:pgm-properties), so all four are right angles. So $ABCD$ is a square.
:::

::: solution exr:cns-hexagon
The circle with centre $A_k$ and radius $r$ meets the first circle at two points (Axiom 8 with $0 < r < 2r$), and we take the one that is not $A_{k-1}$. Each triangle $O A_k A_{k+1}$ has three sides equal to $r$, so it is equilateral, and $\angle A_k O A_{k+1} = 60^\circ$. The six angles at $O$ follow each other around $O$, in the same direction, and $6 \cdot 60^\circ = 360^\circ$. So the ray $O A_7$ is the ray $O A_1$, and $A_7 = A_1$. All six sides are equal to $r$, and each angle of the hexagon is $60^\circ + 60^\circ = 120^\circ$, the sum of two angles of equilateral triangles. So the hexagon is regular.
:::

::: solution exr:cns-perp-end
The point $E$ is on the ray $DC$ beyond $C$, with $CE = CD$. The point $A$ is on the circle with diameter $DE$, and $A \ne D$. Also $A \ne E$: otherwise $AD$ would be a diameter, and its midpoint $C$ would lie on the line $AB$. By @cor:cir-semicircle (a), $\angle DAE = 90^\circ$, so $AE$ is perpendicular to the line $AD$, which is the line $AB$.

If the circle meets the line $AB$ only at $A$, the line is a tangent at $A$. Then $CA \perp AB$ by @thm:cir-tangent-radius (b), and the line $AC$ is already the perpendicular.
:::

::: solution exr:cns-ssa-count
Let $F$ be the foot of the perpendicular from $B$ to the other arm. The triangle $ABF$ has the angles $45^\circ$, $45^\circ$, $90^\circ$ and the hypotenuse 8, so $BF = AF = \frac{8}{\sqrt2} = 4\sqrt2 \approx 5.66$ (@prop:pyt-special). The circle with centre $B$ and radius $a$ meets the line $AF$ at the points at the distance $\sqrt{a^2 - 32}$ from $F$.

- $a < 4\sqrt2$: no triangle.
- $a = 4\sqrt2$: one triangle, with a right angle at $C = F$.
- $4\sqrt2 < a < 8$: two triangles, because $AF - \sqrt{a^2 - 32} > 0$ exactly when $a^2 - 32 < 32$.
- $a = 8$: one triangle; the second point is $A$ itself.
- $a > 8$: one triangle; the second point is on the ray opposite to the arm.
:::

::: solution exr:cns-mean
(a) As in @prop:cns-root, but with $AH = a$ and $HB = b$. By @thm:pyt-altitude, $HC^2 = AH \cdot HB = ab$.

(b) Let $M$ be the centre, so $MC = \frac{a + b}{2}$. If $a \ne b$, then $H \ne M$, and the triangle $MHC$ has a right angle at $H$. Its hypotenuse $MC$ is its longest side, so $\sqrt{ab} = HC < MC = \frac{a + b}{2}$. If $a = b$, then $H = M$ and the two are equal.
:::

::: solution exr:cns-ratio
(a) Divide $AB$ into five equal parts with @prop:cns-divide, and take $P = B_2$. Then $AP = \frac25 AB$ and $PB = \frac35 AB$.

(b) Divide a segment of length 5 into seven equal parts, or use @prop:cns-fourth with $a = 7$, $b = 5$, $c = 1$.

(c) @prop:cns-fourth with the lengths $b$, $a$, $a$ gives $\frac{a \cdot a}{b}$.
:::

::: solution exr:cns-tangent-numbers
The triangle $O T_1 P$ has a right angle at $T_1$, so $PT_1 = \sqrt{100 - 36} = 8$ cm. By @thm:cir-equal-tangents (c), the line $OP$ is the perpendicular bisector of $T_1 T_2$; let it meet the chord at $H$. Then $T_1 H$ is the height of the right triangle $O T_1 P$, and by @thm:pyt-altitude, $O T_1^2 = OH \cdot OP$, so $OH = \frac{36}{10} = 3.6$ cm. Also $T_1 H^2 = OH \cdot HP = 3.6 \cdot 6.4 = 23.04$, so $T_1 H = 4.8$ cm, and the chord is $9.6$ cm long.
:::

::: solution exr:cns-no-fraction
(a) Multiplying by $n^3$ gives $m^3 - 3mn^2 - n^3 = 0$. So $m^3 = n^2(3m + n)$, and $n$ divides $m^3$. Also $n^3 = m(m^2 - 3n^2)$, and $m$ divides $n^3$. A prime that divides $n$ divides $m^3$, so it divides $m$; this is not possible in lowest terms. So $n = 1$, and in the same way $m$ has no prime factor, so $m = \pm 1$. But $1 - 3 - 1 = -3$ and $-1 + 3 - 1 = 1$, so neither $1$ nor $-1$ is a root.

(b) From $m^3 = 2n^3$, $n$ divides $m^3$, so $n = 1$ as in (a). Then $m^3 = 2$, and no whole number has the cube 2.
:::

::: hint exr:cns-common-tangents
The point $O_2$ is outside the circle with centre $O_1$ and radius $r_1 - r_2$, because $O_1 O_2 > r_1 + r_2$. Let a tangent from $O_2$ touch this circle at $T'$ (@thm:cns-tangents). The ray $O_1 T'$ meets the first circle at $T_1$, with $T' T_1 = r_2$. Let $T_2$ be the point with $O_2 T_2$ equal and parallel to $T' T_1$, in the same direction. Then $T' T_1 T_2 O_2$ is a rectangle, so the line $T_1 T_2$ is perpendicular to $O_1 T_1$ and to $O_2 T_2$, and by @thm:cir-tangent-radius (a) it touches both circles. The second tangent from $O_2$ gives a second line of this kind.
:::

::: solution exr:cns-wrong-trisection
The triangles $ABD$ and $ACE$ have $AB = AC$, $\angle B = \angle C$ (@thm:cgr-base-angles) and $BD = CE$, so they are congruent by SAS, and $\angle BAD = \angle EAC$.

Let $F$ be the point of the ray $AD$ beyond $D$ with $DF = AD$. The triangles $ADB$ and $FDE$ have $AD = FD$, $DB = DE$, and equal vertically opposite angles at $D$. By SAS they are congruent, so $EF = AB$ and $\angle DFE = \angle DAB$.

The point $E$ is between $B$ and $C$, and $B$, $C$ are on the circle with centre $A$ and radius $AB$, so $AE < AB$ by @lem:cir-inside. So in the triangle $AEF$ the side $EF = AB$ is longer than the side $AE$. By @thm:iso-larger-side the angle opposite $EF$ is larger than the angle opposite $AE$: $\angle EAF > \angle AFE$. Here $\angle EAF = \angle DAE$, and $\angle AFE = \angle DFE = \angle BAD$. So $\angle DAE > \angle BAD$.
:::

::: solution exr:cns-neusis-proof
Let $x = \angle ODC$. The triangle $DCO$ has $CD = CO$, so its base angles are equal: $\angle COD = x$. The angle $\angle OCB$ is an exterior angle of the triangle $DCO$, because $C$ is between $D$ and $B$. By @cor:pll-exterior-angle, $\angle OCB = x + x = 2x$. The triangle $OCB$ has $OC = OB$, so $\angle OBC = \angle OCB = 2x$. Finally $\angle AOB$ is an exterior angle of the triangle $DOB$, because $O$ is between $D$ and $A$. So $\angle AOB = \angle ODB + \angle OBD = x + 2x = 3x$.
:::

::: hint exr:cns-pentagon
(a) Each angle of the pentagon is $108^\circ$ (@cor:pll-regular). The triangle $ABC$ is isosceles with the apex angle $108^\circ$, so $\angle BCA = 36^\circ$, and $\angle ACD = 108^\circ - 36^\circ = 72^\circ$. In the same way $\angle ADC = 72^\circ$, and then $\angle CAD = 36^\circ$.

(b) The triangle $CDY$ has $36^\circ$ at $C$ and $72^\circ$ at $D$, so $72^\circ$ at $Y$, and $CY = CD = 1$ by @thm:iso-converse. The triangle $ACY$ has $36^\circ$ at $A$ and at $C$, so $AY = CY = 1$. The triangles $ACD$ and $CDY$ have the same angles, so they are similar by AA, and $\frac{CD}{AC} = \frac{DY}{CD}$, that is, $\frac1d = \frac{d - 1}{1}$.

(c) Construct $d$ as in @ex:cns-golden. Construct the triangle $ACD$ with the sides $d$, $d$, 1 (@prop:cns-sss-exists). Then construct $B$ with $BA = BC = 1$ on the side of $AC$ away from $D$, and $E$ with $EA = ED = 1$ on the side of $AD$ away from $C$.
:::

::: solution exr:cns-quadrature
(a) A square with the side $\sqrt{ab}$ has the area $ab$, and $\sqrt{ab}$ is constructed in @exr:cns-mean.

(b) A triangle with the base $b$ and the height $h$ has the area $\frac12 bh$, the area of a rectangle with the sides $b$ and $\frac12 h$. Construct the height with a perpendicular, bisect it, and use (a).

(c) The side of the square is built from the given lengths by products and square roots. For a circle of radius 1 the side would be $\sqrt\pi$, and $\pi$ is not built from 1 in this way.
:::

::: solution exr:cns-compass-double
Draw the circle with centre $B$ through $A$. The circle with centre $A$ and radius $AB$ meets it at a point $P_1$. The circle with centre $P_1$ and radius $AB$ meets it again at $P_2 \ne A$, and the circle with centre $P_2$ and radius $AB$ meets it again at $P_3 \ne P_1$. As in @exr:cns-hexagon, the triangles $B A P_1$, $B P_1 P_2$ and $B P_2 P_3$ are equilateral, and the three angles of $60^\circ$ at $B$ add up to $180^\circ$. So $P_3$ is on the ray opposite to $BA$, with $B P_3 = BA$. So $C = P_3$ is on the line $AB$ beyond $B$, and $AC = 2AB$.
:::

::: hint exr:cns-two-lines
The centre of such a circle is at distance $r$ from both lines (@prop:cir-line-distance). The points at distance $r$ from a line form two parallels to it, one on each side, at distance $r$; construct them with a perpendicular and @prop:cns-parallel. The two parallels to one line meet the two parallels to the other at four points. Each is the centre of a circle of radius $r$ that touches both lines, by @prop:cir-line-distance (b). So there are four circles, and their centres lie on the two bisectors of the angles at $O$.
:::

::: solution exr:cns-prove-axiom
(a) The inequality $|x| < r$ means $-2dr < d^2 + r^2 - s^2 < 2dr$. The right half is $(d - r)^2 < s^2$, that is, $|d - r| < s$. The left half is $s^2 < (d + r)^2$, that is, $s < d + r$. Both follow from $|r - s| < d < r + s$: this gives $r < s + d$, $d < r + s$ and $s < r + d$, and the first two together are $|d - r| < s$.

(b) The number $h$ is positive by (a). If $H \ne A$, the triangle $AHP$ has a right angle at $H$, with $AH = |x|$ and $HP = h$, so $PA^2 = x^2 + h^2 = r^2$ by the theorem of Pythagoras. If $H = A$, then $x = 0$ and $PA = h = r$. In the same way, with $HB = |d - x|$,
$$ PB^2 = (d - x)^2 + h^2 = d^2 - 2dx + r^2 = d^2 - (d^2 + r^2 - s^2) + r^2 = s^2 , $$
and this holds also when $H = B$. So $P$ is on both circles. The perpendicular at $H$ has a point $P$ at distance $h$ on each side of $AB$, so there is a common point on each side.
:::

::: solution exr:cns-degree
(a) If $x = \sqrt2 + \sqrt3$, then $x^2 = 5 + 2\sqrt6$, so $(x^2 - 5)^2 = 24$, and $x^4 - 10x^2 + 1 = 0$.

(b) If $x = \sqrt{1 + \sqrt[4]{2}}$, then $x^2 - 1 = \sqrt[4]{2}$, so $(x^2 - 1)^4 = 2$. Multiplied out, this is an equation of degree 8.

(c) The degrees 4 and 8 are powers of 2, as the theorem says. The number $\sqrt[3]{2}$ has the equation $x^3 - 2 = 0$ of smallest degree 3, which is not a power of 2, so it is not constructible.
:::
