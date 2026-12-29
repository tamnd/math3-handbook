---
title: Solutions
---

## Check yourself

::: answer chk:lgt-ratio
1. By @eq:lgt-ratio, $\lvert BD \rvert / \lvert DC \rvert = 6 \sin 30^\circ / (4 \sin 90^\circ) = 3/4$.
2. Let $A = 2\alpha$. The exterior bisector makes the angle $90^\circ - \alpha$ with the ray $AC$ and the angle $90^\circ + \alpha$ with the ray $AB$. The two sines are equal, so $\lvert BE \rvert / \lvert EC \rvert = c/b$.
3. For $D = B$ the length $\lvert BD \rvert$ is $0$, and the angle $BAD$ is not defined.
:::

::: answer chk:lgt-sine-ceva
1. By @lem:dan-foot the feet are inside the sides. The angles are $\angle BAD = 90^\circ - B$, $\angle DAC = 90^\circ - C$, and so on around the triangle. The left side of @eq:lgt-sine-ceva is $\dfrac{\cos B}{\cos C} \cdot \dfrac{\cos C}{\cos A} \cdot \dfrac{\cos A}{\cos B} = 1$. So the altitudes meet at one point.
2. The other three angles are $\angle PAC = A - \theta$, $\angle PBA = B - \theta$ and $\angle PCB = C - \theta$. Then @eq:lgt-sine-ceva for $P$ reads $\sin^3\theta = \sin(A - \theta)\sin(B - \theta)\sin(C - \theta)$.
3. It makes $\varphi - x$ and $\varphi - y$ lie between $0^\circ$ and $180^\circ$, so their sines are positive. It also gives $\sin\varphi > 0$.
:::

::: answer chk:lgt-isogonal
1. The line $AP$ is the bisector, and the bisector is its own isogonal line. So $\ell_A = AP$, and $P^*$ is on it.
2. By @prop:lgt-symmedian-ratio, $\lvert BS \rvert / \lvert SC \rvert = 169/225$. With $\lvert BS \rvert + \lvert SC \rvert = 14$, $\lvert BS \rvert = 14 \cdot 169/394 = 1183/197$ and $\lvert SC \rvert = 1575/197$.
3. The tangent at $B$ meets $\Gamma$ only at $B$. The point $B$ is not on the tangent at $C$, so $T \ne B$, and $T$ is not on $\Gamma$. So $T \ne A$.
:::

::: answer chk:lgt-stewart
1. Here $m = 2$ and $n = 4$. Then $16 \cdot 2 + 25 \cdot 4 = 6(d^2 + 8)$, so $d^2 = 14$ and $\lvert AD \rvert = \sqrt{14}$.
2. Here $\overline{BE} = 8$, $\overline{EC} = -2$ and $\overline{BC} = 6$. Then $16 \cdot 8 - 25 \cdot 2 = 6(d^2 - 16)$, so $d^2 = 29$ and $\lvert AE \rvert = \sqrt{29}$.
3. By @eq:lgt-stewart the median has $m_a^2 = \tfrac12 (b^2 + c^2) - \tfrac14 a^2$. Subtract @cor:lgt-bisector. This gives $(b - c)^2 \bigl( \tfrac12 - a^2/(4(b + c)^2) \bigr)$. The second factor is positive because $a < b + c$. So the two are equal exactly when $b = c$.
:::

::: answer chk:lgt-ptolemy
1. The vertices are in a circle, and the diagonals are $d = \sqrt{p^2 + q^2}$. The theorem says $p \cdot p + q \cdot q = d \cdot d$, which is the theorem of Pythagoras.
2. For $0, 1, 3, 4$: $1 \cdot 1 + 2 \cdot 4 = 9$ and $3 \cdot 3 = 9$, an equality. For $0, 3, 1, 4$: $3 \cdot 3 + 2 \cdot 4 = 17$ and $1 \cdot 1 = 1$.
3. No. Equality needs the four points on a line or on a circle. They are not on a line, and a circle meets the line through $A$, $B$, $C$ at most twice (@cor:cir-line-twice).
:::

::: answer chk:lgt-olympiad
1. Here $a = b = 2$ and $\gamma = 30^\circ$. Both areas are $\tfrac18 \cdot 4 \tan 30^\circ = \sqrt3/6$.
2. Ceva's theorem in sines needs the feet of the cevians inside the sides. The bound at $A$ uses $\alpha + \alpha' = A$, which holds because the ray $AP$ is inside the angle $BAC$.
:::

## Solutions to the exercises

::: solution exr:lgt-ratio-outside
Here $\angle DAC = 90^\circ - 60^\circ = 30^\circ$. By @eq:lgt-ratio, $\lvert BD \rvert / \lvert DC \rvert = 6 \sin 90^\circ / (4 \sin 30^\circ) = 3$. The law of cosines gives $a^2 = 36 + 16 - 24 = 28$, so $a = 2\sqrt7$. As $D$ is beyond $C$, $\lvert BD \rvert = a + \lvert DC \rvert = 3 \lvert DC \rvert$. So $\lvert DC \rvert = \sqrt7$ and $\lvert BD \rvert = 3\sqrt7$.
:::

::: solution exr:lgt-median-stewart
By @eq:lgt-stewart with $m = n$ at the midpoint, the median from $B$ has $m_b^2 = \tfrac12(a^2 + c^2) - \tfrac14 b^2 = 182.5 - 56.25 = 505/4$. The median from $C$ has $m_c^2 = \tfrac12(a^2 + b^2) - \tfrac14 c^2 = 210.5 - 42.25 = 673/4$. With $m_a^2 = 148 = 592/4$ the sum is $1770/4 = 442.5$. Also $\tfrac34 (196 + 225 + 169) = \tfrac34 \cdot 590 = 442.5$.
:::

::: solution exr:lgt-pentagon
Let $ABCDE$ be the pentagon, with the diagonal $d$. The points $A$, $B$, $C$, $D$ lie on its circumcircle in this order. Their sides are $\lvert AB \rvert = \lvert BC \rvert = \lvert CD \rvert = 1$ and $\lvert DA \rvert = d$, and the diagonals $AC$ and $BD$ are $d$. Ptolemy's theorem gives $1 + d = d^2$. The positive root is $d = \tfrac12(1 + \sqrt5)$.
:::

::: solution exr:lgt-ceva-test
The point $P$ is inside the triangle, so $F$ is inside the side $AB$. Here $\angle DAC = 50^\circ$ and $\angle EBA = 40^\circ$. Let $x = \angle ACF$, so $\angle FCB = 40^\circ - x$. By @thm:lgt-sine-ceva,
$$ \frac{\sin x}{\sin(40^\circ - x)} = \frac{\sin 50^\circ \sin 40^\circ}{\sin 30^\circ \sin 20^\circ} . $$
Now $\sin 50^\circ \sin 40^\circ = \sin 50^\circ \cos 50^\circ = \tfrac12 \cos 10^\circ$ and $\sin 20^\circ = 2 \sin 10^\circ \cos 10^\circ$. So the right side is $1/(2\sin 10^\circ) = \sin 30^\circ / \sin 10^\circ$. The value $x = 30^\circ$ solves the equation, and @lem:lgt-one-angle with $\varphi = 40^\circ$ shows that it is the only solution. So $\angle ACF = 30^\circ$.
:::

::: solution exr:lgt-bisector-trig
Let $d = \lvert AD \rvert$. The point $D$ is inside the side $BC$, and the angles $BAD$ and $DAC$ are $\tfrac12 A$. By @prop:law-area and the additivity of area,
$$ \tfrac12 bc \sin A = \tfrac12 c d \sin \tfrac12 A + \tfrac12 b d \sin \tfrac12 A . $$
With $\sin A = 2 \sin\tfrac12 A \cos \tfrac12 A$ (@thm:dha-double), we get $d = 2bc \cos(\tfrac12 A)/(b + c)$. Next, $4bc \cos^2 \tfrac12 A = 2bc(1 + \cos A) = (b + c)^2 - a^2$ by @thm:dha-double and the law of cosines. So $d^2 = bc\bigl((b + c)^2 - a^2\bigr)/(b + c)^2$, as in @cor:lgt-bisector.
:::

::: solution exr:lgt-heptagon
Let $A_0, A_1, \dots, A_6$ be the vertices in order. Then $a = \lvert A_0 A_1 \rvert$, $b = \lvert A_0 A_2 \rvert$ and $c = \lvert A_0 A_3 \rvert$, and every chord is one of these three. The points $A_0$, $A_1$, $A_2$, $A_4$ lie on the circle in this order. Their sides are $a$, $a$, $b$, $c$, and their diagonals $A_0 A_2$ and $A_1 A_4$ are $b$ and $c$. Ptolemy's theorem gives $ab + ac = bc$. Divide by $abc$.
:::

::: solution exr:lgt-tangent-ratio
The tangent $t$ at $A$ is perpendicular to $OA$ (@thm:cir-tangent-radius). It is parallel to $BC$ exactly when $OA \perp BC$, so exactly when $A$ is on the perpendicular bisector of $BC$, that is, when $b = c$. So $t$ meets the line $BC$ at a point $T$. By @thm:cir-tangent-radius, $\lvert OT \rvert^2 = R^2 + \lvert AT \rvert^2 > R^2$, so $T$ is outside $\Gamma$, and @lem:cir-inside shows that $T$ is not between $B$ and $C$.

The sine of an angle between two rays from $A$ depends only on the two lines, because $\sin(180^\circ - \theta) = \sin\theta$. By @prop:dan-tangent, $\measuredangle(t, AB) \equiv \measuredangle ACB$, so $\sin \angle BAT = \sin C$. In the same way $\sin \angle TAC = \sin B$. By @lem:lgt-ratio and the law of sines,
$$ \frac{\lvert BT \rvert}{\lvert TC \rvert} = \frac{c \sin C}{b \sin B} = \frac{c^2}{b^2} . $$
As $T$ is not between $B$ and $C$, the directed ratio is negative (@prop:rax-signed-ratio).
:::

::: solution exr:lgt-isogonal-parallel
The relation @eq:lgt-isogonal holds also with the two sides exchanged, so $\measuredangle(AB, \ell_A) \equiv \measuredangle(AP, AC)$ and $\measuredangle(BA, \ell_B) \equiv \measuredangle(BP, BC)$. By @prop:dan-laws,
$$ \measuredangle(\ell_A, \ell_B) \equiv \measuredangle(\ell_A, AB) + \measuredangle(AB, \ell_B) \equiv \measuredangle CAP + \measuredangle PBC . $$
The points $A$ and $B$ are not on the line $CP$, since a line meets $\Gamma$ at most twice. By @thm:dan-concyclic for the chord $CP$, $\measuredangle CAP \equiv \measuredangle CBP \equiv -\measuredangle PBC$. So $\measuredangle(\ell_A, \ell_B) \equiv 0$, and $\ell_A \parallel \ell_B$. The same holds for $\ell_B$ and $\ell_C$.
:::

::: solution exr:lgt-twenty-forty
(a) Here $B = C = 50^\circ$, so $\angle PBA = 40^\circ$ and $\angle PCA = 20^\circ$. Let $x = \angle PAB$, so $\angle PAC = 80^\circ - x$. By @thm:lgt-sine-ceva,
$$ \frac{\sin x}{\sin(80^\circ - x)} = \frac{\sin 40^\circ \sin 30^\circ}{\sin 10^\circ \sin 20^\circ} = \frac{\sin 40^\circ}{2 \sin 10^\circ \sin 20^\circ} . $$
As $\sin 40^\circ = 2 \sin 20^\circ \cos 20^\circ = 2 \sin 20^\circ \sin 70^\circ$, the right side is $\sin 70^\circ / \sin 10^\circ$. So $x = 70^\circ$, and by @lem:lgt-one-angle this is the only solution.

(b) Here $B = C = 40^\circ$, so $\angle PBA = 30^\circ$ and $\angle PCA = 20^\circ$. Let $x = \angle PAB$. Then
$$ \frac{\sin x}{\sin(100^\circ - x)} = \frac{\sin 30^\circ \sin 20^\circ}{\sin 10^\circ \sin 20^\circ} = \frac{1}{2 \sin 10^\circ} . $$
As $\sin 20^\circ = 2 \sin 10^\circ \sin 80^\circ$, the right side is $\sin 80^\circ / \sin 20^\circ$. So $\angle PAB = 80^\circ$ and $\angle PAC = 20^\circ$, again by @lem:lgt-one-angle.
:::

::: solution exr:lgt-ptolemy-addition
The radius is $\tfrac12$. By @cor:cir-semicircle the angles $ABC$ and $ADC$ are right, so $\lvert AB \rvert = \cos x$, $\lvert BC \rvert = \sin x$, $\lvert AD \rvert = \cos y$ and $\lvert CD \rvert = \sin y$. The points $B$ and $D$ are on opposite sides of $AC$, so $\angle BAD = x + y < 180^\circ$. By @thm:law-sines-circle, $\lvert BD \rvert = \sin(x + y)$. By the test with sides, $A$ and $C$ separate $B$ and $D$. So @thm:lgt-ptolemy gives $\cos x \sin y + \sin x \cos y = 1 \cdot \sin(x + y)$.
:::

::: solution exr:lgt-symmedian-distances
For a point $X \ne A$ and a line $\ell$ through $A$, the distance from $X$ to $\ell$ is $\lvert AX \rvert \sin\theta$, where $\theta$ is an angle between the line $AX$ and $\ell$. Let $M$ be the midpoint of $BC$. The reflection in the bisector maps the line $AM$ to the symmedian and exchanges $AB$ and $AC$. So the symmedian makes the angle $\angle MAC$ with $AB$ and the angle $\angle BAM$ with $AC$. By @ex:lgt-median-angles, the ratio of the distances is
$$ \frac{\sin \angle MAC}{\sin \angle BAM} = \frac{c}{b} . $$
Let $K$ be the symmedian point, with the distances $d_a$, $d_b$, $d_c$. The symmedians from $A$ and from $B$ give $d_c / d_b = c/b$ and $d_a / d_c = a/c$. So $d_a = ta$, $d_b = tb$, $d_c = tc$ for a number $t > 0$. The point $K$ is inside, so the triangles $KBC$, $KCA$, $KAB$ make up $ABC$. With $S$ for the area of $ABC$, this gives $2S = a d_a + b d_b + c d_c = t(a^2 + b^2 + c^2)$. So $d_a = 2Sa/(a^2 + b^2 + c^2)$, and in the same way for $d_b$ and $d_c$.
:::

::: solution exr:lgt-distance-product
The point $P$ is off the side lines, so $P \ne A$, and @thm:lgt-isogonal gives the same for $P^*$. Let $\theta_1$ and $\theta_2$ be angles between the line $AP$ and the lines $AB$ and $AC$. The reflection in the bisector maps $AP$ to $AP^*$ and exchanges $AB$ and $AC$. So $AP^*$ makes the angle $\theta_2$ with $AB$ and $\theta_1$ with $AC$. As in @exr:lgt-symmedian-distances,
$$ d_c(P) \, d_c(P^*) = \lvert AP \rvert \sin\theta_1 \cdot \lvert AP^* \rvert \sin\theta_2 = d_b(P) \, d_b(P^*) . $$
The same argument at $B$ gives $d_a(P) \, d_a(P^*) = d_c(P) \, d_c(P^*)$.
:::

::: solution exr:lgt-fermat
(a) By @cor:lgt-equilateral for the triangle $XBC$, $\lvert PB \rvert + \lvert PC \rvert \ge \lvert PX \rvert$. So the sum is at least $\lvert PA \rvert + \lvert PX \rvert \ge \lvert AX \rvert$.

(b) Choose the names so that $A$, $B$, $C$ run counterclockwise. Then $B$, $A$, $C$ and $C$, $B$, $A$ run clockwise. The point $F$ is on the side of $A$ of the line $BC$ and on the side of $B$ of the line $CA$. So $B$, $F$, $C$ and $C$, $F$, $A$ run clockwise. The point $X$ is on the other side of $BC$, so $B$, $X$, $C$ and $C$, $B$, $X$ run counterclockwise. By @prop:dan-signed, $\measuredangle BFC \equiv 120^\circ$ and $\measuredangle BXC \equiv -60^\circ \equiv 120^\circ$. So $F$ is on the circle $\omega$ through $B$, $C$, $X$ (@thm:dan-concyclic), on the other side of $BC$ from $X$. By @cor:lgt-equilateral, $\lvert FB \rvert + \lvert FC \rvert = \lvert FX \rvert$. Next, @thm:dan-concyclic for the chord $CX$ gives $\measuredangle CFX \equiv \measuredangle CBX \equiv -60^\circ \equiv 120^\circ \equiv \measuredangle CFA$. Here $F$ and $B$ are off the line $CX$, because $F$ is on $\omega$ and not equal to $C$ or $X$. So the lines $FX$ and $FA$ coincide, and $F$ is on the line $AX$. This line meets $BC$ at a point $Y$ of the side, and only the points between $A$ and $Y$ lie in the triangle. So $F$ is between $A$ and $X$, and $\lvert FA \rvert + \lvert FX \rvert = \lvert AX \rvert$.

(c) For a point $F$ inside, the ray $BF$ is inside the angle $ABC$. The angle sum in the triangles $FBC$ and $ABC$ gives $\angle BFC = \angle A + \angle ABF + \angle ACF > \angle A$. So $\angle A < 120^\circ$, and in the same way for $B$ and $C$.

(d) Let $\mathbf{e}_B = (B - A)/c$ and $\mathbf{e}_C = (C - A)/b$. For a unit vector $\mathbf{e}$ and every vector $\mathbf{w}$, $\lvert \mathbf{w} \rvert \ge \mathbf{e} \cdot \mathbf{w}$. So
$$ \lvert PB \rvert + \lvert PC \rvert \ge \mathbf{e}_B \cdot (B - P) + \mathbf{e}_C \cdot (C - P) = c + b - (\mathbf{e}_B + \mathbf{e}_C) \cdot (P - A) . $$
Here $\lvert \mathbf{e}_B + \mathbf{e}_C \rvert^2 = 2 + 2\cos A \le 1$, so the last term is at most $\lvert PA \rvert$. So the sum is at least $b + c$, and $P = A$ gives $b + c$.
:::

::: hint exr:lgt-erdos-mordell
Let $Y$ and $Z$ be the feet on $CA$ and $AB$. By @prop:tcc-pedal-sides, $\lvert YZ \rvert = \lvert PA \rvert \sin A$. If $y > 0$ and $z > 0$, the rays $PY$ and $PZ$ are perpendicular to $CA$ and $AB$ and point out of the triangle. So $\angle ZPY = 180^\circ - A$ and $\lvert YZ \rvert^2 = y^2 + z^2 + 2yz\cos A$. This formula also holds when $y = 0$ or $z = 0$. Now
$$ y^2 + z^2 + 2yz\cos A - (y\sin C + z\sin B)^2 = (y\cos C - z\cos B)^2 , $$
so $\lvert PA \rvert \ge (cy + bz)/a$. Add the three bounds. The coefficient of $x$ is $b/c + c/b \ge 2$. Inside, equality forces $a = b = c$ and then $x = y = z$. On the side $BC$, the coefficients of $y$ and $z$ force $a = b = c$, and the bound at $B$ is an equality only if $z \cos A = x \cos C$, so $z = 0$ and $P = B$. At the vertex $A$ the sum is $b + c > 2h_a$.
:::

::: hint exr:lgt-imo2001-1
The foot $P$ is inside the side $BC$, and $\lvert PC \rvert = b\cos C = 2R \sin B \cos C$. By @prop:rax-power, $R^2 - \lvert OP \rvert^2 = \lvert PB \rvert \lvert PC \rvert$. So $\lvert OP \rvert > \lvert PC \rvert$ exactly when $R^2 > a \lvert PC \rvert$, that is, $4 \sin A \sin B \cos C < 1$. Now $4 \sin B \cos C = 2\bigl(\sin A - \sin(C - B)\bigr) \le 2(1 - \tfrac12) = 1$, and $\sin A < 1$. In the triangle $OPC$ the larger side faces the larger angle, so $\angle COP < \angle OCP$. The triangle $OBC$ is isosceles with $\angle BOC = 2A$, so $\angle OCP = 90^\circ - A$.
:::

::: hint exr:lgt-imo2001-5
Take the circumradius $\tfrac12$, so $a = \sin 60^\circ$, $b = \sin B$, $c = \sin C$. Use @thm:smr-angle-bisector for $\lvert BP \rvert$ and $\lvert AQ \rvert$, and @exr:lgt-bisector-trig for $\lvert QB \rvert$. Put $u = \tfrac12 B - 30^\circ$, so $-30^\circ < u < 30^\circ$. Then $b + c = \sqrt3 \cos 2u$, $a + c = 2 \sin(60^\circ - u) \cos u$ and $b = 2 \sin(u + 30^\circ) \sin(60^\circ - u)$. Divided by $c$, the condition is $1 + \dfrac{a}{b + c} = \dfrac{b + 2a \cos\frac12 B}{a + c}$. On the right the factor $\sin(60^\circ - u)$ cancels. The condition becomes
$$ \cos u \, (2\cos 2u + 1) = \cos 2u \, \bigl( 2\sin(u + 30^\circ) + \sqrt3 \bigr) . $$
With @eq:lgt-product this becomes $\sin v \, (\cos v - \sqrt3 \sin w) = 0$, where $v = \tfrac32 u - 15^\circ$ and $w = \tfrac12 u + 15^\circ$. The second factor is $2\sin(60^\circ - 2w)\sin w + \cos(60^\circ + w) > 0$. So $v = 0$, and the angles are $A = 60^\circ$, $B = 80^\circ$, $C = 40^\circ$. Each step can be reversed, so this triangle has the property.
:::
