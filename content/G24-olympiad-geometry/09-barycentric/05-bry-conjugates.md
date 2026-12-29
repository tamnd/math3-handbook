---
title: A tangent and conjugates
---

The equation of the circumcircle, $a^2 yz + b^2 zx + c^2 xy = 0$, has no linear part. This makes the tangents at the vertices easy, and it explains a fact of Chapter 7: the isogonal conjugate fails exactly on the circumcircle.

::: example ex:bry-tangents (The tangents at the vertices)
Show that the tangent to the circumcircle $\Gamma$ at $A$ is $c^2 y + b^2 z = 0$. Then find where the tangents at $B$ and $C$ meet.
:::

*How the figure leads to the idea.* A tangent at $A$ is a line through $A$ that meets $\Gamma$ only at $A$ (@def:cir-tangent). A line through $A = (1 : 0 : 0)$ has no term in $x$. On such a line, the equation of $\Gamma$ loses the terms with $x$ if the right line is chosen.

::: proof
The line $c^2 y + b^2 z = 0$ passes through $A$. Its points have $y = b^2 k$ and $z = -c^2 k$ for a number $k$. The equation of $\Gamma$ becomes $-a^2 b^2 c^2 k^2 + x(-b^2 c^2 k + c^2 b^2 k) = -a^2 b^2 c^2 k^2 = 0$. So $k = 0$, and the line meets $\Gamma$ only at $A$. It is the tangent at $A$.

In the same way the tangents at $B$ and $C$ are $c^2 x + a^2 z = 0$ and $b^2 x + a^2 y = 0$. By @prop:bry-parallel, with $\mathbf{w} = (-a^4, a^2 b^2, a^2 c^2)$, they meet at
$$ T_A = (-a^2 : b^2 : c^2) , $$
because the sum $b^2 + c^2 - a^2 = 2S_A$ is not $0$. If $\angle A = 90^\circ$, the sum is $0$ and the two tangents are parallel.
:::

The point $T_A$ is on the line through $A$ and $(0 : b^2 : c^2)$, the symmedian from $A$. Its first normalized coordinate is $-a^2/(2S_A)$. So $T_A$ and $A$ are on opposite sides of $BC$ if $\angle A < 90^\circ$, and on the same side if $\angle A > 90^\circ$, as in @prop:lgt-symmedian-tangents.

## Isogonal conjugates

By @eq:bry-foot, the line $AP$ for $P = (p : q : r)$ meets $BC$ at $(0 : q : r)$. The next proposition shows that its isogonal line (@def:lgt-isogonal) meets $BC$ at $(0 : b^2 r : c^2 q)$, with the inverse ratio times $c^2/b^2$.

::: proposition prop:bry-isogonal (The isogonal conjugate) {lean="none: G24 writes no Lean; isogonal conjugates are not in Mathlib"}
Let $P = (p : q : r)$ be a point off the side lines, so that $p$, $q$, $r$ are not $0$. The isogonal line of $AP$ at $A$ is $c^2 q\, y = b^2 r\, z$. Put
$$ \mathbf{t} = (a^2 qr : b^2 rp : c^2 pq) = \Bigl( \frac{a^2}{p} : \frac{b^2}{q} : \frac{c^2}{r} \Bigr) . $$

(a) If $P$ is not on the circumcircle $\Gamma$, the sum of $\mathbf{t}$ is not $0$, and $\mathbf{t}$ is the isogonal conjugate $P^*$.

(b) If $P$ is on $\Gamma$, the sum of $\mathbf{t}$ is $0$, and $\mathbf{t}$ is the common direction of the three parallel isogonal lines.
:::

::: proof
For a normalized point $X = (x, y, z)$, let $\delta_c(X)$ be the distance from $X$ to $AB$, with the sign plus on the side of $C$. Let $\delta_b(X)$ be the same for $AC$ and $B$. From the areas of @thm:bry-areas and the sign rule of @sec:bry-areas,
$$ \delta_c(X) = \frac{2K z}{c} , \qquad \delta_b(X) = \frac{2K y}{b} . $$
Let $\varphi$ be the reflection in the bisector of the angle $A$. It maps the line $AB$ to $AC$. The incentre $I$ is on the bisector, so $\varphi(I) = I$. It is inside the triangle (@thm:ctr-incentre), so it is on the side of $C$ of $AB$ and on the side of $B$ of $AC$. So $\varphi$ maps the side of $C$ of $AB$ to the side of $B$ of $AC$. As $\varphi$ keeps distances, $\delta_b(\varphi X) = \delta_c(X)$ and $\delta_c(\varphi X) = \delta_b(X)$.

The line $AP$ is $ry - qz = 0$, that is $r b\, \delta_b - q c\, \delta_c = 0$. A point $X$ is on its reflection exactly when $\varphi X$ is on $AP$, that is when $r b\, \delta_c(X) = q c\, \delta_b(X)$. With the two formulas this is $c^2 q\, y = b^2 r\, z$.

The triple $\mathbf{t}$ satisfies this equation, since both sides become $b^2 c^2 pqr$. In the same way it satisfies the equations of the isogonal lines at $B$ and $C$. The sum of $\mathbf{t}$ is $a^2 qr + b^2 rp + c^2 pq$, which is $0$ exactly when $P$ is on $\Gamma$ (@cor:bry-circles-named (a)).

(a) The point $\mathbf{t}$ is on the three isogonal lines. The line at $A$ does not contain $B$, because $c^2 q \ne 0$. So the lines at $A$ and $B$ are different, and their common point $P^*$ of @thm:lgt-isogonal (a) is $\mathbf{t}$.

(b) Now $\mathbf{t}$ is a displacement that is not $\mathbf{0}$, and it is along each of the three lines (@sec:bry-lines). So the lines are parallel to $\mathbf{t}$, as @thm:lgt-isogonal (b) says.
:::

The table of @prop:bry-centres gives three examples. For $I = (a : b : c)$ we get $\mathbf{t} = (a : b : c)$, so $I^* = I$. The centroid gives $G^* = (a^2 : b^2 : c^2)$, the symmedian point. If no angle is right, $H = (1/S_A : 1/S_B : 1/S_C)$, and $H^* = (a^2 S_A : b^2 S_B : c^2 S_C) = O$.

## The incircle and the nine-point circle

Two circles of @cor:bry-circles-named have simple powers, so @cor:bry-radical-axis gives their radical axis at once.

::: proposition prop:bry-incircle-nine-point (The incircle and the nine-point circle) {lean="none: G24 writes no Lean; the nine-point circle is not in Mathlib"}
If $ABC$ is not equilateral, the incircle and the nine-point circle have different centres, and their radical axis is
$$ (a - b)(a - c)\, x + (b - c)(b - a)\, y + (c - a)(c - b)\, z = 0 . $$
If $ABC$ is equilateral, the two circles are the same.
:::

::: proof
We have $4(s - a)^2 = (b + c - a)^2 = a^2 + b^2 + c^2 + 2bc - 2ab - 2ac$. Thus
$$ (s - a)^2 - \tfrac14 (b^2 + c^2 - a^2) = \tfrac12 (a^2 - ab - ac + bc) = \tfrac12 (a - b)(a - c) . $$
By @thm:bry-circle (a), the power of a normalized point $P$ with respect to the incircle minus its power with respect to the nine-point circle is $\tfrac12 f(P)$. Here $f(P)$ is the left side of the equation in the proposition.

If the triangle is equilateral, the three coefficients are $0$. The two circles have the same powers at the vertices, so the same equation and the same points. Otherwise the sum of the coefficients is $a^2 + b^2 + c^2 - ab - bc - ca = \tfrac12 \bigl( (a - b)^2 + (b - c)^2 + (c - a)^2 \bigr) > 0$. For the middle side, say $b$ with $a \le b \le c$, the coefficient $(b - c)(b - a)$ is not positive. If the three coefficients were equal, their sum would be $3(b - c)(b - a) \le 0$. So they are not all equal, and $f$ is not constant.

If the two circles had the same centre $Q$, with the radii $\rho$ and $\rho'$, the difference of the powers would be the constant $\rho'^2 - \rho^2$ (@def:cir-power). So the centres are different, and @cor:bry-radical-axis gives the radical axis $f(P) = 0$.
:::

The formula holds also for an isosceles triangle. The proposition says nothing about how the two circles lie. We come back to them in Chapter 12.

::: check chk:bry-conjugates
1. Find the isogonal conjugate of the Gergonne point.
2. In which point does the tangent to $\Gamma$ at $A$ meet the line $BC$? When is there no such point?
3. Let $b = c \ne a$. Which line is the radical axis of the incircle and the nine-point circle? Explain it with the touch point of the incircle on $BC$.
:::
