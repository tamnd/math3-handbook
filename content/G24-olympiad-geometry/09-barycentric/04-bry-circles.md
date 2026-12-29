---
title: Circles
---

A line has an equation of degree $1$. A circle needs degree $2$, and the distance formula gives it. The new idea is that the three numbers in the equation are the powers of the vertices, which we often know from the figure.

## The equation of a circle

::: theorem thm:bry-circle (The equation of a circle) {lean="none: G24 writes no Lean; Mathlib has eq:bry-leibniz as EuclideanGeometry.dist_affineCombination_const_sq, but not this equation"}
(a) Let $\Gamma$ be a circle, and let $u$, $v$, $w$ be the powers of $A$, $B$, $C$ with respect to $\Gamma$. For each normalized point $P = (x, y, z)$,
$$ \operatorname{pow}(P, \Gamma) = ux + vy + wz - (a^2 yz + b^2 zx + c^2 xy) . $$
So a point $(x : y : z)$ is on $\Gamma$ exactly when
$$ -a^2 yz - b^2 zx - c^2 xy + (ux + vy + wz)(x + y + z) = 0 . $$ {#eq:bry-circle}
No other triple $(u, v, w)$ gives an equation of $\Gamma$ in this form.

(b) For all numbers $u$, $v$, $w$, the points of @eq:bry-circle form a circle, one point, or no point.

(c) Let $P_1$, $P_2$, $P_3$ be points that are not collinear. The three equations that say that $P_1$, $P_2$, $P_3$ satisfy @eq:bry-circle have exactly one solution $(u, v, w)$. It gives the circle through the three points.
:::

::: proof
First we prove an identity. Let $P = (x, y, z)$ be normalized and let $Q$ be a point. Put $\boldsymbol\alpha = A - Q$, $\boldsymbol\beta = B - Q$, $\boldsymbol\gamma = C - Q$, so that $P - Q = x\boldsymbol\alpha + y\boldsymbol\beta + z\boldsymbol\gamma$. From $c^2 = \lvert \boldsymbol\alpha - \boldsymbol\beta \rvert^2$ we get $2\boldsymbol\alpha \cdot \boldsymbol\beta = \lvert \boldsymbol\alpha \rvert^2 + \lvert \boldsymbol\beta \rvert^2 - c^2$, and the same for the two other pairs. Expand $\lvert P - Q \rvert^2$ with @prop:dot-rules. The terms with $\lvert \boldsymbol\alpha \rvert^2$ are $(x^2 + xy + xz)\lvert \boldsymbol\alpha \rvert^2 = x \lvert \boldsymbol\alpha \rvert^2$. Thus
$$ \lvert P - Q \rvert^2 = x \lvert AQ \rvert^2 + y \lvert BQ \rvert^2 + z \lvert CQ \rvert^2 - (a^2 yz + b^2 zx + c^2 xy) . $$ {#eq:bry-leibniz}

(a) Let $Q$ be the centre and $\rho$ the radius of $\Gamma$. Subtract $\rho^2 = x\rho^2 + y\rho^2 + z\rho^2$ from @eq:bry-leibniz. By @def:cir-power the result is the formula for $\operatorname{pow}(P, \Gamma)$. For a triple with the sum $t \ne 0$, the left side of @eq:bry-circle is $t^2 \operatorname{pow}(P, \Gamma)$, and the power is $0$ exactly on $\Gamma$.

The circle has three points that are not collinear: the ends $X$, $Y$ of a diameter and a third point $Z$, as $\angle XZY = 90^\circ$ by @cor:cir-semicircle. We show: if $px + qy + rz = 0$ at three points that are not collinear, then $p = q = r = 0$. If $p$, $q$, $r$ are not all equal, the points of the equation form a line (@prop:bry-line (a)), and a line cannot contain the three points. If $p = q = r$, then $p = p(x + y + z) = 0$. Now let $(u', v', w')$ also give $\Gamma$. On $\Gamma$, both equations hold, so their difference $(u - u')x + (v - v')y + (w - w')z$ is $0$ at $X$, $Y$, $Z$. Hence $(u', v', w') = (u, v, w)$.

(b) Let $O$ be the circumcentre and $R$ the circumradius. By @eq:bry-leibniz with $Q = O$, we have $a^2 yz + b^2 zx + c^2 xy = R^2 - \lvert P - O \rvert^2$. So the left side of @eq:bry-circle for normalized $P$ is $F(P) = \lvert P - O \rvert^2 - R^2 + L(P)$, with $L(P) = ux + vy + wz$. As in the proof of @prop:bry-line (a), $L(P) = \mathbf{n} \cdot (P - O) + k$ for a vector $\mathbf{n}$ and a number $k$. With $Q = O - \tfrac12 \mathbf{n}$, @prop:dot-rules gives $F(P) = \lvert P - Q \rvert^2 - m$, where $m = R^2 + \tfrac14 \lvert \mathbf{n} \rvert^2 - k$ is a number. If $m > 0$, the points form the circle with the centre $Q$ and the radius $\sqrt m$. If $m = 0$, they form the point $Q$, and if $m < 0$ there are none.

(c) By @prop:cir-three-points there is exactly one circle through $P_1$, $P_2$, $P_3$. By (a), its powers at $A$, $B$, $C$ are a solution. If there were two solutions, their difference would give $px + qy + rz = 0$ at the three points, and the argument in (a) shows that the difference is $(0, 0, 0)$.
:::

If @eq:bry-circle is a circle, then (a) says that $u$, $v$, $w$ are the powers of the vertices.

## Three named circles

::: corollary cor:bry-circles-named (Three circles of the triangle) {lean="none: G24 writes no Lean; the corollary computes three triples of powers"}
In @eq:bry-circle the following triples $(u, v, w)$ give the following circles.

(a) The circumcircle: $(0, 0, 0)$. So the circumcircle is $a^2 yz + b^2 zx + c^2 xy = 0$.

(b) The incircle: $\bigl( (s - a)^2, (s - b)^2, (s - c)^2 \bigr)$.

(c) The nine-point circle: $\bigl( \tfrac12 S_A, \tfrac12 S_B, \tfrac12 S_C \bigr)$, that is $\tfrac14 (b^2 + c^2 - a^2)$ and its two companions.
:::

::: proof
(a) The vertices are on the circumcircle, so their powers are $0$.

(b) Let $E$ be the touch point of the incircle on $CA$. By @thm:cir-tangent-radius, $IE \perp CA$. The Pythagorean theorem (@thm:pyth-theorem) in the triangle $AEI$ and @prop:tcc-tangent-lengths give $\lvert AI \rvert^2 - r^2 = \lvert AE \rvert^2 = (s - a)^2$. The same holds at $B$ and $C$.

(c) Take $O$ as the origin, so $\lvert A \rvert = \lvert B \rvert = \lvert C \rvert = R$. From $c^2 = \lvert A - B \rvert^2$ we get $2 A \cdot B = 2R^2 - c^2$, and the same for the other pairs. By @prop:tcc-ah-om, $H = A + B + C$, and by @thm:tcc-nine-point the centre is $N = \tfrac12 (A + B + C)$ and the radius is $\tfrac12 R$. Then
$$ \begin{aligned} 4 \lvert A - N \rvert^2 &= \lvert A - B - C \rvert^2 = 3R^2 - 2A \cdot B - 2A \cdot C + 2B \cdot C \\ &= R^2 + b^2 + c^2 - a^2 . \end{aligned} $$
So the power of $A$ is $\tfrac14 (R^2 + b^2 + c^2 - a^2) - \tfrac14 R^2 = \tfrac12 S_A$.
:::

No case is needed for a right or an obtuse triangle. If $\angle A = 90^\circ$, then $A$ has the power $0$, and $A$ is on the nine-point circle: it is the foot of two altitudes. If $\angle A > 90^\circ$, the power of $A$ is negative, and $A$ is inside the nine-point circle.

@fig:bry-circles shows the three circles.

::: figure fig:bry-circles {fig=g24-bry-circles width=0.6}
The circumcircle, the incircle and the nine-point circle of a triangle. The tangent segment $AE$ to the incircle has the length $s - a$, so the power of $A$ is $(s - a)^2$. The nine-point circle is the green one, through the midpoints of the sides.
:::

## The radical axis

::: corollary cor:bry-radical-axis (The radical axis) {lean="none: G24 writes no Lean; the radical axis is not in Mathlib"}
Let two circles with different centres have the powers $(u, v, w)$ and $(u', v', w')$ at the vertices. Their radical axis is
$$ (u - u')x + (v - v')y + (w - w')z = 0 , $$
and the three coefficients are not all equal.
:::

::: proof
By @thm:bry-circle (a), the difference of the powers of a normalized point is $(u - u')x + (v - v')y + (w - w')z$. The radical axis (@def:rax-radical-axis) is the set where it is $0$. If the three coefficients were all equal to $k$, this set would be empty or the whole plane. By @thm:rax-radical-axis it is a line, so this is not the case.
:::

::: example ex:bry-feet-circle (The circle on a side)
Show that the circle with the diameter $BC$ is $(u, v, w) = (S_A, 0, 0)$, and that it passes through the feet of the altitudes from $B$ and $C$.
:::

*How the figure leads to the idea.* $B$ and $C$ are on the circle, so two powers are $0$. The power of $A$ needs the distance from $A$ to the centre $M_a$, which is a median.

::: proof
The centre is $M_a = (0, \tfrac12, \tfrac12)$, and the radius is $\tfrac12 a$. By @thm:bry-distance for the displacement $(-1, \tfrac12, \tfrac12)$, $\lvert AM_a \rvert^2 = \tfrac12 b^2 + \tfrac12 c^2 - \tfrac14 a^2$. So the power of $A$ is $\tfrac12 (b^2 + c^2 - a^2) = S_A$. In @sec:bry-distance the foot of the altitude from $A$ is $(0 : S_C : S_B)$, so the foot from $B$ is $E_1 = (S_C : 0 : S_A)$, with the sum $b^2$. At $E_1$ the left side of @eq:bry-circle is $-b^2 S_A S_C + S_A S_C \cdot b^2 = 0$. The foot from $C$ is the same with $B$ and $C$ exchanged.
:::

This agrees with @cor:cir-semicircle (b), since the angle at a foot is a right angle.

::: check chk:bry-circles
1. Find the power of the centroid $G$ with respect to the circumcircle.
2. Write the radical axis of the circumcircle and the nine-point circle of a triangle that is not equilateral. In which direction does it run when $b = c$?
:::
