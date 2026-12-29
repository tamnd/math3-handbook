---
title: Solutions
---

## Check yourself

::: answer chk:pbf-pascal
1. No. In @fig:pbf-opening the two lines are different. They have one common point, because the lines $CD$ and $FA$ of the first panel are the opposite sides $AB$ and $DE$ of the second panel.
2. In the main step. The perspectivity from $D$ to the line $AB$ needs $D \notin AB$, and so does the proof that $U \ne X$: a common point $U = X$ would be $D$.
3. The hexagon $BBCDDA$. Its opposite pairs are $t_B$ and $t_D$, $BC$ and $DA$, $CD$ and $AB$. It needs $t_B \nparallel t_D$, that is, $BD$ is not a diameter.
4. The point $O$, or $\infty$ when $\ell_0 \parallel m_0$.
:::

::: answer chk:pbf-brianchon
1. The neighbouring tangents $a$ and $b$ are not parallel, so $A$ and $B$ are not the ends of a diameter.
2. At $O$. Opposite sides of the hexagon $ABCDEF$ are parallel, so this is the case (c).
3. In $f(I) = 0$. The point $I$ has the distance $r$ from each side, and $\lvert AB \rvert + \lvert CD \rvert = \lvert BC \rvert + \lvert DA \rvert$ by the equal tangents. Part (b) uses again that $I$ lies on the bisectors.
4. The line $AC$ is an axis of symmetry, so the midpoint $N$ of $BD$ lies on $AC$. The kite is not a parallelogram, so $M \ne N$, and the Newton line is $AC$. The centre $I$ is the point where the bisector of the angle $B$ meets $AC$.
:::

::: answer chk:pbf-feuerbach
1. $\delta = \tfrac12 \lvert 15 - 13 \rvert = 1$. With $K = 84$ and $s = 21$, $R = abc/(4K) = 65/8$, $r = K/s = 4$ and $r_a = K/(s - a) = 12$. So $\lvert NI \rvert = \tfrac{65}{16} - 4 = \tfrac{1}{16}$ and $\lvert NI_a \rvert = \tfrac{65}{16} + 12 = \tfrac{257}{16}$.
2. All four steps before the case $b = c$. Here $\delta = 0$, so there is no inversion, and $H_a = D = M$.
3. In the step "From which side". It gives $\operatorname{pow}(D, \nu) < 0$, so the point $D$ of $\omega$ is inside $\nu$.
4. The point $T$ is on $t$, the image of $\nu$, and by @thm:ivc-line-circle (c) the centre $M$ is not on this line.
:::

::: answer chk:pbf-coordinates
1. All three coordinates are positive, so the point is inside the triangle.
2. Each term $(s - a)(b - c)^2$ is $0$ or positive. If one difference of sides is not $0$, then at least two are not $0$. So for a triangle that is not equilateral, the sum is positive.
3. In the step "New letters": $\alpha$, $\beta$, $\gamma$ are not $0$, and the equation of $L$ divides by them. Two equal sides are treated first.
:::

::: answer chk:pbf-olympiad
1. The point $X$ is on the line $ED$ by (i). The three points $E$, $D$, $B$ of $\Gamma_2$ are not on one line, so $B$ is not on $ED$, and $X \ne B$. The second solution needs the line $FX$. The line $EF$ is $EB$ by (iv), so $F$ is not on $ED$, and $X \ne F$.
2. All three solutions use (vii), which uses the order of $A$, $E$, $D$, $M$, $B$ on $\Gamma_2$. The first solution also uses that $F$ is between $B$ and $E$, the second uses (vii) to exclude collinear centres, and the third uses it to exclude a translation.
3. Otherwise @cor:pbf-pascal-tangent (b) gives $AS' \parallel BS$, so $\angle AS'B = 90^\circ$. Then $AB$ is a diameter of $\Omega$, and the angle at $C$ is right. But the triangle is acute.
:::

## Exercises

::: solution exr:pbf-menelaus
Let $X = AB \cap DE$, $Y = BC \cap EF$, $Z = CD \cap FA$. As in the first step of the proof of @thm:pbf-pascal, $P$, $Q$, $R$ are not on $\Gamma$. So none of the six points is a vertex of $PQR$. Also $X$ is not $P$ or $R$, because $X = P$ would lie on $CD$ and $DE$, so $X = D$ by (P1). In the same way $Y$ and $Z$ are not vertices.

The line $DE$ meets $QR$, $RP$, $PQ$ at $E$, $X$, $D$. The line $BC$ meets them at $Y$, $B$, $C$, and the line $FA$ at $F$, $A$, $Z$. By @thm:cev-menelaus (a) for $PQR$,
$$ \frac{\overline{QE}}{\overline{ER}} \cdot \frac{\overline{RX}}{\overline{XP}} \cdot \frac{\overline{PD}}{\overline{DQ}} = -1 , \qquad \frac{\overline{QY}}{\overline{YR}} \cdot \frac{\overline{RB}}{\overline{BP}} \cdot \frac{\overline{PC}}{\overline{CQ}} = -1 , \qquad \frac{\overline{QF}}{\overline{FR}} \cdot \frac{\overline{RA}}{\overline{AP}} \cdot \frac{\overline{PZ}}{\overline{ZQ}} = -1 . $$
Multiply the three equations. Six denominators change sign when we write them from the vertex, as $\overline{BP} = -\overline{PB}$. The factors at $P$ give $\overline{PC} \cdot \overline{PD} / (\overline{PA} \cdot \overline{PB}) = 1$ by @prop:rax-power. The factors at $Q$ and at $R$ give $1$ in the same way. So
$$ \frac{\overline{QY}}{\overline{YR}} \cdot \frac{\overline{RX}}{\overline{XP}} \cdot \frac{\overline{PZ}}{\overline{ZQ}} = -1 , $$
and @thm:cev-menelaus (a) puts $X$, $Y$, $Z$ on one line. They are different by the first step of the proof of @thm:pbf-pascal.
:::

::: solution exr:pbf-three-tangents
The tangent at $A$ is parallel to $BC$ exactly when $OA \perp BC$, that is $b = c$. So $X$ exists. It is not $A$, so it is outside $\Gamma$, and @prop:rax-power gives $\overline{XB} \cdot \overline{XC} = \lvert XA \rvert^2 > 0$. Thus $X$ is not between $B$ and $C$. The triangles $XAB$ and $XCA$ have the angle at $X$ in common and $\lvert XA \rvert / \lvert XB \rvert = \lvert XC \rvert / \lvert XA \rvert$, so they are similar (SAS). Hence $c/b = \lvert XA \rvert / \lvert XC \rvert$, and
$$ \frac{\lvert XB \rvert}{\lvert XC \rvert} = \frac{\lvert XB \rvert \lvert XC \rvert}{\lvert XC \rvert^2} = \frac{\lvert XA \rvert^2}{\lvert XC \rvert^2} = \frac{c^2}{b^2} . $$
Let the tangents at $B$ and $C$ meet $CA$ and $AB$ at $Y$ and $Z$. In the same way $\overline{BX}/\overline{XC} = -c^2/b^2$, $\overline{CY}/\overline{YA} = -a^2/c^2$ and $\overline{AZ}/\overline{ZB} = -b^2/a^2$. The product is $-1$, and no point is a vertex, so @thm:cev-menelaus (a) puts $X$, $Y$, $Z$ on one line.
:::

::: solution exr:pbf-conic
If $x^2 + y^2 = p^2$, the point $\varphi(x, y) = (x, qy/p)$ satisfies $x^2/p^2 + (qy/p)^2/q^2 = 1$. The map $\varphi$ is linear and has the inverse $(x, y) \mapsto (x, py/q)$. So it takes the circle onto the ellipse, lines to lines and parallel lines to parallel lines, and it keeps meeting points. Take six different points of the ellipse. Their images under the inverse map are six different points of the circle, and the sides and the opposite pairs correspond. Apply @thm:pbf-pascal to the circle, and map the result with $\varphi$.
:::

::: solution exr:pbf-polar-pascal
The line $AB$ does not pass through $O$, so $AB$ is not a diameter, and $t_A \nparallel t_B$. In the same way $t_C \nparallel t_D$. Apply @ex:pbf-tangents to the points $A$, $C$, $B$, $D$ in this order. It needs $AC \nparallel BD$, $CB \nparallel DA$ and $t_A \nparallel t_B$, and it gives $X \ne Y$ and $U \in XY$. Apply it to $C$, $A$, $D$, $B$. This gives $V \in XY$.

The point $U$ is outside $\omega$, and by @prop:plh-la-hire (c) its polar is $AB$. The point $P \ne O$ lies on $AB$, so $U$ lies on the polar of $P$ by @prop:plh-la-hire (b). In the same way $V$ lies on the polar of $P$. The polars $AB$ and $CD$ of $U$ and $V$ are different, so $U \ne V$, and the polar of $P$ is $UV = XY$.
:::

::: solution exr:pbf-four-tangents
The touch points are inner points of the four sides, so they are different. By @cor:pbf-circumscribed, $LN$ and $KM$ meet at a point $Y$. Apply @ex:pbf-tangents to $K$, $L$, $N$, $M$ in this order. Here $KL$ and $NM$ meet at $X$, $LN$ and $MK$ meet at $Y$, and $t_K$ and $t_N$ meet at $A$. So $X \ne Y$ and $A \in XY$. Apply it to $L$, $K$, $M$, $N$. Here $t_L$ and $t_M$ meet at $C$, so $C \in XY$. As $A \ne C$, the line $XY$ is $AC$, and $X$ lies on $AC$.
:::

::: solution exr:pbf-distance
(a) Put $p = a + b + c$, $q = ab + bc + ca$ and $e = abc$. Then $a^3 + b^3 + c^3 = p^3 - 3pq + 3e$, and the sum of the six terms $a^2 b$ is $pq - 3e$. So the left side is $p^3 - 3pq + 3e - (pq - 3e) + 3e = p^3 - 4pq + 9e$. With $s = \tfrac12 p$, $(s - a)(s - b)(s - c) = s^3 - ps^2 + qs - e = -\tfrac18 p^3 + \tfrac12 pq - e$. So the right side is also $p^3 - 4pq + 9e$.

(b) The proof of @prop:bry-incircle-nine-point gives $\operatorname{pow}(P, \omega) - \operatorname{pow}(P, \nu) = \tfrac12 f(P)$ for a normalized point $P$. By @prop:tcc-exradius (c) and $K = \tfrac12 ab \sin C$ with $\sin C = c/(2R)$ (@prop:law-area, @thm:law-sines-circle), $abc = 4RK = 4Rrs$. Heron's formula gives $(s - a)(s - b)(s - c) = K^2/s = r^2 s$. By (a),
$$ f(I) = \frac{4Rrs - 8r^2 s}{2s} = 2r(R - 2r) . $$
So $\operatorname{pow}(I, \nu) = -r^2 - r(R - 2r) = r^2 - Rr$. Then $\lvert NI \rvert^2 = \tfrac14 R^2 - Rr + r^2 = (\tfrac12 R - r)^2$, and $R \ge 2r$ (@thm:tcc-euler-relation (c)) gives $\lvert NI \rvert = \tfrac12 R - r$.

(c) The powers for $\nu$ are $\tfrac14 (b^2 + c^2 - a^2)$, $\tfrac14 (c^2 + a^2 - b^2)$, $\tfrac14 (a^2 + b^2 - c^2)$ by @cor:bry-circles-named (c). The differences with the powers for $\omega_a$ are $\tfrac12 (a + b)(a + c)$, $\tfrac12 (b - c)(b + a)$, $\tfrac12 (c - b)(c + a)$. These are half the coefficients of $f$ with $-a$ in place of $a$. Call this new form $g$. At $I_a = \tfrac{1}{2(s - a)} (-a, b, c)$, (a) with $-a$ in place of $a$ gives
$$ g(I_a) = \frac{-abc - 8s(s - b)(s - c)}{2(s - a)} , $$
because $s$ becomes $s - a$, and $s - a$, $s - b$, $s - c$ become $s$, $-(s - c)$, $-(s - b)$. Now $K = r_a(s - a)$, so $abc = 4R r_a (s - a)$ and $s(s - b)(s - c) = K^2/(s - a) = r_a^2 (s - a)$. So $g(I_a) = -2r_a(R + 2r_a)$, and $\operatorname{pow}(I_a, \nu) = -r_a^2 + r_a(R + 2r_a) = r_a^2 + Rr_a$. Thus $\lvert NI_a \rvert^2 = (\tfrac12 R + r_a)^2$.
:::

::: solution exr:pbf-four-points
Here $s = 21$ and $s - a$, $s - b$, $s - c$ are $7$, $6$, $8$. The formula of @sec:pbf-coordinates gives $F_a = (84 : -5832 : -5046) = (14 : -972 : -841)$. The same proof with $-b$ in place of $b$, or $-c$ in place of $c$, gives
$$ F_b = \bigl( -(s - c)(b + c)^2 : s(c - a)^2 : -(s - a)(a + b)^2 \bigr) = (-896 : 3 : -841) , $$
$$ F_c = \bigl( -(s - b)(b + c)^2 : -(s - a)(c + a)^2 : s(a - b)^2 \bigr) = (-224 : -243 : 1) . $$
For $F = (14 : 3 : 4)$ we use $S_A = 99$, $S_B = 70$, $S_C = 126$, so $(u, v, w) = (\tfrac{99}{2}, 35, 63)$ by @cor:bry-circles-named (c). Then $a^2 yz + b^2 zx + c^2 xy = 2352 + 12600 + 7098 = 22050$ and $(ux + vy + wz)(x + y + z) = 1050 \cdot 21 = 22050$, so @eq:bry-circle holds. Only $F$ is inside the triangle: its coordinates have one sign, and each of the other three points has coordinates of both signs.
:::

::: solution exr:pbf-simson
Put $O$ at the origin. By @thm:tcc-nine-point, $N = \tfrac12 H$ and $\lvert NF \rvert = \tfrac12 R$. So $\lvert P \rvert = \lvert 2F - H \rvert = 2 \lvert F - N \rvert = R$, and $P$ lies on $\Gamma$. If $P$ is not a vertex, its Simson line passes through the midpoint of $PH$ by @prop:tcc-simson-midpoint, and this midpoint is $F$. The proof uses only $F \in \nu$, so it holds for $F_a$ too.
:::

::: solution exr:pbf-pappus-ratios
Let $u$ and $v$ be vectors along the two lines, and put $O$ at the origin. Write $A = \alpha u$, $C = \gamma u$, $E = \varepsilon u$ and $B = \beta v$, $D = \delta v$, $F = \varphi v$, with numbers that are not $0$. Two vectors $xu + yv$ and $x'u + y'v$ are parallel exactly when $xy' = x'y$. So $AB \parallel DE$ exactly when $B - A = -\alpha u + \beta v$ and $E - D = \varepsilon u - \delta v$ give $\alpha\delta = \beta\varepsilon$. This is the equation of ratios $\overline{OA}/\overline{OE} = \overline{OB}/\overline{OD}$. In the same way $BC \parallel EF$ gives $\gamma\varphi = \beta\varepsilon$. So $\gamma\varphi = \alpha\delta$, and this says $CD \parallel FA$.
:::

::: solution exr:pbf-ruler-tangent
Draw $AB$ and $DE$, and let them meet at $X$. Draw $BC$ and $EA$, and let them meet at $Y$. Draw $XY$ and $CD$, and let them meet at $Z$. The tangent at $A$ is the line $AZ$.

Proof: the hexagon $AABCDE$ has the sides $t_A$, $AB$, $BC$, $CD$, $DE$, $EA$, and its opposite pairs are $t_A$ and $CD$, $AB$ and $DE$, $BC$ and $EA$. If $t_A \parallel CD$, then @cor:pbf-pascal-tangent (b) gives $XY \parallel CD$, which is false. So by @cor:pbf-pascal-tangent (a), $X$, $Y$ and $t_A \cap CD$ lie on one line. The line $XY$ is not $CD$, as $X \in CD$ would give $X = D$ by (P1). So $t_A \cap CD = Z$, and $Z \ne A$ because $A \notin CD$. The construction needs $AB \nparallel DE$, $BC \nparallel EA$ and $XY \nparallel CD$. If one of these fails, give the letters $B$, $C$, $D$, $E$ to the four points in another order.
:::

::: solution exr:pbf-incentre-line
The point $B_1$ is the midpoint of the arc $CA$ without $B$, and $C_1$ is the midpoint of the arc $AB$ without $C$. So the six points $C$, $C_1$, $P$, $B_1$, $B$, $A$ are different. Take the hexagon $CC_1PB_1BA$. Its opposite sides $CC_1$ and $B_1B$ are the bisectors from $C$ and $B$, and they meet at $I$. The sides $C_1P$ and $BA$ meet at $X$, and $PB_1$ and $AC$ meet at $Y$. By @thm:pbf-pascal (a), $I$, $X$, $Y$ lie on one line.
:::

::: solution exr:pbf-common-tangent
By @prop:pbf-feuerbach-coordinates, the common tangent at $F$ is the radical axis $L$ of @prop:bry-incircle-nine-point. A point with $x = 0$ is on $L$ exactly when $(b - c) \bigl( (b - a) y - (c - a) z \bigr) = 0$, that is $(b - a) y = (c - a) z$. If $b + c \ne 2a$, the triple $(0 : c - a : b - a)$ has a sum that is not $0$, and it is the meeting point. If $b + c = 2a$, then $c - a = -(b - a)$, and a normalized point with $x = 0$ on $L$ would give $(b - a)(y + z) = 0$, which is false. So $L$ does not meet $BC$, and $L \parallel BC$.

For $a = 14$, $b = 15$, $c = 13$ we have $b + c = 28 = 2a$, so the tangent is parallel to $BC$. Its equation is $-x + 2y + 2z = 0$, and $F = (14 : 3 : 4)$ satisfies it. For normalized points it is $x = \tfrac23$. This line has the distance $\tfrac23 h_a = 8 = 2r$ from $BC$, so $F$ is the point of $\omega$ opposite to $D$.
:::

::: solution exr:pbf-feuerbach-line
Let $\sigma$ be the reflection in $AI$. It keeps $\omega$ and takes $BC$ to $t$, so $T = \sigma(D)$ is the point where $t$ touches $\omega$. By the remark after @def:pbf-feuerbach-point, $F = \iota(T)$. So $F$ is on the ray $MT$, with $\overline{MT} \cdot \overline{MF} = \delta^2 = \tfrac14 (b - c)^2$.

The point $T$ is not on $BC$. Otherwise it would be on $t \cap BC = \{S\}$, so $S \in \omega \cap BC = \{D\}$, but $\lvert MS \rvert < \lvert MD \rvert$ by @lem:pbf-foot-bisector (c). So $S$, $H_a$, $T$ are not on one line. If $F = T$, these three points lie on a circle, and the statement holds. If $F \ne T$, the lines $BC$ and $MT$ are different and meet at $M$. None of $S$, $H_a$, $T$, $F$ is $M$, and $\overline{MS} \cdot \overline{MH_a} = \delta^2 = \overline{MT} \cdot \overline{MF}$ by @lem:pbf-foot-bisector (b). So @thm:rax-power-converse puts the four points on one circle.
:::

::: solution exr:pbf-midpoint-distances
As $R > 2r$, $\omega$ touches $\nu$ from inside at $F$ (@thm:pbf-feuerbach). By @prop:hmt-tangent-circles, $F$ is the outer centre of similitude, so the homothety $h$ with the centre $F$ and the factor $k = 2r/R < 1$ takes $\nu$ to $\omega$. Let $X \ne F$ be a point of $\nu$. The line $FX$ meets $\omega$ at $F$ and at $h(X)$, which lies between $F$ and $X$ with $\lvert X h(X) \rvert = (1 - k) \lvert XF \rvert$. By @prop:rax-power,
$$ \operatorname{pow}(X, \omega) = (1 - k) \lvert XF \rvert^2 , $$
and this holds for $X = F$ too. By @lem:pbf-foot-bisector (a), $\operatorname{pow}(M_a, \omega) = \lvert M_a D \rvert^2 = \tfrac14 (b - c)^2$. With the other vertices in the role of $A$, the powers of $M_b$ and $M_c$ are $\tfrac14 (c - a)^2$ and $\tfrac14 (a - b)^2$. So
$$ \lvert FM_a \rvert = \lambda \lvert b - c \rvert , \quad \lvert FM_b \rvert = \lambda \lvert c - a \rvert , \quad \lvert FM_c \rvert = \lambda \lvert a - b \rvert , \qquad \lambda = \frac{1}{2\sqrt{1 - k}} . $$
If, say, $a \ge b \ge c$, then $\lvert c - a \rvert = \lvert a - b \rvert + \lvert b - c \rvert$, so $\lvert FM_b \rvert = \lvert FM_a \rvert + \lvert FM_c \rvert$. For $a = 14$, $b = 15$, $c = 13$ the distances are $\sqrt{65}$, $\tfrac12 \sqrt{65}$, $\tfrac12 \sqrt{65}$.
:::

::: solution exr:pbf-simson-antipodes
Take $\Gamma$ as the unit circle, with $P = p$ and $P' = -p$. By @prop:cxg-foot, the feet on $BC$ and $CA$ are $\tfrac12 (b + c + p - bc/p)$ and $\tfrac12 (c + a + p - ca/p)$. Their difference is
$$ w = \tfrac12 (a - b)(p - c)/p \ne 0 , \qquad \overline{w} = \tfrac12 (a - b)(p - c)/(abc) , $$
so $w/\overline{w} = abc/p$. For $P'$ the difference $w'$ has $w'/\overline{w'} = -abc/p$. So $w/w' = -\overline{w}/\overline{w'}$, and the two Simson lines are perpendicular by @prop:cxg-lines (b).

By @prop:tcc-simson-midpoint, the lines pass through the midpoints $X = \tfrac12 (p + h)$ and $X' = \tfrac12 (-p + h)$ of $PH$ and $P'H$, with $h = a + b + c$. By @prop:cxg-orthocentre, $N = \tfrac12 h$, so $X - N = \tfrac12 p$ and $X' - N = -\tfrac12 p$. Let the lines meet at $Z$. Then $(Z - X) \perp (Z - X')$ or $Z \in \{X, X'\}$, so the dot product $(Z - N - \tfrac12 p) \cdot (Z - N + \tfrac12 p) = \lvert Z - N \rvert^2 - \tfrac14$ is $0$. Thus $Z$ lies on $\nu$.
:::

::: hint exr:pbf-imo2019
Follow [@imo2019sl, Problem G3, Solution 2]. Let $PQ$ meet $AC$ and $BC$ at $E$ and $F$. Then $C$, $E$, $P$, $P_1$ lie on a circle $\omega_P$, and $C$, $F$, $Q$, $Q_1$ lie on a circle $\omega_Q$. If $PP_1$ and $QQ_1$ meet at $R$, apply @thm:pbf-pappus to the hexagon $AB_1PBA_1Q$: the points $C$, $R$ and $T = PB \cap QA$ lie on one line. Let it meet $PQ$ at $S$. From $AB \parallel PQ$, $\overline{SP} \cdot \overline{SE} = \overline{SQ} \cdot \overline{SF}$, so $RC$ is the radical axis of $\omega_P$ and $\omega_Q$, and $\overline{RP} \cdot \overline{RP_1} = \overline{RQ} \cdot \overline{RQ_1}$. If $PP_1 \parallel QQ_1$, Pappus makes $CT$ parallel to both lines.
:::

::: hint exr:pbf-imo2021
Follow [@imo2021sl, Problem G2]. The line $CI$ is the outer bisector of the angle $TCZ$, so $I$ is the midpoint of the arc $TCZ$ of $\Omega$ and $\lvert IT \rvert = \lvert IZ \rvert$. In the same way $\lvert IX \rvert = \lvert IY \rvert$. The reflection in the line through $I$ and the centre of $\Omega$ swaps $X$ with $Y$ and $T$ with $Z$, so $\lvert XT \rvert = \lvert YZ \rvert$. Let the incircle touch $AB$, $BC$, $CD$, $DA$ at $P$, $Q$, $R$, $S$. Congruent right triangles give $\lvert XP \rvert = \lvert YS \rvert$ and $\lvert RT \rvert = \lvert QZ \rvert$. Add the tangent lengths.
:::

::: hint exr:pbf-imo2011
Follow [@imo2011sl, Problem G8, Solution 1]. Let $\ell$ touch $\Gamma$ at $T$, and let $A''$ be the point of $\Gamma$ with $\lvert AA'' \rvert = \lvert AT \rvert$, $A'' \ne T$ when $AT$ is not a diameter. Define $B''$ and $C''$ in the same way. Then $\ell_a \parallel B''C''$, $\ell_b \parallel C''A''$, $\ell_c \parallel A''B''$. Let $A' = \ell_b \cap \ell_c$, $B' = \ell_c \cap \ell_a$, $C' = \ell_a \cap \ell_b$. Show that $B''C \cap BC''$ is the reflection of $T$ in $BC$, so it lies on $\ell_a$. Show that $BB'$ and $CC'$ meet at a point $I$ of $\Gamma$. Let $B'B''$ meet $\Gamma$ again at $K$. @thm:pbf-pascal for the hexagon $KB''CIBC''$ puts $C'$ on $KC''$. So $K$ is the centre of the homothety from $A'B'C'$ to $A''B''C''$, and the two circles touch at $K$.
:::
