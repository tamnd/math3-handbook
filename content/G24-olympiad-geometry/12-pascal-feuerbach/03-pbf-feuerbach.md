---
title: Feuerbach's theorem
---

In Chapter 9 we found the radical axis of the incircle and the nine-point circle (@prop:bry-incircle-nine-point), but not how the two circles lie. Now an inversion with the centre at the midpoint of a side shows that they touch.

In this section $ABC$ is a triangle with the sides $a$, $b$, $c$, the semiperimeter $s$, the inradius $r$ and the circumradius $R$. Let $M$, $M_b$, $M_c$ be the midpoints of $BC$, $CA$, $AB$. Let $H_a$ be the foot of the altitude from $A$, and let $S$ be the point where the bisector of the angle $A$ meets $BC$. The incircle $\omega$ with the centre $I$ touches $BC$ at $D$. The excircle $\omega_a$ opposite $A$, with the centre $I_a$ and the radius $r_a$, touches $BC$ at $D'$. The nine-point circle $\nu$ has the centre $N$ and the radius $\tfrac12 R$ (@thm:tcc-nine-point). Directed lengths on $BC$ use the direction from $B$ to $C$.

## Four points on a side

::: lemma lem:pbf-foot-bisector (The foot, the bisector and the touch points) {lean="none: G24 writes no Lean; the proof is a computation on a ruler"}
(a) $\overline{MS} = \dfrac{a(c - b)}{2(b + c)}$, $\overline{MH_a} = \dfrac{c^2 - b^2}{2a}$ and $\overline{MD} = -\overline{MD'} = \dfrac{c - b}{2}$.

(b) $\overline{MS} \cdot \overline{MH_a} = \overline{MD}^{\,2} = \bigl( \tfrac12 (b - c) \bigr)^2$.

(c) If $b \ne c$, then $S$, $D$ and $H_a$ lie on one ray from $M$, with $\lvert MS \rvert < \lvert MD \rvert < \lvert MH_a \rvert$, and $D'$ lies on the opposite ray.
:::

::: proof
Put a ruler on $BC$ with $B$ at $0$ and $C$ at $a$, so $M$ is at $\tfrac12 a$. By @thm:smr-angle-bisector, $\lvert BS \rvert / \lvert SC \rvert = c/b$, and $S$ is between $B$ and $C$, so $S$ is at $ac/(b + c)$. Let $H_a$ be at $h$. Pythagoras in the triangles $AH_aB$ and $AH_aC$ gives $\lvert AH_a \rvert^2 = c^2 - h^2 = b^2 - (a - h)^2$, also when $H_a$ is $B$ or $C$. So $h = (a^2 + c^2 - b^2)/(2a)$. By @prop:tcc-touch-points, $D$ is at $s - b$ and $D'$ is at $s - c$. Subtract $\tfrac12 a$ from the four positions to get (a). Then (b) is the product
$$ \frac{a(c - b)}{2(b + c)} \cdot \frac{(c - b)(c + b)}{2a} = \frac{(c - b)^2}{4} . $$
For (c), (a) gives $\overline{MS} = \overline{MD} \cdot a/(b + c)$ and $\overline{MH_a} = \overline{MD} \cdot (b + c)/a$, with $\overline{MD} \ne 0$. By the triangle inequality $a < b + c$, so the first factor is in $(0, 1)$ and the second is larger than $1$. Also $\overline{MD'} = -\overline{MD}$.
:::

For $a = 14$, $b = 15$, $c = 13$ the points $S$, $D$, $H_a$, $D'$ are at $-\tfrac12$, $-1$, $-2$, $1$ from $M$.

## A fourth common tangent

The line $BC$ touches $\omega$ and $\omega_a$. The bisector of the angle $A$ gives a fourth common tangent besides $AB$ and $AC$, which passes through $S$ (@fig:pbf-inversion).

::: lemma lem:pbf-fourth-tangent (The reflected side) {lean="none: G24 writes no Lean; the proof is a chase of directed angles"}
Let $t$ be the reflection of the line $BC$ in the line $AI$, and let $\tau$ be the tangent to $\nu$ at $M$.

(a) The line $t$ touches $\omega$ and $\omega_a$, and it passes through $S$.

(b) $\measuredangle(t, \tau) \equiv 0$, so $t$ and $\tau$ are parallel or equal.
:::

::: proof
(a) Let $\sigma$ be the reflection in $AI$. The centres $I$ and $I_a$ lie on $AI$ (@thm:ctr-incentre, @def:tcc-excircle), so $\sigma$ keeps $\omega$ and $\omega_a$. The line $BC$ touches both circles, so its image $t$ touches both. The point $S$ is on $AI$ and on $BC$, so $S = \sigma(S)$ is on $t$.

(b) The points $M$, $M_b$, $M_c$ are three different points of $\nu$. By @prop:dan-tangent, $\measuredangle(\tau, MM_b) \equiv \measuredangle M M_c M_b$. By @thm:pgm-midpoint, $MM_b \parallel AB$, $M_cM \parallel AC$ and $M_cM_b \parallel BC$, so $\measuredangle(\tau, AB) \equiv \measuredangle(AC, BC)$. The line $AI$ bisects the angle $BAC$, so $\sigma$ exchanges the lines $AB$ and $AC$. By @prop:dan-reflection (b),
$$ \measuredangle(t, AB) = \measuredangle\bigl(\sigma(BC), \sigma(AC)\bigr) \equiv -\measuredangle(BC, AC) \equiv \measuredangle(AC, BC) . $$
The difference of the two results is $\measuredangle(t, \tau) \equiv 0$ (@prop:dan-laws).
:::

::: figure fig:pbf-inversion {fig=g24-pbf-inversion width=0.85}
The inversion with the centre $M$ and the radius $\lvert MD \rvert$ (dashed circle) keeps $\omega$ and $\omega_a$ and takes $H_a$ to $S$. It takes the nine-point circle $\nu$ to the line $t$, the reflection of $BC$ in $AI$. The touch points $T$ and $T_a$ on $t$ go to the touch points $F$ and $F_a$ on $\nu$.
:::

## The theorem

Let two circles $\omega_1$, $\omega_2$ with the centres $O_1$, $O_2$ and the radii $r_1$, $r_2$ touch at $T$. Two facts decide the side. If they touch from outside, each point $X \ne T$ of $\omega_1$ is outside $\omega_2$: the triangle inequality (@thm:iso-triangle-inequality) gives $\lvert XO_2 \rvert \ge \lvert O_1O_2 \rvert - \lvert XO_1 \rvert = r_2$, with equality only for $X$ on the segment $O_1O_2$. If $\omega_1$ touches $\omega_2$ from inside, with $r_1 < r_2$, then no point of $\omega_1$ is outside $\omega_2$, because $\lvert XO_2 \rvert \le \lvert XO_1 \rvert + \lvert O_1O_2 \rvert = r_2$. @fig:pbf-feuerbach shows the theorem.

::: theorem thm:pbf-feuerbach (Feuerbach's theorem) {lean="none: G24 writes no Lean; Mathlib has the nine-point circle as Affine.Simplex.ninePointCircle, but not this theorem"}
(a) $\lvert NI \rvert = \tfrac12 R - r$. If $ABC$ is not equilateral, $\nu$ and $\omega$ touch from inside. If $ABC$ is equilateral, $\nu = \omega$.

(b) $\lvert NI_a \rvert = \tfrac12 R + r_a$, so $\nu$ and $\omega_a$ touch from outside. The same holds for the excircles opposite $B$ and $C$.
:::

::: figure fig:pbf-feuerbach {fig=g24-pbf-feuerbach width=0.9}
The incircle $\omega$ touches the nine-point circle $\nu$ from inside at the Feuerbach point $F$, and the three excircles touch $\nu$ from outside.
:::

::: proof
*The inversion.* Let $b \ne c$, and put $\delta = \tfrac12 \lvert b - c \rvert > 0$. The line $BC$ touches $\omega$ at $D$, so $\operatorname{pow}(M, \omega) = \lvert MD \rvert^2 = \delta^2$ by @prop:rax-power, and in the same way $\operatorname{pow}(M, \omega_a) = \lvert MD' \rvert^2 = \delta^2$. Let $\iota$ be the inversion with the centre $M$ and the radius $\delta$. By @prop:ivc-power-circle, $\iota$ keeps $\omega$ and $\omega_a$.

*The image of $\nu$.* The circle $\nu$ passes through $M$. So by @thm:ivc-line-circle (c) its image is a line $\nu'$ parallel to $\tau$, and $M$ is not on $\nu'$. The foot $H_a$ is on $\nu$, and by @lem:pbf-foot-bisector the point $S$ is on the ray $MH_a$ with $\lvert MS \rvert \cdot \lvert MH_a \rvert = \delta^2$. So $\iota(H_a) = S$, and $\nu'$ is the line through $S$ parallel to $\tau$. By @lem:pbf-fourth-tangent, $t$ also passes through $S$ with $\measuredangle(t, \tau) \equiv 0$. So $\nu' = t$ by law (iii) of @prop:dan-laws.

*The circles touch.* By @lem:pbf-fourth-tangent (a), $t$ touches $\omega$ at a point $T$, and $T \ne M$ because $M$ is not on $t$. By @prop:ivc-tangent (a), the images $\iota(t) = \nu$ and $\iota(\omega) = \omega$ touch at $\iota(T)$. In the same way $\nu$ and $\omega_a$ touch at $\iota(T_a)$, where $t$ touches $\omega_a$ at $T_a$. Two different circles with one centre have no common point, so @prop:hmt-tangent-circles applies to both pairs.

*From which side.* The point $M$ of $\nu$ is outside $\omega$ and outside $\omega_a$, because its powers are $\delta^2 > 0$. The line $BC$ meets $\nu$ at $M$ and $H_a$, so $\operatorname{pow}(D, \nu) = \overline{DM} \cdot \overline{DH_a}$ (@prop:rax-power). This is negative, because $D$ is between $M$ and $H_a$ by @lem:pbf-foot-bisector (c). So the point $D$ of $\omega$ is inside $\nu$, and $\omega$ does not touch $\nu$ from outside. As $M$ is outside $\omega$, the smaller circle is $\omega$, and $\lvert NI \rvert = \tfrac12 R - r$. Next, $\operatorname{pow}(D', \nu) = \overline{D'M} \cdot \overline{D'H_a} > 0$, because $M$ and $H_a$ are on the same side of $D'$. So the point $D'$ of $\omega_a$ is outside $\nu$, and the point $M$ of $\nu$ is outside $\omega_a$. Neither circle touches the other from inside, so $\lvert NI_a \rvert = \tfrac12 R + r_a$.

*The case $b = c$.* Now $D = D' = H_a = M$ by @lem:pbf-foot-bisector (a), and the line $AM$ is the perpendicular bisector of $BC$. It contains $O$ and $H$, so it contains $N$, and $NM \perp BC$. So $\nu$, $\omega$ and $\omega_a$ all touch $BC$ at $M$, and $N$, $I$, $I_a$ lie on $AM$. For two different circles that touch $BC$ at $M$, the line $BC$ is the radical axis (@prop:rax-power, @thm:rax-radical-axis), so they meet only at $M$. The points $N$ and $I$ are on the side of $A$, because $\nu$ passes through $M_b$ and $I$ is inside the triangle. By @prop:tcc-excentres, $\lvert AI_a \rvert = s / \cos \tfrac{A}{2} > c \cos \tfrac{A}{2} = \lvert AM \rvert$, because $s > c$, so $I_a$ is on the other side. Thus $\lvert NI_a \rvert = \tfrac12 R + r_a$ and $\lvert NI \rvert = \lvert \tfrac12 R - r \rvert = \tfrac12 R - r$ by @thm:tcc-euler-relation (c), with $\nu = \omega$ exactly when the triangle is equilateral.

*The other excircles.* The circles $\nu$ and $\omega$ do not depend on the vertex. The same proof with $B$ or $C$ in the role of $A$ gives the excircles opposite $B$ and $C$.
:::

::: definition def:pbf-feuerbach-point (Feuerbach point) {lean="none: G24 writes no Lean; the point is given by the theorem before"}
Let $ABC$ be a triangle that is not equilateral. The point where $\nu$ touches $\omega$ is the **Feuerbach point** $F$ of the triangle. We write $F_a$ for the point where $\nu$ touches $\omega_a$.
:::

If $b \ne c$, the proof gives $F = \iota(T)$. So by @prop:ivc-power-circle, $F$ is the second point of the line $MT$ on $\omega$, and $F = T$ when $MT$ touches $\omega$. If $b = c$, then $F = F_a = M$.

::: check chk:pbf-feuerbach
1. For $a = 14$, $b = 15$, $c = 13$, find $\delta$, $\lvert NI \rvert$ and $\lvert NI_a \rvert$.
2. Which steps of the proof fail when $b = c$?
3. Where does the proof use that $D$ is between $M$ and $H_a$?
4. Why is the point $T$ different from $M$?
:::
