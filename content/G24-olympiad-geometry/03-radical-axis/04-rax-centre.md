---
title: The radical centre
---

In the opening problem, each common chord lies on a radical axis by @thm:rax-radical-axis (b). A point on two of these lines has the same power for all three circles, so it is on the third line too.

## Three circles

::: theorem thm:rax-radical-centre (The radical centre) {lean="none: G24 writes no Lean; the radical axis is not in Mathlib"}
Let three circles have three different centres.

(a) If the centres are not collinear, the three radical axes meet at one point, and this point has the same power for the three circles.

(b) If the centres are collinear, the three radical axes are parallel, or they are one line.
:::

::: proof
Write $\Gamma_1$, $\Gamma_2$, $\Gamma_3$ for the circles, $O_1$, $O_2$, $O_3$ for the centres, and $\ell_{ij}$ for the radical axis of $\Gamma_i$ and $\Gamma_j$. By @thm:rax-radical-axis (a), $\ell_{ij}$ is a line perpendicular to $O_i O_j$.

(a) The lines $O_1 O_2$ and $O_1 O_3$ are different lines through $O_1$, so they are not parallel. If $\ell_{12}$ and $\ell_{13}$ were parallel, @cor:pll-perp-to-parallel would make $O_1 O_2$ perpendicular to $\ell_{13}$ and so parallel to $O_1 O_3$. So $\ell_{12}$ and $\ell_{13}$ meet at one point $R$. Then $\operatorname{pow}(R, \Gamma_1) = \operatorname{pow}(R, \Gamma_2)$ and $\operatorname{pow}(R, \Gamma_1) = \operatorname{pow}(R, \Gamma_3)$, so $R$ is on $\ell_{23}$ too.

(b) The three axes are perpendicular to one line, the line of the centres, so every two of them are parallel or equal. If two of them have a common point, the argument of (a) puts it on the third axis. Then the three axes are the perpendicular to the line of the centres through this point.
:::

::: definition def:rax-radical-centre (Radical centre) {lean="none: G24 writes no Lean"}
The common point of the three radical axes in @thm:rax-radical-centre (a) is the **radical centre** of the three circles.
:::

This answers the opening problem. The lines of the three common chords pass through the radical centre $R$, or they are parallel, or they are one line. If $R$ is outside the circles, the tangents from $R$ have the common length $\sqrt{\operatorname{pow}(R, \Gamma_i)}$, as in @fig:rax-opening.

## The orthocentre as a radical centre

::: example ex:rax-orthocentre (The altitudes and three circles)
Let $ABC$ be a triangle with the feet $D$, $E$, $F$ of the altitudes from $A$, $B$, $C$. Prove with radical axes that the altitudes meet at one point $H$, and that
$$ \overline{HA} \cdot \overline{HD} = \overline{HB} \cdot \overline{HE} = \overline{HC} \cdot \overline{HF} . $$
:::

*How the figure leads to the idea.* Draw the circles with the diameters $BC$ and $CA$. Both pass through $C$, and both pass through $F$, because $\angle BFC$ and $\angle AFC$ are right angles. So their common chord is the altitude $CF$, and the altitudes are radical axes.

::: figure fig:rax-orthocentre {fig=g24-rax-orthocentre width=0.55}
The circles with the diameters $BC$, $CA$, $AB$. Every two of them meet at a vertex and at the foot of an altitude. So the altitudes are their radical axes, and the orthocentre $H$ is their radical centre.
:::

::: proof
Let $\omega_a$, $\omega_b$, $\omega_c$ be the circles with the diameters $BC$, $CA$, $AB$, with the centres $M_a$, $M_b$, $M_c$, the midpoints of the sides. By @thm:pgm-midpoint, $M_a M_b \parallel AB$, $M_b M_c \parallel BC$ and $M_c M_a \parallel CA$, so the centres are not collinear.

The point $C$ has the power $0$ for $\omega_a$ and $\omega_b$, so it is on their radical axis. This axis is perpendicular to $M_a M_b$ (@thm:rax-radical-axis (a)), so to $AB$. So it is the altitude from $C$, and in the same way the other axes are the altitudes from $A$ and $B$. By @thm:rax-radical-centre (a), the three altitudes meet at one point $H$, the radical centre.

The foot $D$ is on $\omega_b$ by @cor:cir-semicircle (b), or because $D = C$. If $D \ne A$, the line $AD$ meets $\omega_b$ at $A$ and $D$. If $D = A$, it is perpendicular to the diameter $AC$ at $A$, so it touches $\omega_b$ there. In both cases @prop:rax-power gives $\overline{HA} \cdot \overline{HD} = \operatorname{pow}(H, \omega_b)$. In the same way $\overline{HB} \cdot \overline{HE} = \operatorname{pow}(H, \omega_c)$ and $\overline{HC} \cdot \overline{HF} = \operatorname{pow}(H, \omega_a)$. The three powers are equal.
:::

This is a second proof of @thm:ctr-orthocentre.

## Circles that cut at right angles

::: definition def:rax-orthogonal (Orthogonal circles) {lean="none: G24 writes no Lean"}
Two circles with the centres $O_1$ and $O_2$ are *orthogonal* when they have a common point $X$ with $O_1 X \perp O_2 X$.
:::

::: proposition prop:rax-orthogonal (A test for orthogonal circles) {lean="none: G24 writes no Lean"}
Let $\Gamma_1$ and $\Gamma_2$ be circles with the centres $O_1$, $O_2$ and the radii $\rho_1$, $\rho_2$. They are orthogonal exactly when
$$ \lvert O_1 O_2 \rvert^2 = \rho_1^2 + \rho_2^2 , \quad \text{that is,} \quad \operatorname{pow}(O_1, \Gamma_2) = \rho_1^2 . $$
Then the radii are perpendicular at every common point, and the tangent to $\Gamma_1$ at a common point passes through $O_2$.
:::

::: proof
If $X$ is a common point with $O_1 X \perp O_2 X$, then @thm:pyt-similar in the triangle $O_1 X O_2$ gives the equation. Conversely, let $d = \lvert O_1 O_2 \rvert$ with $d^2 = \rho_1^2 + \rho_2^2$. As $2\rho_1\rho_2 > 0$, we get $(\rho_1 - \rho_2)^2 < d^2 < (\rho_1 + \rho_2)^2$. By @prop:cns-two-circles (a) they have two common points. At each of them, $X$ say, $\lvert O_1 X \rvert^2 + \lvert O_2 X \rvert^2 = d^2$, and @thm:pyt-converse gives a right angle at $X$. So $XO_2$ is perpendicular to the radius $O_1 X$ at $X$, and it is the tangent at $X$ by @thm:cir-tangent-radius (a).
:::

::: corollary cor:rax-orthogonal-three (A circle orthogonal to three circles) {lean="none: G24 writes no Lean"}
Let three circles have centres that are not collinear, and let $R$ be their radical centre, with the common power $p$. A circle orthogonal to all three circles exists exactly when $p > 0$, that is, when $R$ is outside the three circles. It is then unique: it has the centre $R$ and the radius $\sqrt{p}$.
:::

::: proof
By @prop:rax-orthogonal, with the new circle as the first circle, a circle with the centre $Q$ and the radius $\sigma$ is orthogonal to $\Gamma_i$ exactly when $\operatorname{pow}(Q, \Gamma_i) = \sigma^2$. If this holds for $i = 1, 2, 3$, then $Q$ has equal powers for the three circles, so $Q = R$, and $\sigma^2 = p$, which needs $p > 0$. Conversely, if $p > 0$, the circle with the centre $R$ and the radius $\sqrt{p}$ satisfies the three equations.
:::

::: figure fig:rax-orthogonal {fig=g24-rax-orthogonal width=0.55}
Three circles with their radical centre $R$ outside them. The dashed circle with the centre $R$ passes through the points of contact of the six tangents from $R$, and it cuts each circle at right angles.
:::

::: check chk:rax-centre
1. In the triangle with $B = (0, 0)$, $C = (14, 0)$, $A = (5, 12)$, the orthocentre is $H = (5, 15/4)$. Compute $\overline{HA} \cdot \overline{HD}$, and from it $\overline{HB} \cdot \overline{HE}$ without finding $E$.
2. Three circles have their centres on one line. When do they have a radical centre?
3. Are the circles $x^2 + y^2 = 9$ and $(x - 5)^2 + y^2 = 16$ orthogonal? Which line through $(5, 0)$ is a tangent to the first circle?
:::
