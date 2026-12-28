---
title: Isogonal conjugates and the symmedian
---

In Ceva's theorem in sines, exchange at each vertex the two angles. The product of @eq:lgt-sine-ceva becomes its inverse, so it is $1$ again. So the reflections in the bisectors of three cevians through a point inside pass through one point. This section proves the same for every point off the side lines, with directed angles.

## Isogonal lines

::: definition def:lgt-isogonal (Isogonal line) {lean="none: G24 writes no Lean; the isogonal line is the image of a line under a reflection"}
Let $\ell$ be a line through the vertex $A$ of the triangle $ABC$. The *isogonal line* of $\ell$ at $A$ is the reflection $\ell'$ of $\ell$ in the bisector of the angle $BAC$.
:::

Let the lines $AB$, $AC$, $\ell$ have the angles of inclination $\beta$, $\gamma$, $t$, and let the bisector have the angle $\lambda$. The reflection in the bisector maps the line $AB$ to the line $AC$, so $2\lambda - \beta \equiv \gamma$ by @prop:dan-reflection (a). Then $\ell'$ has the angle $2\lambda - t \equiv \beta + \gamma - t$. The bisector of the exterior angle has the angle $\lambda + 90^\circ$ and gives the same line. In directed angles, $\ell'$ is the only line through $A$ with
$$ \measuredangle(AB, \ell') \equiv \measuredangle(\ell, AC) . $$ {#eq:lgt-isogonal}
The isogonal line of $\ell'$ is $\ell$, the isogonal line of $AB$ is $AC$, and the bisector is its own isogonal line.

::: theorem thm:lgt-isogonal (Isogonal conjugates) {lean="none: G24 writes no Lean; the proof uses the reflections of the point in the side lines"}
Let $P$ be a point off the side lines of the triangle $ABC$, with the circumcircle $\Gamma$. Let $\ell_A$, $\ell_B$, $\ell_C$ be the isogonal lines of $AP$, $BP$, $CP$ at $A$, $B$, $C$.

(a) If $P$ is not on $\Gamma$, then $\ell_A$, $\ell_B$, $\ell_C$ pass through one point $P^*$. This point is off the side lines and off $\Gamma$, and $(P^*)^* = P$.

(b) If $P$ is on $\Gamma$, then $\ell_A$, $\ell_B$, $\ell_C$ are parallel.
:::

The point $P^*$ is the **isogonal conjugate** of $P$. @fig:lgt-isogonal (a) shows a point and its conjugate.

::: figure fig:lgt-isogonal {fig=g24-lgt-isogonal width=1.0}
(a) A point $P$ and its isogonal conjugate $P^*$. At each vertex the lines to $P$ and to $P^*$ make equal angles with the two sides. (b) The orthocentre $H$ and the circumcentre $O$: the altitude from $A$ and the line $AO$ make equal angles with $AB$ and $AC$.
:::

::: proof
Let $P_a'$, $P_b'$, $P_c'$ be the reflections of $P$ in the lines $BC$, $CA$, $AB$, and $P_a$, $P_b$, $P_c$ the feet of the perpendiculars. Then $P_a' = 2P_a - P$, and so on.

*The three reflections are different.* If $P_b' = P_c'$, then $P_b = P_c$. This point is on $CA$ and $AB$, so it is $A$, and $PA$ is perpendicular to both $CA$ and $AB$. This is impossible. The other pairs are the same.

*The line $\ell_A$ is the perpendicular bisector of $P_b' P_c'$.* Write $\mathbf{e}(\theta) = (\cos \theta, \sin \theta)$, the vector that @lem:dan-direction calls $P(\theta)$, and $P = A + r\,\mathbf{e}(t)$ with $r = \lvert AP \rvert$. By the proof of @prop:dan-reflection (a), the reflection in a line through $A$ with the angle $\mu$ maps $A + r\,\mathbf{e}(\theta)$ to $A + r\,\mathbf{e}(2\mu - \theta)$. With $\beta$ and $\gamma$ as above, $P_c' = A + r\,\mathbf{e}(2\beta - t)$ and $P_b' = A + r\,\mathbf{e}(2\gamma - t)$. The reflection in $\ell_A$, with $\mu = \beta + \gamma - t$, maps $P_c'$ to $P_b'$. Each point of its mirror is equally far from $P_c'$ and $P_b'$, so the mirror is their perpendicular bisector. The same holds at $B$ and $C$.

*Collinear or not.* The vectors $P_b' - P_a'$ and $P_c' - P_a'$ are twice $P_b - P_a$ and $P_c - P_a$. So the reflections are collinear exactly when the feet are, that is, exactly when $P$ is on $\Gamma$ (@thm:tcc-simson).

(a) If $P$ is not on $\Gamma$, the perpendicular bisectors of the triangle $P_a' P_b' P_c'$ meet at its circumcentre $P^*$ (@thm:ctr-circumcentre). Suppose that $P^*$ is on the line $AB$. If $P^* \ne A$, then $\ell_A = AB$, so $AP$ is the isogonal line $AC$ of $AB$, and $P$ is on $AC$. If $P^* = A$, then $\ell_B = BA$, and $P$ is on $BC$ in the same way. Both are false, and the other side lines are the same. The isogonal lines of $AP^*$, $BP^*$, $CP^*$ are $AP$, $BP$, $CP$, and they meet at $P$. By (b) for the point $P^*$, it is not on $\Gamma$. So $(P^*)^* = P$.

(b) If $P$ is on $\Gamma$, the three reflections are different points of one line $n$. Their perpendicular bisectors are perpendicular to $n$, so they are parallel.
:::

Let $P$ be inside the triangle. The reflection in the bisector maps the ray $AP$ to a ray inside the angle $BAC$, so $\ell_A$ meets the side $BC$ at an inner point. The first paragraph of this section and @thm:lgt-sine-ceva show that $\ell_A$, $\ell_B$, $\ell_C$ meet at a point inside. So $P$ is not on $\Gamma$ by (b), and $P^*$ is inside. For the incentre $I$ the lines $AI$, $BI$, $CI$ are the bisectors, so $I^* = I$. @exr:lgt-isogonal-parallel proves (b) again with directed angles.

::: example ex:lgt-o-h (The orthocentre and the circumcentre)
Let $O$ be the circumcentre of $ABC$. Prove that the altitude from $A$ and the line $AO$ are isogonal lines at $A$. Deduce that $H^* = O$ when no angle of $ABC$ is a right angle.
:::

*How the figure leads to the idea.* In @fig:lgt-isogonal (b) the angle between $AB$ and the altitude is $90^\circ - \angle B$, and the angle between $AO$ and $AC$ looks the same. The tangent at $A$ is perpendicular to $AO$, and @prop:dan-tangent gives its angle with $AB$.

::: proof
Let $h$ be the altitude from $A$ and $t$ the tangent to $\Gamma$ at $A$. By @prop:dan-laws, with $h \perp BC$,
$$ \measuredangle(h, AC) \equiv \measuredangle(h, BC) + \measuredangle(BC, AC) \equiv 90^\circ + \measuredangle BCA . $$
By @thm:cir-tangent-radius $AO \perp t$, and by @prop:dan-tangent $\measuredangle(t, AB) \equiv \measuredangle ACB$. So
$$ \measuredangle(AB, AO) \equiv \measuredangle(AB, t) + \measuredangle(t, AO) \equiv -\measuredangle ACB + 90^\circ \equiv 90^\circ + \measuredangle BCA . $$
By @eq:lgt-isogonal, $AO$ is the isogonal line of $h$.

Now let no angle be right. Then $O$ is on no side line (@cor:cir-semicircle), so the lines $AO$ and $BO$ meet only at $O$. The point $H$ is off the side lines: if $H$ were on $BC$, then $H$ would be the foot $D$ of $h$. If $D = B$, the angle at $B$ is right (@lem:dan-foot). If $D \ne B$, then $BC = BH \perp CA$, and the angle at $C$ is right. The isogonal lines of $AH$, $BH$, $CH$ are $AO$, $BO$, $CO$, and they are not parallel. By @thm:lgt-isogonal, $H$ is not on $\Gamma$ and $H^* = O$.
:::

In a right triangle with the right angle at $A$, we have $H = A$, a vertex, and $O$ is the midpoint of $BC$. The statement on the lines still holds: the altitude from $A$ and the median $AO$ are isogonal at $A$.

## The symmedian

::: definition def:lgt-symmedian (Symmedian) {lean="none: G24 writes no Lean; the symmedian is an isogonal line"}
The **symmedian** of $ABC$ from $A$ is the isogonal line of the median from $A$.
:::

The centroid $G$ is inside the triangle, so the three symmedians meet at the point $G^*$ inside. This is the *symmedian point*, or the Lemoine point.

::: proposition prop:lgt-symmedian-ratio (The ratio of the symmedian) {lean="none: G24 writes no Lean; the proof is the ratio lemma twice"}
The symmedian from $A$ meets the side $BC$ at a point $S$ between $B$ and $C$, and $\lvert BS \rvert / \lvert SC \rvert = c^2 / b^2$.
:::

::: proof
Let $M$ be the midpoint of $BC$. The reflection in the bisector maps the ray $AB$ to the ray $AC$, so it maps the ray $AM$ inside the angle $BAC$ to a ray inside it. This ray meets the side $BC$ at a point $S$, with $\angle BAS = \angle MAC$ and $\angle SAC = \angle BAM$. By @lem:lgt-ratio and @ex:lgt-median-angles,
$$ \frac{\lvert BS \rvert}{\lvert SC \rvert} = \frac{c \sin \angle MAC}{b \sin \angle BAM} = \frac{c}{b} \cdot \frac{c}{b} . $$
:::

::: proposition prop:lgt-symmedian-tangents (The symmedian and two tangents) {lean="none: G24 writes no Lean; the proof is a computation with coordinates"}
Let $\angle A \ne 90^\circ$. The tangents to $\Gamma$ at $B$ and $C$ meet at a point $T$, and $T$ lies on the symmedian from $A$. If $\angle A < 90^\circ$, then $T$ and $A$ are on opposite sides of $BC$. If $\angle A > 90^\circ$, they are on the same side. If $\angle A = 90^\circ$, the two tangents are parallel to the symmedian.
:::

::: figure fig:lgt-symmedian {fig=g24-lgt-symmedian width=1.0}
The median $AM$, the symmedian $AS$ and the tangents at $B$ and $C$, which meet at $T$ on the symmedian. (a) The angle at $A$ is acute, and $T$ is below $BC$. (b) The angle at $A$ is obtuse, and $T$ is on the side of $A$.
:::

::: proof
Take axes with the origin at the midpoint $M$ of $BC$, so $B = (-m, 0)$ and $C = (m, 0)$, and with $A = (p, q)$, $q > 0$. The centre $O$ is on the perpendicular bisector of $BC$, so $O = (0, k)$. Here $k \ne 0$: if $O$ were on $BC$, then $BC$ would be a diameter, and $\angle A = 90^\circ$ (@cor:cir-semicircle). From $\lvert OA \rvert^2 = \lvert OB \rvert^2$ we get $p^2 + q^2 - 2qk = m^2$.

The tangents at $B$ and $C$ are perpendicular to $OB$ and $OC$ (@thm:cir-tangent-radius). The point $T = (0, -m^2/k)$ lies on both, since $(T - B) \cdot (O - B) = m^2 - m^2 = 0$, and in the same way at $C$. The lines $OB$ and $OC$ are not parallel, so $T$ is the only common point. The line $AT$ meets the $x$-axis at $D = (d, 0)$ with
$$ d = \frac{p m^2}{qk + m^2} , \qquad qk + m^2 = \tfrac12 (p^2 + q^2 + m^2) > 0 . $$
Then $c^2 = (p + m)^2 + q^2 = 2(m^2 + qk + pm)$ and $b^2 = 2(m^2 + qk - pm)$, and
$$ \frac{d + m}{m - d} = \frac{m^2 + qk + pm}{m^2 + qk - pm} = \frac{c^2}{b^2} > 0 . $$
So $D$ is between $B$ and $C$ and cuts $BC$ in the ratio $c^2 : b^2$. By @prop:lgt-symmedian-ratio and @prop:rax-signed-ratio, $D = S$, so $T$ is on the line $AS$.

The point $O$ is on the side of $A$ exactly when $\angle A < 90^\circ$ (@thm:cir-inscribed). So $k > 0$ when $\angle A < 90^\circ$, and $k < 0$ when $\angle A > 90^\circ$. The point $T$ has the height $-m^2/k$, of the other sign. If $\angle A = 90^\circ$, the tangents at $B$ and $C$ are perpendicular to the diameter $BC$. The median is $AO$, so by @ex:lgt-o-h the symmedian is the altitude, which is also perpendicular to $BC$.
:::

::: check chk:lgt-isogonal
1. Let $P$ be on the bisector of the angle $A$, off the side lines and off $\Gamma$. Prove that $P^*$ is on the same bisector.
2. In the triangle with the sides $a = 14$, $b = 15$, $c = 13$, find $\lvert BS \rvert$ and $\lvert SC \rvert$ for the symmedian from $A$.
3. In @prop:lgt-symmedian-tangents, why is $T$ not equal to $A$?
:::
