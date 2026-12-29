---
title: Olympiad problems
---

Three olympiad problems close the chapter. The first one uses the touching circles of @sec:hmt-two-circles. The second one uses the two triangles with parallel sides of @sec:hmt-homothety. The third one uses a rotation and the circles of @sec:hmt-spiral. @fig:hmt-opening shows the contact of the first one, and @fig:hmt-olympiad shows the last two figures.

::: figure fig:hmt-olympiad {fig=g24-hmt-olympiad width=0.95}
(a) @ex:hmt-imo1982: the triangles $M_1M_2M_3$ and $S_1S_2S_3$ have parallel sides, and the lines $M_iS_i$ meet at the centre $Z$ of a homothety. (b) @ex:hmt-imo2005: the circles $PQR$ pass through the centre $O$ of the rotation that takes $B$ to $D$ and $C$ to $A$.
:::

## Problem 4 of 1978

::: example ex:hmt-imo1978 (IMO 1978, Problem 4)
In the triangle $ABC$, $\lvert AB \rvert = \lvert AC \rvert$. A circle touches the circumcircle of $ABC$ from inside, and it touches the sides $AB$ and $AC$ at $P$ and $Q$. Prove that the midpoint of the segment $PQ$ is the incentre of $ABC$.
:::

This is the fourth problem of the olympiad in Bucharest [@imo1978, Problem 4]. In an isosceles triangle the circles have their centres on one line, and the point of contact lies on it. So we can compute along this line how far the incentre and the midpoint of $PQ$ are from $A$.

::: proof
Let $\Gamma$ be the circumcircle, with the centre $O$ and the radius $R$, and let $\omega$ have the centre $K$ and the radius $\rho < R$. Let $\alpha = \tfrac12 \angle A$, and let $\ell$ be the bisector of the angle at $A$. By @prop:iso-apex-line, $\ell$ is the perpendicular bisector of $BC$, so $O$ is on $\ell$.

*The centre $K$ is on $\ell$.* Take axes with $A$ at the origin and $\ell$ as the $x$-axis, so that $u = (\cos\alpha, \sin\alpha)$ and $v = (\cos\alpha, -\sin\alpha)$ point along $AB$ and $AC$. Let $K = (x, y)$. The feet $P = (K \cdot u)u$ and $Q = (K \cdot v)v$ are on the sides, so $K \cdot u \ge 0$ and $K \cdot v \ge 0$. The distances $\lvert x\sin\alpha - y\cos\alpha \rvert$ and $\lvert x\sin\alpha + y\cos\alpha \rvert$ from $K$ to the two lines are both $\rho$, so $xy = 0$. If $x = 0$, then $K \cdot u = -K \cdot v$, both are $0$, and $K = A$ and $\rho = 0$, which is false. So $y = 0$ and $x > 0$. Then $\rho = x\sin\alpha$, and the midpoint $M$ of $PQ$ is $(x\cos^2\alpha, 0)$.

*The point of contact.* Also $K \ne O$, because concentric circles with different radii have no common point. Let $\omega$ touch $\Gamma$ at $T$. By @prop:hmt-tangent-circles, $\lvert OK \rvert = R - \rho$ and $T$ is the outer centre of similitude. By @prop:hmt-two-circles (b), $T - O = \tfrac{R}{R - \rho}(K - O)$, so $T$ is on $\ell$, and $K$ lies between $O$ and $T$ with $\lvert KT \rvert = \rho$. Here $T \ne A$: otherwise the line $AB$ passes through the point $A$ of $\omega$, and it is not the common tangent at $A$, which is perpendicular to $\ell$. Then $AB$ meets $\omega$ twice, but it touches $\omega$. So $T$ is the second point of $\Gamma$ on $\ell$, and $AT$ is a diameter. As $K$ is between $A$ and $T$, $x = \lvert AK \rvert = 2R - \rho$. So $x(1 + \sin\alpha) = 2R$, and
$$ \lvert AM \rvert = x\cos^2\alpha = \frac{2R (1 - \sin\alpha)(1 + \sin\alpha)}{1 + \sin\alpha} = 2R(1 - \sin\alpha) . $$

*The incentre.* By @thm:cyq-arc-midpoint, the line $AI = \ell$ meets $\Gamma$ again at the point $L$ of that theorem, so $L = T$, and $\lvert TI \rvert = \lvert TB \rvert$. The angle $ABT$ is right (@cor:cir-semicircle), so $\lvert TB \rvert = 2R \sin\alpha$. The point $I$ is inside the triangle and $T$ is on the other side of $BC$, so $\lvert AI \rvert = 2R - 2R\sin\alpha = \lvert AM \rvert$. The points $I$ and $M$ are on the ray from $A$ through $T$, so $M = I$.
:::

## Problem 2 of 1982

::: example ex:hmt-imo1982 (IMO 1982, Problem 2)
The three sides of the triangle $A_1A_2A_3$ have different lengths, and $a_i$ is the side opposite $A_i$. For $i = 1, 2, 3$, let $M_i$ be the midpoint of $a_i$, and let $T_i$ be the point where the incircle touches $a_i$. Let $S_i$ be the reflection of $T_i$ in the bisector of the angle at $A_i$. Prove that the lines $M_1S_1$, $M_2S_2$ and $M_3S_3$ pass through one point.
:::

This is the second problem of the olympiad in Budapest [@imo1982, Problem 2]. Three lines through matching vertices of two triangles meet at one point when a homothety joins the triangles. So we show that $M_1M_2M_3$ and $S_1S_2S_3$ have parallel sides.

::: proof
Put the incentre $I$ at $0$ and take the inradius $r$ as the unit of length. Then $T_i$ has a number $\tau_i$ with $\lvert \tau_i \rvert = 1$. A tangent is perpendicular to its radius (@thm:cir-tangent-radius), and no two side lines are parallel, so $\tau_j \ne -\tau_k$ for $j \ne k$.

*The points $S_i$.* By @prop:tcc-tangent-lengths, $A_1$ is equally far from $T_2$ and $T_3$, and so is $I$. So the bisector $A_1I$ is the perpendicular bisector of $T_2T_3$, and the reflection $\sigma$ in it swaps $T_2$ and $T_3$. The line $A_1I$ passes through $I = 0$, so it contains a number $p$ with $\lvert p \rvert = 1$. The rotation $z \mapsto z/p$ (@prop:polar-rotate-about) takes this line to the real axis, and the reflection in the real axis is $z \mapsto \bar z$. So $\sigma(z) = p\,\overline{(z/p)} = p^2 \bar z$, as $\bar p = 1/p$. From $\sigma(\tau_2) = \tau_3$ we get $p^2 = \tau_2\tau_3$, so $S_1$ has the number $s_1 = \tau_2\tau_3\bar\tau_1 = \tau_2\tau_3/\tau_1$. In the same way $s_2 = \tau_1\tau_3/\tau_2$ and $s_3 = \tau_1\tau_2/\tau_3$. These points lie on the incircle.

*Parallel sides.* Put $v = \tau_3/\tau_2$, so $\lvert v \rvert = 1$ and $v \ne \pm 1$. Then
$$ \frac{s_2 - s_3}{\tau_1} = \frac{\tau_3}{\tau_2} - \frac{\tau_2}{\tau_3} = v - \bar v , $$
a number $2i \operatorname{Im} v \ne 0$ on the imaginary axis. So $S_2 \ne S_3$ and $S_2S_3 \perp IT_1$ by @eq:hmt-arg, and $S_2S_3$ is parallel to the side line $a_1$. By @prop:hmt-euler-nine (a), $M_2M_3$ is parallel to $a_1$ too. The same holds for the other sides.

*The homothety.* The three points $S_i$ are different points of a circle, so they form a triangle. By @thm:hmt-parallel-triangles, a homothety or a translation $f$ takes $M_i$ to $S_i$ for each $i$. It takes the nine-point circle, with the radius $\tfrac12 R$ (@thm:tcc-nine-point), to the incircle. If $f$ were a translation, then $r = \tfrac12 R$, and the triangle would be equilateral by @thm:tcc-euler-relation (c). So $f$ is a homothety with a centre $Z$. If $M_1 = S_1$, then $S_1$ is a point of the incircle on $a_1$, so $S_1 = T_1 = M_1$. Then $\lvert A_2T_1 \rvert = \lvert A_3T_1 \rvert$, and $a_3 = a_2$ by @prop:tcc-tangent-lengths, which is false. So $M_i \ne S_i$ for each $i$, and the three lines $M_iS_i$ pass through $Z$ by @thm:hmt-parallel-triangles (b).
:::

## Problem 5 of 2005

::: example ex:hmt-imo2005 (IMO 2005, Problem 5)
Let $ABCD$ be a fixed convex quadrilateral with $\lvert BC \rvert = \lvert DA \rvert$, and $BC$ not parallel to $DA$. Two variable points $E$ and $F$ lie on the sides $BC$ and $DA$ and satisfy $\lvert BE \rvert = \lvert DF \rvert$. The lines $AC$ and $BD$ meet at $P$, the lines $BD$ and $EF$ meet at $Q$, and the lines $EF$ and $AC$ meet at $R$. Prove that the circumcircles of the triangles $PQR$, as $E$ and $F$ vary, have a common point other than $P$.
:::

This is the fifth problem of the olympiad in Mérida [@imo2005, Problem 5]. The triangle $PQR$ must exist, so $E \ne B, C$. The proof shows that this is enough. The equal sides $BC$ and $DA$ suggest the rotation that takes $B$ to $D$ and $C$ to $A$. It takes $E$ to $F$ for every position of $E$, and its centre does not move, so we expect the common point there.

::: proof
*The rotation.* Put $w = (a - d)/(c - b)$. Then $\lvert w \rvert = 1$, and $w$ is not real, because the lines $BC$ and $DA$ are neither parallel nor equal. By @thm:hmt-spiral-centre (a), the rotation $f(z) = o + w(z - o)$ takes $B$ to $D$ and $C$ to $A$. Its centre $O$ depends only on $ABCD$. Write $e = b + t(c - b)$ with $0 < t < 1$. Then $f(e) = d + t(a - d)$ is the point of the side $DA$ at the distance $t\lvert BC \rvert = \lvert BE \rvert$ from $D$, so $f(E) = F$.

*The triangle exists.* If $E = B$, then $F = D$ and $EF$ is the line $BD$. If $E = C$, then $EF$ is the line $AC$. So we need $0 < t < 1$. Write $f$ for the number of $F$ too. Then $f - e = (1 - t)(d - b) + t(a - c)$, and the diagonals are not parallel, so $EF$ is parallel to neither diagonal. Put $P$ at $0$, so that $d = -mb$ and $c = -na$ with $m, n > 0$. The numbers $a$ and $b$ are not parallel vectors, so $e = (1 - t)b - tna$ and $f = ta - (1 - t)mb$ are parallel exactly when $t(1 - t)(1 - mn) = 0$. If $mn = 1$, then $d - a = m(c - b)$, and $DA \parallel BC$, which is false. So $EF$ does not pass through $P$.

*Where $O$ is not.* If $O$ were on $BD$, then $\lvert OB \rvert = \lvert OD \rvert$ would make $O$ the midpoint of $BD$, and $w = -1$. So $O$ is not on $BD$, and in the same way not on $AC$ or $EF$. In particular $O \ne P, Q, R$, and $O$ is not $B$, $C$ or $E$.

*Three circles.* The map $f$ takes $B$, $E$ to $D$, $F$, and the lines $BD$ and $EF$ meet only at $Q$. So $O$ is not on $BC$, by @prop:hmt-second-spiral (b). The lines $BD$ and $EF$ meet $BC$ at $B$ and $E$, and they meet $DA$ at $D$ and $F$. As $B \ne E$ and $D \ne F$, the point $Q$ is not one of $B$, $E$, $D$, $F$. So $O$ is on the circle $QBE$ by @prop:hmt-second-spiral (b). In the same way, $f$ takes $B$, $C$ to $D$, $A$, so $O$ is on the circle $PBC$. It takes $E$, $C$ to $F$, $A$, so $O$ is on the circle $REC$.

*The chase.* By @thm:dan-concyclic on these three circles,
$$ \measuredangle(OQ, BD) \equiv \measuredangle(OE, BC), \qquad \measuredangle(OP, BD) \equiv \measuredangle(OC, BC), \qquad \measuredangle EOC \equiv \measuredangle(EF, AC) . $$
So $\measuredangle QOP \equiv \measuredangle(OE, BC) + \measuredangle(BC, OC) \equiv \measuredangle(EF, AC) = \measuredangle QRP$. The point $O$ is not on $BC$, $BD$, $AC$ or $EF$, and $P$, $Q$, $R$ are not collinear, so the conditions of @thm:dan-concyclic hold each time. So $O$ is on the circle $PQR$, and all these circles pass through $O \ne P$.
:::
