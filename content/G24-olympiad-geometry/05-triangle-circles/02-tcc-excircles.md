---
title: The incircle and the excircles
---

The incircle touches the three sides of the triangle. Three more circles touch the three side lines: each one touches one side and the extensions of the other two (@fig:tcc-four-circles). Olympiad problems use them often, because their tangent lengths are short expressions in $a$, $b$, $c$. We build each excircle from its tangent lengths. Then the construction proves that the circle exists and shows where it touches the lines.

::: figure fig:tcc-four-circles {fig=g24-tcc-four-circles width=0.62}
The incircle with the centre $I$ and the three excircles with the centres $I_a$, $I_b$, $I_c$. Each circle touches the three side lines.
:::

In this section and the rest of the chapter, $D$, $E$, $F$ are the points where the incircle touches $BC$, $CA$, $AB$. They are no longer the feet of the altitudes. Let $s = \tfrac12 (a + b + c)$ be the half perimeter, $K$ the area, and $M$ the midpoint of $BC$. The *outer angle* at $B$ is the angle between the ray $BC$ and the extension of $AB$ beyond $B$. Its bisector is perpendicular to the bisector of the angle $B$, since $\tfrac12 \angle B + \tfrac12 (180^\circ - \angle B) = 90^\circ$.

## The excircle opposite $A$

By the triangle inequality, $s - a = \tfrac12 (b + c - a) > 0$, and in the same way $s - b > 0$ and $s - c > 0$.

::: proposition prop:tcc-excentres (The excircle exists) {lean="none: G24 writes no Lean; the proof constructs the circle from its tangent lengths"}
Let $X_c$ and $X_b$ be the points of the rays $AB$ and $AC$ with $\lvert AX_c \rvert = \lvert AX_b \rvert = s$. Let $J$ be the point of the bisector of the angle $A$ with $\lvert AJ \rvert \cos \tfrac{A}{2} = s$, and put $\rho = \lvert JX_c \rvert$.

(a) The point $X_c$ lies beyond $B$, with $\lvert BX_c \rvert = s - c$, and $X_b$ lies beyond $C$, with $\lvert CX_b \rvert = s - b$.

(b) The circle with the centre $J$ and the radius $\rho$ touches the line $AB$ at $X_c$ and the line $AC$ at $X_b$. It touches the line $BC$ at the point $D'$ of the side $BC$ with $\lvert BD' \rvert = s - c$ and $\lvert CD' \rvert = s - b$.

(c) The line $BJ$ bisects the outer angle at $B$, and the line $CJ$ bisects the outer angle at $C$.
:::

::: proof
(a) Since $s - c > 0$, we get $\lvert AX_c \rvert = s > c = \lvert AB \rvert$. So $X_c$ is beyond $B$ on the ray $AB$, and $\lvert BX_c \rvert = s - c$. The same argument holds for $X_b$.

(b) By @thm:iso-angle-bisector (a), the feet of the perpendiculars from $J$ to the lines $AB$ and $AC$ lie on the rays $AB$ and $AC$. Also $J$ is equally far from both lines. The foot on $AB$ makes a right triangle with $A$ and $J$, with the angle $\tfrac{A}{2}$ at $A$. So the foot is at the distance $\lvert AJ \rvert \cos \tfrac{A}{2} = s$ from $A$, and it is $X_c$. In the same way the foot on $AC$ is $X_b$, and $\lvert JX_b \rvert = \lvert JX_c \rvert = \rho$. The bisector meets the line $AB$ only at $A$, and $J \ne A$, so $\rho > 0$. By @thm:cir-tangent-radius (a), the circle touches $AB$ at $X_c$ and $AC$ at $X_b$.

Now take the line $BC$. The triangle $JX_cB$ has a right angle at $X_c$, and $JX_bC$ has a right angle at $X_b$. By @thm:pyt-similar and part (a),
$$ \lvert JB \rvert^2 = \rho^2 + (s - c)^2 , \qquad \lvert JC \rvert^2 = \rho^2 + (s - b)^2 . $$
Let $Y$ be the foot of the perpendicular from $J$ to $BC$. Put a ruler on $BC$ with $B$ at $0$ and $C$ at $a$, and let $Y$ be at $y$. Pythagoras in the triangles $JYB$ and $JYC$ gives $\lvert JB \rvert^2 - \lvert JC \rvert^2 = y^2 - (y - a)^2 = 2ay - a^2$. This also holds when $Y = B$ or $Y = C$. The left side is
$$ (s - c)^2 - (s - b)^2 = (b - c)(2s - b - c) = a(b - c) . $$
So $2ay = a^2 + a(b - c)$, and $y = s - c$. Since $s - c > 0$ and $a - (s - c) = s - b > 0$, the point $Y$ is the point $D'$ of the side $BC$ in the statement. Then $\lvert JD' \rvert^2 = \lvert JB \rvert^2 - (s - c)^2 = \rho^2$. So $D'$ is on the circle and $JD' \perp BC$, and $BC$ touches the circle at $D'$ by @thm:cir-tangent-radius (a).

(c) We have $\lvert BX_c \rvert = \lvert BD' \rvert = s - c$ and $\lvert JX_c \rvert = \lvert JD' \rvert = \rho$, and $B \ne J$ because $\lvert JB \rvert > \rho > 0$. By @cor:iso-two-points, the line $BJ$ is the perpendicular bisector of $X_c D'$. By @prop:iso-apex-line in the isosceles triangle $BX_cD'$, this line bisects the angle $X_c B D'$. That angle is the outer angle at $B$, because $X_c$ is on the extension of $AB$ beyond $B$ and $D'$ is on the ray $BC$. The argument for $C$ is the same.
:::

::: definition def:tcc-excircle (Excircle and excentre) {lean="none: G24 writes no Lean; the excircle is the circle of the proposition before"}
The circle of @prop:tcc-excentres is the **excircle** of $ABC$ opposite $A$. Its centre $I_a = J$ is the **excentre** opposite $A$, and its radius $r_a = \rho$ is the *exradius* opposite $A$. The excircles opposite $B$ and $C$, with the centres $I_b$, $I_c$ and the radii $r_b$, $r_c$, come from the same construction at $B$ and at $C$.
:::

So $I_a$ is on the bisector of the angle $A$ and on the bisectors of the outer angles at $B$ and $C$. The excircle opposite $A$ touches the side $BC$ at an inner point, and the lines $CA$ and $AB$ outside the sides. The excircle opposite $A$ touches $BC$, $CA$, $AB$ at $D_a$, $E_a$, $F_a$, and the same holds with $b$ and $c$. We also write $D' = D_a$, $E' = E_b$ and $F' = F_c$ for the points where the excircles touch the sides themselves.

## Tangent lengths and radii

::: proposition prop:tcc-tangent-lengths (Tangent lengths) {lean="none: G24 writes no Lean; the proof counts tangent lengths"}
For the incircle,
$$ \lvert AE \rvert = \lvert AF \rvert = s - a , \qquad \lvert BF \rvert = \lvert BD \rvert = s - b , \qquad \lvert CD \rvert = \lvert CE \rvert = s - c . $$
For the excircle opposite $A$,
$$ \lvert AE_a \rvert = \lvert AF_a \rvert = s , \qquad \lvert BF_a \rvert = \lvert BD_a \rvert = s - c , \qquad \lvert CD_a \rvert = \lvert CE_a \rvert = s - b . $$
:::

::: proof
By @thm:ctr-incentre, the feet of the perpendiculars from $I$ to the side lines lie on the sides, at the distance $r$ from $I$. So by @thm:cir-tangent-radius (a) they are the points $D$, $E$, $F$. The foot $D$ is not $B$: otherwise $IB$ is perpendicular to both $BC$ and $AB$. So $\lvert IB \rvert^2 = r^2 + \lvert BD \rvert^2 > r^2$, and $B$ is outside the incircle. By @thm:cir-equal-tangents (a), $\lvert BF \rvert = \lvert BD \rvert$, and in the same way $\lvert AE \rvert = \lvert AF \rvert$ and $\lvert CD \rvert = \lvert CE \rvert$. Call these lengths $x$, $y$, $z$ for $A$, $B$, $C$. The points lie on the sides, so $y + z = a$, $z + x = b$ and $x + y = c$. The sum gives $x + y + z = s$, so $x = s - a$, $y = s - b$, $z = s - c$. The lengths for the excircle are @prop:tcc-excentres (a) and (b).
:::

::: figure fig:tcc-touch-points {fig=g24-tcc-touch-points width=0.6}
The incircle touches the sides at $D$, $E$, $F$, and the excircle opposite $A$ touches the side lines at $D'$, $E_a$, $F_a$. Equal strokes mark equal tangent lengths. The midpoint $M$ of $BC$ is half way between $D$ and $D'$.
:::

::: proposition prop:tcc-exradius (The radii and the area) {lean="none: G24 writes no Lean; the proof uses two right triangles at A"}
(a) The incentre $I$ lies on the segment $AI_a$, and $\lvert AI \rvert / \lvert AI_a \rvert = (s - a)/s$.

(b) $r = (s - a) \tan \tfrac{A}{2}$ and $r_a = s \tan \tfrac{A}{2}$.

(c) $K = rs = r_a (s - a)$. So $r_a = K/(s - a)$, $r_b = K/(s - b)$ and $r_c = K/(s - c)$.
:::

::: proof
The points $I$ and $I_a$ lie on the bisector of the angle $A$, by @thm:ctr-incentre and @def:tcc-excircle. Their feet on $AB$ are $F$ and $F_a$, at the distances $s - a$ and $s$ from $A$ by @prop:tcc-tangent-lengths. The right triangles $AFI$ and $AF_aI_a$ have the angle $\tfrac{A}{2}$ at $A$. So $\lvert AI \rvert = (s - a)/\cos \tfrac{A}{2}$ and $\lvert AI_a \rvert = s / \cos \tfrac{A}{2}$, on the same ray. This gives (a). The legs opposite $A$ give $r = \lvert IF \rvert = (s - a) \tan \tfrac{A}{2}$ and $r_a = s \tan \tfrac{A}{2}$, which is (b).

The incentre is in the interior, so the triangles $IBC$, $ICA$, $IAB$ fill $ABC$ without overlap. Each has the height $r$ on its side, so $K = \tfrac12 r (a + b + c) = rs$. By (b), $r_a (s - a) = s (s - a) \tan \tfrac{A}{2} = rs = K$. The same argument at $B$ and at $C$ gives the other two radii.
:::

Test the numbers on the triangle with the sides $a = 14$, $b = 15$, $c = 13$. Then $s = 21$ and $K = 84$, so $r = 84/21 = 4$ and $r_a = 84/7 = 12$. Part (b) agrees: $\tan \tfrac{A}{2} = r/(s - a) = 4/7$, and $s \cdot \tfrac47 = 12$. In an equilateral triangle, $r_a / r = s/(s - a) = 3$. In a triangle with the right angle at $C$, the radius $r_c$ is $s$ (@exr:tcc-right-radii).

## The two touch points on $BC$

::: proposition prop:tcc-touch-points (The touch points $D$ and $D'$) {lean="none: G24 writes no Lean; the proof reads two tangent lengths on one ruler"}
The points $D$ and $D'$ are symmetric about the midpoint $M$ of $BC$: $\lvert BD \rvert = \lvert CD' \rvert = s - b$ and $\lvert CD \rvert = \lvert BD' \rvert = s - c$. Thus
$$ \lvert MD \rvert = \lvert MD' \rvert = \tfrac12 \lvert b - c \rvert , \qquad \lvert DD' \rvert = \lvert b - c \rvert . $$
In particular $D = D' = M$ exactly when $b = c$.
:::

::: proof
Put a ruler on $BC$ with $B$ at $0$ and $C$ at $a$. By @prop:tcc-tangent-lengths, $D$ is at $s - b$, $D'$ is at $s - c$ and $M$ is at $\tfrac12 a$. The sum $(s - b) + (s - c) = a$ is twice the position of $M$, so $M$ is the midpoint of $DD'$. Then $\lvert MD \rvert = \lvert \tfrac12 a - (s - b) \rvert = \tfrac12 \lvert b - c \rvert$, and $\lvert DD' \rvert = \lvert (s - c) - (s - b) \rvert = \lvert b - c \rvert$.
:::

::: example ex:tcc-incircle-excircle-axis (The radical axis of the incircle and an excircle)
Let $\omega$ be the incircle and $\omega_a$ the excircle opposite $A$. Prove that their radical axis passes through $M$ and is perpendicular to $AI$. Show that it also passes through the midpoints of $EE_a$ and $FF_a$.
:::

*How the figure leads to the idea.* In @fig:tcc-touch-points the line $BC$ touches both circles, at $D$ and at $D'$. The point $M$ is half way between them. So the two tangent lengths from $M$ are equal. Equal tangent lengths mean equal powers.

::: proof
The centres $I$ and $I_a$ are different, by @prop:tcc-exradius (a). The line $BC$ touches $\omega$ at $D$ and passes through $M$. By @prop:rax-power with $B = A$ there, $\operatorname{pow}(M, \omega) = \lvert MD \rvert^2$; this also holds if $M = D$. In the same way $\operatorname{pow}(M, \omega_a) = \lvert MD' \rvert^2$. These are equal by @prop:tcc-touch-points, so $M$ is on the radical axis. Let $X$ be the midpoint of $EE_a$. The line $CA$ touches $\omega$ at $E$ and $\omega_a$ at $E_a$, so $\operatorname{pow}(X, \omega) = \lvert XE \rvert^2 = \lvert XE_a \rvert^2 = \operatorname{pow}(X, \omega_a)$. The midpoint of $FF_a$ is the same. By @thm:rax-radical-axis (a), the radical axis is a line perpendicular to $II_a$, and $II_a$ is the line $AI$.
:::

If $b = c$, then $M = D = D'$, and the bisector $AI$ is perpendicular to $BC$ by @prop:iso-apex-line. So the radical axis is the line $BC$ itself, and both circles pass through $M$.

::: check chk:tcc-excircles
1. A triangle has $a = 5$, $b = 6$, $c = 7$. Find $s$, $\lvert BD \rvert$, $\lvert CD \rvert$, $\lvert BD' \rvert$, $\lvert CD' \rvert$ and $\lvert MD \rvert$.
2. The same triangle has the area $6\sqrt6$. Find $r$ and $r_a$.
3. Which of the points $E_a$ and $F_a$ lie on the sides of the triangle?
:::
