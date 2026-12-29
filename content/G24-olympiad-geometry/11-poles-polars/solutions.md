---
title: Solutions
---

## Check yourself

::: answer chk:plh-cross-ratio
1. $(A, B; C, D) = \dfrac{2 \cdot 2}{1 \cdot 3} = \dfrac43$, and $(A, B; D, C) = \dfrac34$, the inverse value.
2. The value $\overline{AC}/\overline{BC} = 2/1 = 2$, by @lem:plh-fourth-point (a).
3. By @eq:plh-pencil, $\dfrac{\sin 45^\circ \sin 45^\circ}{\sin(-45^\circ) \sin 135^\circ} = -1$.
4. In the cyclic order $A$, $B$, $C$, $D$, the points $A$ and $C$ separate $B$ and $D$, but $A$ and $B$ do not separate $C$ and $D$. By @prop:plh-circle (c), $(A, C; B, D)_\Gamma$ is negative and $(A, B; C, D)_\Gamma$ is positive.
:::

::: answer chk:plh-harmonic
1. $(0, 6; 2, d) = \dfrac{2 (d - 6)}{-4 d} = -1$ gives $d = -6$. With $M = 3$, $\overline{MC} \cdot \overline{MD} = (-1)(-9) = 9 = \lvert MA \rvert^2$.
2. By @prop:plh-bisectors and the ratio $\lvert PA \rvert / \lvert PB \rvert = 2$, $\lvert CA \rvert = 2$, $\lvert CB \rvert = 1$, $\lvert DA \rvert = 6$ and $\lvert DB \rvert = 3$. So $\lvert CD \rvert = 1 + 3 = 4$.
3. The midpoint $M$, whose conjugate is $\infty$, and the points $A$ and $B$, for which the cross ratio is $0$ or not defined.
4. No. Since $\lvert MC \rvert \lvert MD \rvert = \lvert MA \rvert^2$, the lengths $\lvert MC \rvert$ and $\lvert MD \rvert$ are not both less than $\lvert MA \rvert$.
:::

::: answer chk:plh-harmonic-quad
1. Yes, since $\lvert AB \rvert \lvert CD \rvert = \lvert BC \rvert \lvert DA \rvert$ and $A$, $C$ separate $B$, $D$. Here $AC$ is a diameter, so the tangents at $A$ and $C$ are perpendicular to $AC$ and parallel to $BD$. They do not meet $BD$.
2. @eq:plh-harmonic-sides gives $\lvert DA \rvert = 2 \cdot 4 / 3 = 8/3$. By @thm:lgt-ptolemy, $\lvert AC \rvert \lvert BD \rvert = 2 \cdot 4 + 3 \cdot 8/3 = 16$.
3. We need $\lvert CD \rvert = \lvert DA \rvert$ with $D$ on the arc $AC$ away from $B$. So $D$ is the midpoint of this arc, the point opposite to $B$ on the diameter through $B$.
:::

::: answer chk:plh-polar
1. By @prop:plh-la-hire (a), the polar of $P$ is $4x = 4$, that is $x = 1$. The polar of $X$ is $x + y = 4$.
2. The line $x = 1$ meets $x^2 + y^2 = 4$ at $(1, \sqrt3)$ and $(1, -\sqrt3)$.
3. $Q = (1, 0)$, and $(C, D; P, Q) = \dfrac{(4 - 2)(1 + 2)}{(4 + 2)(1 - 2)} = -1$.
4. Yes. $P$ lies on the polar $x + y = 4$ of $X$, so $X$ lies on the polar of $P$. Indeed $X$ is on $x = 1$.
:::

::: answer chk:plh-brocard
1. Only $R$. The sides $AB$ and $CD$ of the convex quadrilateral meet outside $\omega$, and so do $AD$ and $BC$. The diagonals meet inside.
2. A side line is the polar of a vertex $P$. The point $O$ gives $P \cdot O = 0 \ne r^2$, so it is not on the polar.
3. On the polar of $P$, by @prop:plh-la-hire (c). This is the line $QR$.
:::

::: answer chk:plh-olympiad
1. The tangents from $B$ touch $\omega$ at $M$ and $K$, so $MK$ is the polar of $B$. A polar of $B$ is perpendicular to $IB$ by @def:plh-polar.
2. $R$ lies on $\ell$, and $I$ has the distance $\lvert IB \rvert > 0$ from $\ell$.
3. The angle at $I$. Its cosine is $R \cdot S / (\lvert IR \rvert \lvert IS \rvert) = r^2 / (\lvert IR \rvert \lvert IS \rvert)$.
:::

## Exercises

::: solution exr:plh-harmonic-mean
The definition gives $(A, B; C, D) = \dfrac{c (d - b)}{(c - b) d}$. It is $-1$ exactly when $c(d - b) = -d(c - b)$, that is $2cd = bc + bd$. Divide by $bcd \ne 0$: this is $2/b = 1/c + 1/d$. So $b$ is the harmonic mean of $c$ and $d$.

For $b = 10$ and $c = 4$, $1/d = 1/5 - 1/4 = -1/20$, so $d = -20$. Check: $(0, 10; 4, -20) = \dfrac{4 \cdot (-30)}{(-6)(-20)} = -1$.
:::

::: solution exr:plh-six-values
By @exr:rax-euler-four, $\overline{AB} \cdot \overline{CD} - \overline{AC} \cdot \overline{BD} + \overline{AD} \cdot \overline{BC} = 0$. So
$$ 1 - k = \frac{\overline{BC} \cdot \overline{AD} - \overline{AC} \cdot \overline{BD}}{\overline{BC} \cdot \overline{AD}} = \frac{\overline{AB} \cdot \overline{CD}}{\overline{CB} \cdot \overline{AD}} = (A, C; B, D) . $$
The four orders of @eq:plh-swaps put $A$ in each of the four places, so every order has the value of one order with $A$ first. With $A$ first, the rule above and the inverse rule give
$$ \begin{aligned} &(A, B; C, D) = k, \quad (A, B; D, C) = \tfrac1k, \quad (A, C; B, D) = 1 - k, \\ &(A, C; D, B) = \tfrac{1}{1 - k}, \quad (A, D; C, B) = 1 - \tfrac{1}{1 - k} = \tfrac{k}{k - 1}, \quad (A, D; B, C) = \tfrac{k - 1}{k} . \end{aligned} $$
For $k = -1$ the values are $-1$, $2$ and $\tfrac12$.
:::

::: solution exr:plh-apollonius-numbers
On the $x$-axis, $\lvert x \rvert = 3 \lvert x - 4 \rvert$ gives $x = 3$ or $x = 6$. So $C = (3, 0)$ and $D = (6, 0)$. By @prop:plh-apollonius (b), $\overline{AN} = \tfrac98 \cdot 4 = \tfrac92$ and $\rho = \tfrac{3 \cdot 4}{8} = \tfrac32$. So $N = (\tfrac92, 0)$, the midpoint of $CD$.

For $X$, $\lvert XN \rvert^2 = (\tfrac{9}{10})^2 + (\tfrac65)^2 = \tfrac{81 + 144}{100} = \tfrac94 = \rho^2$. Also $\lvert XA \rvert^2 = \tfrac{729 + 36}{25} = \tfrac{765}{25}$ and $\lvert XB \rvert^2 = \tfrac{49 + 36}{25} = \tfrac{85}{25}$, with the quotient $9$. Finally $\overline{NA} \cdot \overline{NB} = \tfrac92 \cdot \tfrac12 = \rho^2$, as @prop:plh-apollonius (c) says.
:::

::: solution exr:plh-fourth-harmonic
The points $U$ and $V$ exist, since $AQ \nparallel FB$ and $BQ \nparallel FA$. The point $Q$ is not on $FA$, $FB$ or $\ell$, so the four lines $FA$, $FB$, $AQ$, $BQ$ have no three through one point. They meet at $F$, $A$, $B$, $Q$, $U$, $V$, with the opposite pairs $\{F, Q\}$, $\{A, B\}$, $\{U, V\}$.

Apply @thm:plh-quadrilateral with $A$, $U$, $B$, $V$, $Q$, $F$ in place of $A$, $B$, $C$, $D$, $E$, $F$. The diagonal $AB$ meets $UV$ at $D$ and $FQ$ at $C$, so $(A, B; D, C) = -1$, and $(A, B; C, D) = -1$. By part (b), $UV \parallel \ell$ would make $C$ the midpoint, which is excluded.
:::

::: solution exr:plh-feet
The four lines $AB$, $AC$, $BE$, $CF$ meet at $A$, $B$, $C$, $E$, $F$ and the orthocentre $H$, which is inside the triangle. The opposite pairs are $\{A, H\}$, $\{B, C\}$, $\{E, F\}$. Apply @thm:plh-quadrilateral with $B$, $E$, $C$, $F$, $H$, $A$ in place of $A$, $B$, $C$, $D$, $E$, $F$. Its diagonals are $BC$, $EF$ and $AH$.

If $EF \parallel BC$, part (b) makes $D$ the midpoint of $BC$, and then $\lvert AB \rvert = \lvert AC \rvert$. So $T$ exists, $AH$ meets $BC$ at $D$, and part (a) gives $(B, C; T, D) = -1$. So $(B, C; D, T) = -1$, and @prop:plh-midpoint gives $\overline{MD} \cdot \overline{MT} = \lvert MB \rvert^2$.
:::

::: solution exr:plh-chord-tangents
The tangents at $C$ and $D$ meet at a point $T$ outside $\omega$, since $CD$ is not a diameter. By @prop:plh-la-hire (c), the polar of $T$ passes through $C$ and $D$, so it is the line $CD$, and $P$ lies on it. By @prop:plh-la-hire (b), $T$ lies on the polar of $P$.

If $CD$ is a diameter, the line is $OP$. The tangents at $C$ and $D$ are perpendicular to $OP$, and so is the polar of $P$. So the tangents are parallel and do not meet. The polar of $P$ is parallel to both, or equal to one of them when $P$ is $C$ or $D$.
:::

::: solution exr:plh-harmonic-apollonius
By @eq:plh-harmonic-sides, $\lvert BA \rvert / \lvert BC \rvert = \lvert DA \rvert / \lvert DC \rvert = k$, with $k \ne 1$. By @prop:plh-apollonius (a), $B$ and $D$ both lie on the circle of Apollonius $\sigma$ of $A$ and $C$ with the ratio $k$. Only this circle of Apollonius passes through $B$, since $B$ fixes the ratio.

By @def:plh-apollonius, $\sigma$ has a diameter $C_1 D_1$ with $(A, C; C_1, D_1) = -1$. By @eq:plh-swaps, $(C_1, D_1; A, C) = -1$. Now @prop:plh-midpoint, for the segment $C_1 D_1$, shows that $\sigma$ is orthogonal to each circle through $A$ and $C$, and $\Gamma$ is one of them.
:::

::: solution exr:plh-gergonne
Let $\omega$ be the incircle. The tangents from $A$ touch it at $E$ and $F$, so $EF$ is the polar of $A$ (@prop:plh-la-hire (c)). $EF \nparallel BC$, since $\lvert AB \rvert \ne \lvert AC \rvert$. The point $T$ lies on the tangent $BC$ and is not $D$, so it is outside $\omega$. By @prop:plh-la-hire (b) and (c), the polar of $T$ passes through $A$ and $D$. So it is the line $AD$.

The line $TEF$ meets $AD$ at a point $Q$. By @thm:plh-polar-harmonic, $(E, F; T, Q) = -1$; the case $\infty$ would make the outside point $T$ the midpoint of $EF$. Project from $A$ onto $BC$: $E$, $F$, $T$, $Q$ go to $C$, $B$, $T$, $D$. By @thm:plh-perspectivity, $(C, B; T, D) = -1$, so $(B, C; D, T) = -1$.
:::

::: solution exr:plh-polar-h
Let $\sigma$ be the circle with the diameter $BC$ and the centre $M$. It passes through $E$ and $F$ (@cor:cir-semicircle). Apply @lem:plh-diagonal-polar to the points $B$, $F$, $E$, $C$ of $\sigma$ in place of $A$, $B$, $C$, $D$. Then $BF \cap EC = A$, $BC \cap FE = T$ and $BE \cap FC = H$. So the polar of $A$ is the line $TH$, and $TH \perp MA$ by @def:plh-polar.

Also $AH \perp MT$, since $AH$ is the altitude to $BC$. So $H$ lies on two altitudes of the triangle $AMT$, and it is the orthocentre of $AMT$. Then $MH$ is the third altitude, and $MH \perp AT$.
:::

::: solution exr:plh-butterfly
The lines $AP$, $AQ$, $AD$, $AB$ meet $PQ$ at $P$, $Q$, $X$, $M$. By @thm:plh-perspectivity and @prop:plh-circle (a), $(P, Q; X, M) = (P, Q; D, B)_\Gamma$. The lines $CP$, $CQ$, $CD$, $CB$ meet $PQ$ at $P$, $Q$, $M$, $Y$, so $(P, Q; M, Y) = (P, Q; D, B)_\Gamma$ too.

Put $M = 0$, $P = -p$, $Q = p$, $X = x$ and $Y = y$ on the line. Then
$$ (P, Q; X, M) = -\frac{x + p}{x - p}, \qquad (P, Q; M, Y) = -\frac{y - p}{y + p} . $$
Equality gives $(x + p)(y + p) = (x - p)(y - p)$, so $2p(x + y) = 0$ and $y = -x$. So $M$ is the midpoint of $XY$.
:::

::: solution exr:plh-imo1990
The line $EC$ is $ED$, and the line $ME$ is $MA$ and $MB$. By @prop:dan-tangent for the circle $DEM$, $\measuredangle(EG, EC) \equiv \measuredangle EMD = \measuredangle BMD = \measuredangle AMD$. By @thm:dan-concyclic, $\measuredangle ECG = \measuredangle DCA \equiv \measuredangle DBM$ and $\measuredangle ECF = \measuredangle DCB \equiv \measuredangle DAM$.

So two directed angles of the triangle $GEC$ are the negatives of two of $DMB$, and the third pair follows by @prop:dan-triangle-sum. By @prop:dan-signed and @thm:law-sines, $\lvert EG \rvert / \lvert CE \rvert = \lvert MD \rvert / \lvert MB \rvert$. In the same way, from $FEC$ and $DMA$, $\lvert EF \rvert / \lvert CE \rvert = \lvert MD \rvert / \lvert MA \rvert$. So
$$ \frac{EG}{EF} = \frac{\lvert MA \rvert}{\lvert MB \rvert} = \frac{t}{1 - t} . $$
:::

::: solution exr:plh-brocard-parallel
The reflection in the $y$-axis exchanges $A$ with $B$ and $C$ with $D$, so it exchanges the lines $AD$ and $BC$, and $AC$ and $BD$. Each pair meets on the axis. On $AD$, the point with $x = 0$ has the parameter $a/(a + c)$ from $A$, and on $AC$ it has $a/(a - c)$ from $A$. So
$$ Q = \left(0, \frac{hc + ak}{a + c}\right), \qquad R = \left(0, \frac{ak - hc}{a - c}\right) . $$
With $a^2 = 1 - h^2$ and $c^2 = 1 - k^2$, $Q \cdot R = \dfrac{a^2 k^2 - h^2 c^2}{a^2 - c^2} = \dfrac{k^2 - h^2}{k^2 - h^2} = 1$. So $Q \ne O$, and $R$ is on the polar of $Q$ by @prop:plh-la-hire (a).
:::

::: hint exr:plh-ruler-tangent-point
Draw $A$, $B$, $C$, $D$ on $\omega$. By @lem:plh-diagonal-polar for $U$, $A$, $B$, $C$, the polar of $UA \cap BC$ is the line $XY$, with $X = UC \cap AB$ and $Y = UB \cap AC$. In the same way $U$, $A$, $B$, $D$ give a line $X'Y'$. Both poles lie on $UA$, so both lines pass through the pole $Z$ of $UA$ (@prop:plh-la-hire (b)). Then $Z = XY \cap X'Y'$, and $UZ$ is the tangent at $U$. If two lines that should meet are parallel, choose other points on $\omega$.
:::

::: hint exr:plh-self-polar
The polar of $P$ is $QR$, and it is perpendicular to $OP$, so $O$ is on the altitude from $P$. By @prop:plh-la-hire (a), $P \cdot Q = Q \cdot R = R \cdot P = r^2$. So $(Q - P) \cdot (R - P) = \lvert OP \rvert^2 - r^2$: the angle at $P$ is obtuse exactly when $P$ is inside $\omega$. If no angle is obtuse, write $O = \alpha P + \beta Q + \gamma R$ with $\alpha, \beta, \gamma \ge 0$ and sum $1$, and compute $O \cdot P = 0$ for a contradiction.
:::

::: hint exr:plh-imo2017
First $\measuredangle(KR, KA) \equiv \measuredangle RSJ = \measuredangle TSJ \equiv \measuredangle(AT, AK)$, so $KR \parallel AT$. Let $K^*$ be the reflection of $K$ in $S$. Then $RKTK^*$ is a parallelogram, so $K^*$ lies on $AT$ and $TK \parallel RK^*$. By @prop:dan-tangent, $\measuredangle RAK^* = \measuredangle(\ell, RK) \equiv \measuredangle RSK$, so $A$, $R$, $S$, $K^*$ are concyclic. Then $\measuredangle(TK, TS) = \measuredangle K^*RS \equiv \measuredangle K^*AS = \measuredangle TAS \equiv \measuredangle TJS$. Finish with @prop:dan-tangent.
:::

::: solution exr:plh-imo2010
By @prop:rax-power, $\overline{SA} \cdot \overline{SB} = \lvert SC \rvert^2 > 0$. So $A$ and $B$ lie on one ray from $S$, and they are inverse points in the circle $\sigma$ with the centre $S$ and the radius $\lvert SC \rvert$. Both $P$ and $C$ lie on $\sigma$. By @prop:plh-apollonius (d), $\lvert PA \rvert / \lvert PB \rvert = \lvert SA \rvert / \lvert SC \rvert = \lvert CA \rvert / \lvert CB \rvert$.

The point $P$ is inside $\Gamma$, so $\lvert PA \rvert \lvert PK \rvert = \lvert PC \rvert \lvert PM \rvert$ by @prop:rax-power, and the angles $MPK$ and $CPA$ are vertical. By @thm:smr-sas, the triangles $PMK$ and $PAC$ are similar, and $\lvert MK \rvert = \lvert AC \rvert \lvert PM \rvert / \lvert PA \rvert$. In the same way $\lvert ML \rvert = \lvert BC \rvert \lvert PM \rvert / \lvert PB \rvert$. The ratio of the two is $1$.
:::
