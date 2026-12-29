---
title: Solutions
---

## Check yourself

::: answer chk:tcc-nine-point
1. $\lvert AH \rvert = 6$ by @prop:tcc-ah-om. The vector proof uses no figure, so the answer is the same for every angle at $A$.
2. The three vertices are at the distance $5$ from $O$, so $O$ is the circumcentre. Then $H = A + B + C = (1, -2)$, $N = \tfrac12 H = (0.5, -1)$, and the radius is $\tfrac12 R = 2.5$.
3. Here $H = A$. So $A_1 = A$, $B_1 = M_c$ and $C_1 = M_b$, and the feet from $B$ and $C$ are both $A$. At most five points remain: $M_a$, $M_b$, $M_c$, $D$ and $A$.
:::

::: answer chk:tcc-excircles
1. $s = 9$. By @prop:tcc-tangent-lengths, $\lvert BD \rvert = s - b = 3$, $\lvert CD \rvert = s - c = 2$, $\lvert BD' \rvert = s - c = 2$ and $\lvert CD' \rvert = s - b = 3$. As $\lvert BM \rvert = 2.5$, we get $\lvert MD \rvert = 0.5$.
2. $r = K/s = 2\sqrt6/3$ and $r_a = K/(s - a) = 3\sqrt6/2$, by @prop:tcc-exradius (c).
3. Neither. $\lvert AE_a \rvert = s > b$ and $\lvert AF_a \rvert = s > c$, so $E_a$ is beyond $C$ and $F_a$ is beyond $B$.
:::

::: answer chk:tcc-excentral
1. By @thm:tcc-excentral (c), the angles are $70^\circ$, $60^\circ$ and $50^\circ$.
2. $\lvert II_a \rvert = 4R \sin 30^\circ = 10$ by @ex:tcc-ii-a, and the circumradius is $2R = 10$ by @cor:tcc-incentre-excentre (d).
3. The converse of Ceva's theorem allows three parallel lines. The lemma shows that two lines from vertices to inner points of the opposite sides cross, so the three lines are not parallel.
:::

::: answer chk:tcc-euler-relation
1. $\lvert OI \rvert^2 = 25 - 20 = 5$, so $\lvert OI \rvert = \sqrt5$.
2. No. By @thm:tcc-euler-relation (c), $R \ge 2r$, and $3 < 4$.
3. The hypotenuse is $5$, so $R = 5/2$, and $r = s - 5 = 1$ by @exr:tcc-right-radii. Then $\lvert OI \rvert^2 = 25/4 - 5 = 5/4$ and $\lvert OI \rvert = \sqrt5/2$. With $C = (0, 0)$, $A = (4, 0)$, $B = (0, 3)$ we get $O = (2, 1.5)$ and $I = (1, 1)$, and $\lvert OI \rvert^2 = 1 + 0.25$.
:::

::: answer chk:tcc-simson
1. The segment $CP$ is a diameter. By @cor:cir-semicircle (a), $\angle CAP = \angle CBP = 90^\circ$. With $\angle ACB = 90^\circ$, $CAPB$ is a rectangle. So $P_a = B$ and $P_b = A$, and the Simson line is $AB$. Here $H = C$, and the midpoint of $PC$ is $O$, which is on $AB$.
2. $\lvert P_b P_c \rvert = a \lvert PA \rvert / (2R) = 6 \cdot 4 / 10 = 2.4$.
3. In Case 2, $P_a = P$, so the line $P_a P$ in (1) is not defined.
:::

::: answer chk:tcc-olympiad
1. $s = 6.2$. So $\lvert BS \rvert = c = 3.6$, $\lvert BM \rvert = s - c = 2.6$ and $\lvert ST \rvert = 2s = 12.4$.
2. The point $A$ is not on $BJ$, so $A' \ne A$, and $AA' \perp BJ$. Only one line through $A$ is perpendicular to $BJ$, and $AF$ is such a line.
3. Take $A = (0, 0)$, $B = (1, 0)$, $C = (1, 1)$, $D = (0, 1)$. Then $P = A$, $Q = C$ and $R = (\tfrac12, \tfrac12)$, so $\lvert RP \rvert = \lvert RQ \rvert = \sqrt2/2$. Both bisectors are the line $BD$, which meets $AC$ at $R$. Both conditions hold.
:::

## Solutions to the exercises

::: solution exr:tcc-four-triangles
The point $H$ is on no side line. For example, let $D$ be the foot of the altitude from $A$. If $H$ is on $BC$, then $H = D$. If $D \ne B$, then $BH = BC$ is perpendicular to $CA$; if $D = B$, then $CB$ is the altitude from $C$ and is perpendicular to $AB$. Both give a right angle. So $HBC$ is a triangle. Its altitudes are the lines $HA \perp BC$, $BA \perp HC$ and $CA \perp HB$, so its orthocentre is $A$. By @thm:tcc-nine-point, its nine-point circle passes through the midpoints of $BC$, $BA$, $CA$, which are $M_a$, $M_c$, $M_b$. These three points are not collinear, since they form the medial triangle (@def:tcc-medial). By @prop:cir-three-points, only one circle passes through them, and it is the nine-point circle of $ABC$. The same holds for $HCA$ and $HAB$.
:::

::: solution exr:tcc-numbers
Put $B = (0, 0)$ and $C = (14, 0)$. The point $A = (x, y)$ has $x^2 + y^2 = 169$ and $(x - 14)^2 + y^2 = 225$, so $x = 5$ and $y = 12$. Then $K = \tfrac12 \cdot 14 \cdot 12 = 84$ and $s = 21$. So $r = 84/21 = 4$, and $r_a = 84/7 = 12$, $r_b = 84/6 = 14$, $r_c = 84/8 = 21/2$ (@prop:tcc-exradius (c)). By @thm:law-sines-circle, $K = \tfrac12 bc \sin A = abc/(4R)$, so $R = 2730/336 = 65/8$. Then $r_a + r_b + r_c = 73/2 = 4R + r$, and
$$ \frac1{12} + \frac1{14} + \frac2{21} = \frac{7 + 6 + 8}{84} = \frac14 = \frac1r . $$
By @thm:tcc-euler-relation, $\lvert OI \rvert^2 = 4225/64 - 65 = 65/64$. With coordinates, $O = (7, 33/8)$ and $I = (s - b, r) = (6, 4)$, and again $\lvert OI \rvert^2 = 1 + 1/64$.
:::

::: solution exr:tcc-antipode
The point $P$ is not $B$, since otherwise $AB$ is a diameter and the angle at $C$ is right. In the same way $P \ne C$. By @cor:cir-semicircle (a), $\angle ABP = 90^\circ$, so $P_c = B$. In the same way $P_b = C$. So the Simson line is $BC$, and $P_a$ is on it. By @thm:cyq-reflect-orthocentre (b), $P$ is the image of $H$ in $M_a$. So the midpoint of $PH$ is $M_a$, which is on $BC$, as @prop:tcc-simson-midpoint says.
:::

::: solution exr:tcc-right-radii
The incircle touches $CB$ at $D$ and $CA$ at $E$, with $\lvert CD \rvert = \lvert CE \rvert = s - c$ (@prop:tcc-tangent-lengths). The quadrilateral $CDIE$ has right angles at $C$, $D$, $E$, so it is a rectangle, and $r = \lvert ID \rvert = \lvert CE \rvert = s - c$. The excircle opposite $A$ touches the lines $CB$ and $CA$ at $D_a$ and $E_a$, with $\lvert CD_a \rvert = \lvert CE_a \rvert = s - b$. The same rectangle argument gives $r_a = s - b$. With the letters exchanged, the tangent lengths from $C$ to the excircles opposite $B$ and $C$ are $s - a$ and $s$, so $r_b = s - a$ and $r_c = s$. For $3, 4, 5$: $s = 6$, $K = 6$, and $r = 1$, $r_a = 2$, $r_b = 3$, $r_c = 6$. These agree with $K/s$, $K/(s - a)$, $K/(s - b)$, $K/(s - c)$.
:::

::: solution exr:tcc-exradii-area
By @prop:tcc-exradius (c), $1/r_a = (s - a)/K$, and in the same way for $r_b$ and $r_c$. So the sum is $(3s - a - b - c)/K = s/K = 1/r$.
:::

::: solution exr:tcc-heron
The incircle touches $BC$ at $D$ with $\lvert BD \rvert = s - b$, and $I$ is above $BC$ at the distance $r$. So $I = (s - b, r)$. The excircle opposite $A$ touches $BC$ at $D_a$ with $\lvert BD_a \rvert = s - c$ (@prop:tcc-excentres (b)). The radius $I_a D_a$ is perpendicular to $BC$, so each point of the line $BC$ is at the distance at least $r_a$ from $I_a$. Each point of the radius $I_a F_a$ other than $F_a$ is nearer than $r_a$ to $I_a$, so it is not on $BC$. The touch point $F_a$ is on the ray $AB$ beyond $B$ (@prop:tcc-excentres (a)), so it is on the other side of $BC$ from $A$. So $I_a$ is on that other side too, at the distance $r_a$, and $I_a = (s - c, -r_a)$. By @prop:tcc-excentres, $BI_a \perp BI$, so the dot product is $(s - b)(s - c) - r r_a = 0$. With @prop:tcc-exradius (c),
$$ K^2 = rs \cdot r_a (s - a) = s(s - a)(s - b)(s - c) . $$
Also $r r_a r_b r_c = K^4 / \bigl(s(s - a)(s - b)(s - c)\bigr) = K^2$.
:::

::: solution exr:tcc-sum-exradii
By @prop:tcc-exradius (c),
$$ r_a + r_b + r_c - r = K \left( \frac1{s - b} + \frac1{s - c} + \frac1{s - a} - \frac1s \right) = K \left( \frac{a}{(s - b)(s - c)} + \frac{a}{s(s - a)} \right) . $$
The identity $(s - b)(s - c) + s(s - a) = 2s^2 - s(a + b + c) + bc = bc$ turns the bracket into $abc / \bigl(s(s - a)(s - b)(s - c)\bigr)$. By Heron's formula (@exr:tcc-heron), this is $abc/K^2$. So the difference is $abc/K = 4R$, because $K = \tfrac12 bc \sin A$ and $\sin A = a/(2R)$ (@thm:law-sines-circle).
:::

::: solution exr:tcc-from-oha
Take $O$ as the origin. By @prop:tcc-ah-om and @prop:midpoint-vector, $\mathbf{m}_a = \tfrac12(\mathbf{b} + \mathbf{c}) = \tfrac12(\mathbf{h} - \mathbf{a})$. If $H \ne A$, the line $AH$ is the altitude from $A$, so $BC$ is the line through $M_a$ perpendicular to $AH$. It meets the circle with the centre $O$ through $A$ at two points, and these are $B$ and $C$. If $H = A$, the angle at $A$ is right and $M_a = O$. For each diameter $BC$ that does not contain $A$, the triangle $ABC$ has the same $O$ and the same $H = A$.
:::

::: solution exr:tcc-orthic-sides
(a) The point $H$ is on the three altitudes, so its feet on the side lines are $D$, $E$, $F$. By @prop:tcc-pedal-sides, $\lvert EF \rvert = \lvert HA \rvert \sin A$. By @prop:tcc-ah-om, $\lvert HA \rvert = 2 \lvert OM_a \rvert$. As $OM_a \perp BC$ (@thm:cir-chord-perp), $\lvert OM_a \rvert^2 = R^2 - \tfrac14 a^2 = R^2 \cos^2 A$, since $a = 2R \sin A$. The angle $A$ is acute, so $\lvert OM_a \rvert = R \cos A$, and $\lvert EF \rvert = 2R \sin A \cos A = R \sin 2A$.

(b) As $\angle BEC = \angle BFC = 90^\circ$, the points $E$ and $F$ are on the circle with the diameter $BC$ (@cor:cir-semicircle (b)), of radius $\tfrac12 a$. The triangle is acute, so $E$ is an inner point of $CA$ and $F$ of $AB$. By @thm:law-sines-circle in the triangle $BEF$, $\lvert EF \rvert = a \sin \angle EBF$. In the right triangle $ABE$, $\angle EBF = \angle EBA = 90^\circ - A$. So $\lvert EF \rvert = a \cos A = R \sin 2A$.
:::

::: solution exr:tcc-ai-aia
Let $\omega$ be the circle with the centre $L$ through $B$, $C$, $I$, $I_a$ (@cor:tcc-incentre-excentre (b)). By @prop:tcc-exradius (a), $I$ and $I_a$ are on one ray from $A$, so @prop:rax-power gives $\operatorname{pow}(A, \omega) = \overline{AI} \cdot \overline{AI_a} = \lvert AI \rvert \lvert AI_a \rvert$.

The reflection in the line $AL$ maps $\omega$ to itself, because $L$ is on this line. It maps the ray $AC$ onto the ray $AB$. So the image $C^*$ of $C$ is a point of $\omega$ on the ray $AB$ with $\lvert AC^* \rvert = b$.

If $b \ne c$, then $C^* \ne B$, and the line $AB$ meets $\omega$ at $B$ and $C^*$. So $\operatorname{pow}(A, \omega) = \overline{AB} \cdot \overline{AC^*} = cb$. If $b = c$, the line $AL$ is the axis of the triangle and passes through $O$, so $AL$ is a diameter of $\Gamma$. By @cor:cir-semicircle (a), $AB \perp LB$, so $AB$ touches $\omega$ at $B$ (@thm:cir-tangent-radius (a)), and $\operatorname{pow}(A, \omega) = \lvert AB \rvert^2 = c^2 = bc$. In both cases $\lvert AI \rvert \lvert AI_a \rvert = bc$.
:::

::: solution exr:tcc-pedal-centres
The feet of $O$ are the midpoints $M_a$, $M_b$, $M_c$ (@thm:cir-chord-perp), and @prop:tcc-pedal-sides gives $\lvert M_b M_c \rvert = R \sin A = \tfrac12 a$, in accord with @thm:pgm-midpoint.

The feet of $I$ are the touch points $D$, $E$, $F$. In the right triangle $AFI$, $r = \lvert AI \rvert \sin \tfrac12 A$. So $\lvert EF \rvert = \lvert AI \rvert \sin A = 2r \cos \tfrac12 A$. The touch points are inner points of the sides, so they are different, and they lie on the incircle. So $DEF$ is a triangle with the circumradius $r$, and @thm:law-sines-circle gives $\lvert EF \rvert = 2r \sin \angle EDF$. Hence $\sin \angle EDF = \cos \tfrac12 A$, and $\angle EDF$ is $90^\circ - \tfrac12 A$ or $90^\circ + \tfrac12 A$. The same holds at $E$ and $F$. If one angle had the plus sign, say at $D$, the sum would be at least $270^\circ - \tfrac12(B + C) + \tfrac12 A = 180^\circ + A$. So all three have the minus sign.
:::

::: solution exr:tcc-poncelet
Let $\Gamma$ have the centre $O$ and the radius $R$, and let $\omega$ have the centre $I$ and the radius $r$. By @thm:tcc-euler-relation (a), $\lvert OI \rvert^2 = R^2 - 2Rr < R^2$, so $I$ is inside $\Gamma$. The line $PI$ meets $\Gamma$ again at a point $L$, and $I$ is between $P$ and $L$ (@lem:cir-inside). Put $\rho = \lvert LI \rvert$. Then $0 < \rho < \lvert LP \rvert \le 2R$.

*The points $Q$, $Q'$.* The circle with the centre $L$ and the radius $\rho$ meets $\Gamma$ at two points $Q$, $Q'$ (@prop:cns-two-circles (a), with $d = R$). They differ from $P$, since $\lvert LP \rvert > \rho$. For a point $X$ of $\Gamma$, $\lvert LX \rvert^2 = 2R^2 - 2 (\mathbf{x} - \mathbf{o}) \cdot (\mathbf{l} - \mathbf{o})$. The points $X$ with $(\mathbf{x} - \mathbf{o}) \cdot (\mathbf{l} - \mathbf{o}) = R^2 - \tfrac12 \rho^2$ form a line perpendicular to $OL$, and it contains $Q$ and $Q'$. So $\lvert LX \rvert < \rho$ exactly when $X$ is on the side of the line $QQ'$ that contains $L$. Hence $P$ and $L$ are on opposite sides of $QQ'$.

*The incentre.* The line $OL$ is the perpendicular bisector of $QQ'$. By @thm:cyq-arc-midpoint for the triangle $PQQ'$, the bisector of its angle at $P$ is the line $PL$, and its incentre $I'$ has $\lvert LI' \rvert = \lvert LQ \rvert = \rho$. The point $I'$ is inside the triangle, so inside $\Gamma$, so on the segment $PL$. On this segment only $I$ has the distance $\rho$ from $L$. So $I' = I$.

*The radius.* Let $r'$ be the inradius of $PQQ'$. Its circumcircle is $\Gamma$, so @thm:tcc-euler-relation (a) gives $R^2 - 2Rr' = \lvert OI \rvert^2 = R^2 - 2Rr$, and $r' = r$. So the incircle of $PQQ'$ is $\omega$.
:::

::: solution exr:tcc-simson-angle
The point $P$ is not a vertex, so Case 3 of the proof of @thm:tcc-simson applies. Its equation (1) says $\measuredangle(s_P, P_a P) \equiv \measuredangle ACP$, and $P_a P \perp BC$. By @prop:dan-laws,
$$ \measuredangle(s_P, BC) \equiv \measuredangle(s_P, P_a P) + \measuredangle(P_a P, BC) \equiv \measuredangle ACP + 90^\circ . $$
The same holds for $Q$. Subtract: $\measuredangle(s_P, s_Q) \equiv \measuredangle ACP - \measuredangle ACQ \equiv \measuredangle QCP$. If $PQ$ is a diameter, then $C \ne P, Q$, and $\angle QCP = 90^\circ$ by @cor:cir-semicircle (a). So $s_P \perp s_Q$.
:::

::: hint exr:tcc-fagnano
Let $DEF$ be the orthic triangle, with $D$ on $BC$, $E$ on $CA$ and $F$ on $AB$. Reflect $X$ in $AB$ and in $AC$ to $X_1$ and $X_2$. The perimeter of $XYZ$ is $\lvert X_1 Z \rvert + \lvert ZY \rvert + \lvert Y X_2 \rvert \ge \lvert X_1 X_2 \rvert$. The triangle $AX_1X_2$ is isosceles with the angle $2A$ at $A$, so $\lvert X_1 X_2 \rvert = 2 \lvert AX \rvert \sin A \ge 2 \lvert AD \rvert \sin A$. For $X = D$, the line $X_1 X_2$ passes through $F$ and $E$, because $AB$ and $AC$ are outer bisectors of the orthic triangle (@thm:cyq-orthic-incentre (a)).
:::

::: hint exr:tcc-imo2002
The diameter through $A$ is perpendicular to the chord $EF$, so $A$ is the midpoint of an arc $EF$. The triangle $AOE$ is equilateral, so this arc reaches $60^\circ$ on each side of $A$. With $\angle AOC > 60^\circ$, this arc does not contain $C$. By @thm:cyq-arc-midpoint for the triangle $CEF$, its incentre is the point of the segment $CA$ at the distance $\lvert AE \rvert = R$ from $A$. Now $OD \perp AB$ and $AC \perp AB$, so $ADOJ$ is a parallelogram, and $\lvert AJ \rvert = \lvert OD \rvert = R$.
:::

::: hint exr:tcc-imo1994
The circle with the centre $O$ through $B$ touches $AB$ at $B$ and $AC$ at $C$. If $OQ \perp EF$, then $Q$ and $B$ are on the circle with the diameter $OE$, and $Q$ and $C$ on the circle with the diameter $OF$. Chase the angles $\angle OEQ = \angle OBQ$ and $\angle OFQ = \angle OCQ$ to see that $OEF$ is isosceles. For the converse, take the line through $Q$ perpendicular to $OQ$. Show that only one segment with the midpoint $Q$ has its ends on the lines $AB$ and $AC$.
:::
