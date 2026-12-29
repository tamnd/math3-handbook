---
title: Solutions
---

## Check yourself

::: answer chk:ivc-map
1. $\lvert OP' \rvert = 36/4 = 9$. As $9 > 6$, the point $P'$ is outside $\Gamma$.
2. The point $(3, 4)$ has $\lvert P \rvert = 5 = k$, so it is its own image. For $(1, 2)$, $\lvert P \rvert^2 = 5$, and the image is $\tfrac{25}{5}(1, 2) = (5, 10)$.
3. The point $A'$ is on the ray $OA$ with $\lvert OA' \rvert = 16/2 = 8$, and $B'$ is on the ray $OB$ with $\lvert OB' \rvert = 16/8 = 2$. The angle $A'OB'$ is right, so $\lvert A'B' \rvert = \sqrt{64 + 4} = 2\sqrt{17}$. The formula gives $16 \lvert AB \rvert / (2 \cdot 8) = \lvert AB \rvert = \sqrt{4 + 64}$, the same number.
4. Let the tangent meet the line $OP$ at $X$. The triangle $OTX$ has the right angle at $T$, so its angle at $O$ is acute. If $X$ were on the opposite ray, this angle would be $180^\circ - \angle POT$, which is obtuse.
:::

::: answer chk:ivc-circles
1. The foot of the perpendicular from $O$ is $A = (2, 0)$, and $A' = (2, 0)$ as $\lvert OA \rvert = k$. The image is the circle with the diameter $OA'$, with the centre $(1, 0)$ and the radius $1$. The point $O$ is missing.
2. Here $\operatorname{pow}(P, \omega) = -1$, $p = 24$ and $\lvert OP \rvert = 5$, so the right side is $256 \cdot (-1)/(24 \cdot 25) = -\tfrac{32}{75}$. The image $P' = (\tfrac{16}{5}, 0)$ has the power $(\tfrac{16}{5} - \tfrac{10}{3})^2 - \tfrac49 = \tfrac{4}{225} - \tfrac{100}{225} = -\tfrac{32}{75}$ for $\omega'$.
3. By @thm:ivc-line-circle (d) with $P = O$, the image is the circle with the centre $O$ and the radius $36/3 = 12$.
4. No. By @thm:ivc-line-circle (d) the image is the circle $h(\omega)$.
:::

::: answer chk:ivc-angles
1. The line passes through $O$, so its image is the line itself, by @thm:ivc-line-circle (a). The circle goes to a line parallel to its tangent at $O$, by (c). By @prop:ivc-tangent (b) the two images are two different parallel lines.
2. By @thm:ivc-orthogonal (a) such a circle is orthogonal to $\Gamma$. By @prop:rax-orthogonal its radius $\rho$ has $25 = 9 + \rho^2$, so $\rho = 4$. There is exactly one such circle.
3. For $\omega_1$: $\lvert (5, 0) - (0, 0) \rvert^2 = 25 = 3^2 + 4^2$. For $\omega_2$: $(5 - \tfrac74)^2 = \tfrac{169}{16} = 9 + \tfrac{25}{16}$. So @prop:rax-orthogonal gives both.
4. Yes. The reflection in the line of the centres keeps both circles and swaps the two common points. It keeps right angles, so it takes the perpendicular tangents at $X$ to perpendicular tangents at the second point.
:::

::: answer chk:ivc-uses
1. Both sides are $2$: $\lvert AC \rvert \lvert BD \rvert = \sqrt2 \cdot \sqrt2$ and $\lvert AB \rvert \lvert CD \rvert + \lvert AD \rvert \lvert BC \rvert = 1 + 1$. The images are $A' = (1, 0)$, $B' = (\tfrac12, \tfrac12)$ and $C' = (0, 1)$, and $B'$ is the midpoint of $A'C'$.
2. The point $D$ is the centre of the inversion, and it has no image. Also the proof divides by $\lvert DA \rvert$, $\lvert DB \rvert$ and $\lvert DC \rvert$.
3. $\rho = (3 - 1)/2 = 1$, $d = (3 + 1)/2 = 2$, and $\sin \alpha = \tfrac12$, so $\alpha = 30^\circ$.
4. We need $2n \cdot 72^\circ = 360^\circ m$, that is $2n = 5m$. The circles of a chain are different, so $n$ is the smallest solution, $n = 5$ with $m = 2$: five circles that go twice round $O$.
:::

::: answer chk:ivc-vertex
1. Here $s = \tfrac{15}{2}$ and $bc = 30$. So $\lvert AK \rvert = 30/\tfrac{15}{2} = 4$ and $\lvert AK^* \rvert = 30/\tfrac72 = \tfrac{60}{7}$.
2. The point $N$ is on $\Gamma$ and on the bisector. The map $\Phi$ keeps the bisector and takes $\Gamma$ without $A$ to the line $BC$. So $\Phi(N) = D$, and $\lvert AD \rvert \lvert AN \rvert = bc$.
3. The inversion takes $B$ to the point of the ray $AB$ at the distance $bc/c = b$ from $A$. This point is not $C$, because $C$ is not on the ray $AB$. The reflection then moves it to the point of the ray $AC$ at the distance $b$, which is $C$.
4. The excircle opposite $B$ touches the line $AB$ on the ray from $A$ away from $B$, at the distance $s - c$ from $A$. The image circle touches the ray $AB$ itself.
:::

::: answer chk:ivc-olympiad
1. For $P$ outside, $P$ may lie on the other side of $AB$ or $AC$. Then the triples change their senses, and the two directed differences need not be equal. Also $P$ may lie on $\Gamma$, and then $P'$, $B'$, $C'$ are on a line.
2. The point $H$ is between $A$ and $F$, so $F$ is on the ray opposite to $HA$. The inversion takes $A$ to the point of the ray $HA$ at the distance $k^2/\lvert HA \rvert = \lvert HF \rvert$. The half turn takes this point to $F$.
3. Let $B_1$ and $C_1$ be the feet of the altitudes from $B$ and $C$. The triangle is acute, so $H$ is between $B$ and $B_1$, and between $C$ and $C_1$. By @ex:rax-orthocentre, where the foot from $A$ is called $D$, the products $\lvert HB \rvert \lvert HB_1 \rvert$, $\lvert HC \rvert \lvert HC_1 \rvert$ and $\lvert HA \rvert \lvert HF \rvert$ are equal. So $\Phi(B) = B_1$ and $\Phi(C) = C_1$, as in answer 2.
:::

## Solutions to the exercises

::: solution exr:ivc-ratio
Apply @eq:ivc-distance to $X$ and $A$. As $X' = X$ and $\lvert OX \rvert = k$, we get $\lvert XA' \rvert = k^2 \lvert XA \rvert / (k \lvert OA \rvert) = k \lvert XA \rvert / \lvert OA \rvert$. Here $\lvert XA \rvert \ne 0$, because $A$ is not on $\Gamma$. Divide, and get $\lvert XA \rvert / \lvert XA' \rvert = \lvert OA \rvert / k$. For $k = 3$ and $\lvert OA \rvert = 1$, every point of $\Gamma$ is three times as far from $A'$ as from $A$.
:::

::: solution exr:ivc-coordinates
The point $Q = k^2 P / \lvert P \rvert^2$ is $tP$ with $t = k^2/\lvert P \rvert^2 > 0$, so it is on the ray $OP$. Also $\lvert OQ \rvert = t \lvert P \rvert = k^2 / \lvert OP \rvert$. So $Q$ satisfies @eq:ivc-product, and $Q = P'$ by @def:ivc-inversion.
:::

::: solution exr:ivc-images
Here $k^2 = 4$. The foot of the perpendicular from $O$ to $y = 1$ is $(0, 1)$, with the image $(0, 4)$. By @thm:ivc-line-circle (b), the image of $y = 1$ is the circle with the centre $(0, 2)$ and the radius $2$, without $O$. The line $y = x$ passes through $O$, so its image is the same line without $O$, by (a).

The circle with the centre $(1, 0)$ passes through $O$, and $OB$ with $B = (2, 0)$ is a diameter. As $B' = B$, its image is the line $x = 2$, by (c). The circle with the centre $(3, 0)$ has $p = 9 - 1 = 8$ and $\lambda = \tfrac12$. By (d), its image has the centre $(\tfrac32, 0)$ and the radius $\tfrac48 = \tfrac12$. As a test, $(2, 0)$ stays and $(4, 0)$ goes to $(1, 0)$.
:::

::: solution exr:ivc-compass
Take $O$ as the origin and $P = (d, 0)$ with $d > k/2$. A common point $(x, y)$ of the two circles has $x^2 + y^2 = k^2$ and $(x - d)^2 + y^2 = d^2$. Subtract, and get $x = k^2/(2d)$. This is less than $k$, so there are two points $X$ and $Y$ with this $x$ and $y = \pm\sqrt{k^2 - x^2} \ne 0$.

The reflection in the line $XY$ of the two centres keeps the circles with the centres $X$ and $Y$ through $O$. So it takes their common point $O$ to a second common point, the mirror image of $O$ in $XY$. That point is $(2x, 0) = (k^2/d, 0)$, which is $P'$ by @exr:ivc-coordinates.
:::

::: solution exr:ivc-similar-triangles
By @eq:ivc-distance,
$$ \frac{\lvert B'C' \rvert}{\lvert BC \rvert} = \frac{k^2}{\lvert OB \rvert \lvert OC \rvert}, \qquad \frac{\lvert C'A' \rvert}{\lvert CA \rvert} = \frac{k^2}{\lvert OC \rvert \lvert OA \rvert}, \qquad \frac{\lvert A'B' \rvert}{\lvert AB \rvert} = \frac{k^2}{\lvert OA \rvert \lvert OB \rvert} . $$
If the triangles are similar in this order, the three ratios are equal. The first two give $\lvert OB \rvert = \lvert OA \rvert$, and the last two give $\lvert OC \rvert = \lvert OB \rvert$. So $O$ is the circumcentre. Conversely, if $\lvert OA \rvert = \lvert OB \rvert = \lvert OC \rvert = R$, the three ratios are all $k^2/R^2$. Then $A'B'C'$ is a triangle with the sides proportional to those of $ABC$, and the two triangles are similar by @thm:smr-sss.
:::

::: solution exr:ivc-through-point
Let $\sigma$ be a circle through $A$, and invert in $\omega$. If $\sigma$ is orthogonal to $\omega$, then $\sigma$ is its own image by @thm:ivc-orthogonal (a), so it contains $A'$. Conversely, let $\sigma$ pass through $A'$. As $A$ is not on $\omega$, $A' \ne A$, and @thm:ivc-orthogonal (b) shows that $\sigma$ is orthogonal to $\omega$.
:::

::: solution exr:ivc-chain-ratio
In the proof of @thm:ivc-steiner, $\sin\alpha = (R - r)/(R + r)$ with $0^\circ < \alpha < 90^\circ$. A chain of $n$ circles that closes and goes $m$ times round has $2n\alpha = 360^\circ m$, so $\alpha = 180^\circ m/n$ and $\sin\alpha = s$. Solve $(R - r)/(R + r) = s$ for $R/r$, and get $R/r = (1 + s)/(1 - s)$.

Conversely, let $R/r = (1 + s)/(1 - s)$. Then $\sin\alpha = s$. As $n \ge 2m + 1$, the angle $180^\circ m/n$ is between $0^\circ$ and $90^\circ$, so $\alpha = 180^\circ m/n$. For $0 < j < n$, the angle $2j\alpha = 360^\circ jm/n$ is not a multiple of $360^\circ$, because $n$ does not divide $jm$. So the proof of @thm:ivc-steiner gives $n$ different circles, and they close as $2n\alpha = 360^\circ m$. For $n = 6$ and $m = 1$, $s = \tfrac12$ and $R/r = 3$.
:::

::: solution exr:ivc-incircle-image
The incircle touches $AB$ and $AC$ at $F$ and $E$, with $\lvert AE \rvert = \lvert AF \rvert = s - a$ by @prop:tcc-tangent-lengths. So $\operatorname{pow}(A, \text{incircle}) = (s - a)^2$ by @prop:rax-power, and $A$ is outside the incircle. By @prop:ivc-power-circle the inversion with the radius $s - a$ keeps the incircle.

The line $BC$ does not pass through $A$, so its image is a circle through $A$ without $A$, by @thm:ivc-line-circle (b). The line $BC$ touches the incircle at $D \ne A$. By @prop:ivc-tangent (a), the image circle touches the incircle at $D'$.
:::

::: solution exr:ivc-circumcentre-image
Let $\iota$ be the inversion at $A$ with $k^2 = bc$, and $\sigma$ the reflection in the bisector, so that $\Phi = \sigma \circ \iota$. Let $A_1$ be the point of $\Gamma$ with the diameter $AA_1$. By @thm:ivc-line-circle (c), $\iota$ takes $\Gamma$ to the line $\ell_0$ through $\iota(A_1)$ perpendicular to $AO$. Here $\lvert A\iota(A_1) \rvert = bc/(2R)$ and $\lvert A\iota(O) \rvert = bc/R$, on the same ray. So $\iota(A_1)$ is the midpoint of $A\iota(O)$, and $\iota(O)$ is the mirror image of $A$ in $\ell_0$.

By @prop:ivc-root-bc (b), $\Phi$ takes $\Gamma$ without $A$ to the line $BC$, so $\sigma(\ell_0) = BC$. The reflection $\sigma$ fixes $A$, and it takes mirror images in $\ell_0$ to mirror images in $\sigma(\ell_0)$. So $\Phi(O) = \sigma(\iota(O))$ is the mirror image of $A$ in $BC$. So the line $\sigma(AO)$ passes through $A$ and through $\Phi(O) \ne A$, and it is the altitude from $A$.
:::

::: solution exr:ivc-pedal
The point $P$ is not on $\Gamma$, so it differs from $A$, $B$ and $C$. By @eq:ivc-distance and @prop:tcc-pedal-sides,
$$ \lvert B'C' \rvert = \frac{k^2 a}{\lvert PB \rvert \lvert PC \rvert} = \frac{2R k^2}{\lvert PA \rvert \lvert PB \rvert \lvert PC \rvert} \cdot \frac{a \lvert PA \rvert}{2R} = \frac{2R k^2}{\lvert PA \rvert \lvert PB \rvert \lvert PC \rvert} \, \lvert P_b P_c \rvert , $$
and in the same way for the other two sides. The points $A'$, $B'$, $C'$ are not on a line, as otherwise $A$, $B$, $C$, $P$ would lie on one circle or line by @thm:ivc-line-circle. So $A'B'C'$ is a triangle with sides proportional to $\lvert P_b P_c \rvert$, $\lvert P_c P_a \rvert$, $\lvert P_a P_b \rvert$. These lengths then also satisfy the strict triangle inequality, and @thm:smr-sss gives the similarity with $A'$ to $P_a$.
:::

::: solution exr:ivc-right-angle
Let $\omega_1$ and $\omega_2$ be the circles and $\ell$ the line. If $T$ were on $\ell$, then $\ell$ would meet $\omega_1$ at $A$ and $T$, so $T = A$, and in the same way $T = B$. So $T$ is not on $\ell$. Invert at $T$ with any radius. By @prop:ivc-tangent (b), $\omega_1'$ and $\omega_2'$ are two different parallel lines. The image $\ell'$ is a circle through $T$, by @thm:ivc-line-circle (b). By @prop:ivc-tangent (a), $\ell'$ touches $\omega_1'$ at $A'$ and $\omega_2'$ at $B'$.

The radii of $\ell'$ to $A'$ and to $B'$ are perpendicular to the two parallel lines, by @thm:cir-tangent-radius. So they lie on one line through the centre, and $A'B'$ is a diameter of $\ell'$. The point $T$ is on $\ell'$ and differs from $A'$ and $B'$, so $\angle A'TB' = 90^\circ$ by @cor:cir-semicircle. The rays $TA'$ and $TB'$ are the rays $TA$ and $TB$, so $\angle ATB = 90^\circ$.
:::

::: solution exr:ivc-euler
The incircle has the touch points $D$, $E$, $F$ on $BC$, $CA$, $AB$, and it is the circle of inversion. As $\lvert AE \rvert = \lvert AF \rvert$ and $\lvert IE \rvert = \lvert IF \rvert$, the line $AI$ is the perpendicular bisector of $EF$. Let it meet $EF$ at the midpoint $X$. The triangle $IEA$ has the right angle at $E$ (@thm:cir-tangent-radius), and $EX$ is its altitude. The similar triangles $IXE$ and $IEA$ give $\lvert IX \rvert \lvert IA \rvert = \lvert IE \rvert^2 = r^2$, with $X$ on the ray $IA$. So $A' = X$.

In the same way $B'$ and $C'$ are the midpoints of $FD$ and $DE$. The point $I$ is inside the triangle, so inside $\Gamma$ as in @ex:ivc-imo1996, and $\Gamma$ does not pass through $I$. So $\Gamma'$ is the circle through the three midpoints of the sides of $DEF$. The medial triangle of $DEF$ has the sides half as long, so this circle has the radius $r/2$. By @thm:ivc-line-circle (d), the radius is also $r^2 R / \lvert p \rvert$ with $p = \operatorname{pow}(I, \Gamma) = \lvert OI \rvert^2 - R^2 < 0$. So $R^2 - \lvert OI \rvert^2 = 2Rr$.
:::

::: solution exr:ivc-chain-touch-points
If the two given circles have one centre $Z$, do not invert, and read the next lines for the chain itself. Otherwise invert at the limit point $L$ as in the proof of @thm:ivc-steiner. The chain goes to a chain for two circles with one centre $Z$ and the radii $R > r$, and touching at points other than $L$ is kept. There the circles have the radius $\rho = (R - r)/2$, and their centres are at the distance $d = (R + r)/2$ from $Z$. Two neighbours have equal radii, so they touch at the midpoint $T$ of their centres. By @thm:pyt-similar in the triangle $Z T P_1$, $\lvert ZT \rvert^2 = d^2 - \rho^2 = Rr$.

So all the touch points lie on the circle with the centre $Z$ and the radius $\sqrt{Rr}$. The inversion undoes itself, and the touch points of the given chain are the images of these points. The point $L$ is outside the circle with the centre $Z$ and the radius $R$, and $\sqrt{Rr} < R$, so $L$ is not on the circle of the touch points. By @thm:ivc-line-circle (d) its image is a circle.
:::

::: hint exr:ivc-arbelos
Let $\alpha$ and $\beta$ be the circles with the diameters $AC$ and $AB$. They touch at $A$, with the tangent at $A$ perpendicular to $AC$.

First invert at $A$ with any radius. Then $\alpha'$ and $\beta'$ are parallel lines on one side of $A$ (@prop:ivc-tangent (b)), and $\gamma_0'$ is a circle between them that touches both. Suppose that $\gamma_{j-1}'$ is a circle that touches both lines. If $\gamma_j$ passed through $A$, it would touch $\alpha$ and $\beta$ at $A$. Then $\gamma_j'$ would be a line parallel to $\alpha'$ that touches $\gamma_{j-1}'$, so it would be $\alpha'$ or $\beta'$, which is false. So each $\gamma_j'$ is a circle between the two lines, and $A$ is outside it. As in the proof of @thm:ivc-steiner, $A$ is then outside $\gamma_n$.

Now invert at $A$ with $k^2 = \operatorname{pow}(A, \gamma_n)$. Then $\gamma_n$ stays (@prop:ivc-power-circle), and $\alpha'$ and $\beta'$ are two parallel lines perpendicular to $AC$ (@prop:ivc-tangent (b), @thm:ivc-line-circle (c)). Each $\gamma_j'$ touches both lines, so all have the radius $w$, half the distance of the lines, and $w = r_n$.

The circle $\gamma_0$ is symmetric in the line $AC$, and the reflection in $AC$ commutes with the inversion at $A$. So $\gamma_0'$ has its centre on $AC$. The centres of the $\gamma_j'$ lie on the middle line between $\alpha'$ and $\beta'$, and neighbours have centres $2w$ apart. Two circles $\gamma_{j-1}'$ and $\gamma_{j+1}'$ are different, so the centres move in one direction. So the centre of $\gamma_n' = \gamma_n$ has the distance $2nw = 2nr_n$ from $AC$.
:::

::: solution exr:ivc-imo1985
The official text prints $EBN$ in place of $KBN$ [@imo1985]. Let $\omega$ be the circle with the centre $O$ and the radius $\rho$. The point $K$ is between $A$ and $B$, so $B$ is outside $\omega$ by @lem:cir-inside, and $p = \operatorname{pow}(B, \omega) = \lvert BK \rvert \lvert BA \rvert = \lvert BN \rvert \lvert BC \rvert > 0$. Invert at $B$ with $k^2 = p$. By @prop:ivc-power-circle this swaps $K$ and $A$, and $N$ and $C$.

The circle $ABC$ goes to the line $KN$, and the circle $KBN$ goes to the line $AC$. These lines differ, as $K$ is not on $AC$. So $M' = P$ is the common point of $KN$ and $AC$, and $M$ and $P$ lie on one ray from $B$, with $\overline{BM} \cdot \overline{BP} = p$. The line $AC$ meets $\omega$ and the circle $ABC$ at $A$ and $C$, and the line $PB$ meets the circle $ABC$ at $B$ and $M$. By @prop:rax-power for both circles,
$$ \operatorname{pow}(P, \omega) = \overline{PA} \cdot \overline{PC} = \overline{PM} \cdot \overline{PB} . $$

Put a ruler on the line $BP$ with $B$ at $0$, $M$ at $m$ and $P$ at $t \ne 0$. Then $\operatorname{pow}(B, \omega) = mt$, so $\operatorname{pow}(P, \omega) - \operatorname{pow}(B, \omega) = (m - t)(-t) - mt = t^2 - 2mt$. Let the foot of the perpendicular from $O$ to $BP$ be at $f$. By Pythagoras, $\lvert OP \rvert^2 - \lvert OB \rvert^2 = (t - f)^2 - f^2 = t^2 - 2ft$. The left sides are equal, since $\operatorname{pow}(X, \omega) = \lvert OX \rvert^2 - \rho^2$. So $f = m$, and the foot is $M$.

It remains to show $O \ne M$. The points $K$ and $N$ are on the same side of $AC$, so $P$ is not between them, and $P$ is outside $\omega$ by @lem:cir-inside. So $t(t - m) = \operatorname{pow}(P, \omega) > 0$, and also $mt = p > 0$. If $O = M$, then $\rho^2 = \lvert OB \rvert^2 - p = m(m - t) > 0$. But $m$ and $t$ have the same sign, so $t(t - m)$ and $m(m - t)$ cannot both be positive. So $\angle OMB = 90^\circ$.
:::

::: solution exr:ivc-imo1993
Invert at $C$ with $k = 1$. By @eq:ivc-distance, $\lvert A'D' \rvert = \lvert AD \rvert / (\lvert CA \rvert \lvert CD \rvert)$ and $\lvert B'D' \rvert = \lvert BD \rvert / (\lvert CB \rvert \lvert CD \rvert)$. The hypothesis $\lvert AC \rvert \lvert BD \rvert = \lvert AD \rvert \lvert BC \rvert$ gives $\lvert A'D' \rvert = \lvert B'D' \rvert$.

The point $D$ is not on the lines $CA$ and $CB$. By @lem:ivc-similar (b) and @prop:dan-laws, $\measuredangle A'D'C \equiv \measuredangle CAD$ and $\measuredangle CD'B' \equiv \measuredangle DBC$. So $\measuredangle A'D'B' \equiv \measuredangle CAD + \measuredangle DBC$. By @prop:dan-triangle-sum in the triangles $CAD$ and $DBC$, this is $\measuredangle CDA + \measuredangle ACD + \measuredangle DCB + \measuredangle BDC \equiv \measuredangle BDA + \measuredangle ACB$.

Let $A$, $B$, $C$ run clockwise. The point $D$ is on the side of $AB$ where $C$ is, so $B, D, A$ run clockwise and $A, C, B$ run counterclockwise (@lem:dan-orientation). By @prop:dan-signed, $\measuredangle A'D'B' \equiv \angle ADB - \angle ACB = 90^\circ$. The other sense gives $-90^\circ \equiv 90^\circ$.

So $A'D'B'$ is a right isosceles triangle, and $\lvert A'B' \rvert = \sqrt2 \, \lvert A'D' \rvert$. With @eq:ivc-distance this reads $\lvert AB \rvert \lvert CD \rvert = \sqrt2 \, \lvert AD \rvert \lvert BC \rvert = \sqrt2 \, \lvert AC \rvert \lvert BD \rvert$. The ratio is $\sqrt2$.

The circles $ACD$ and $BCD$ pass through $C$. By @thm:ivc-line-circle (c), their images are the lines $A'D'$ and $B'D'$, parallel to their tangents at $C$. These lines are perpendicular, so the tangents are perpendicular too.
:::
