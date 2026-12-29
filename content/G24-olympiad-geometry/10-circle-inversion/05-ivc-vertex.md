---
title: Inversion at a vertex
---

An inversion at a vertex $A$ with the right radius, followed by a reflection, exchanges $B$ and $C$. It also exchanges the line $BC$ and the circumcircle. So a question about a circle that touches the circumcircle becomes a question about a circle that touches a line.

In this section $ABC$ is a triangle with the sides $a$, $b$, $c$ and the half perimeter $s$. Its circumcircle $\Gamma$ has the centre $O$ and the radius $R$, and $I$ and $I_a$ are the incentre and the excentre opposite $A$.

::: proposition prop:ivc-root-bc (The inversion with k squared equal to bc) {lean="none: G24 writes no Lean; the map is an inversion followed by a reflection"}
Let $\Phi$ be the inversion with the centre $A$ and $k^2 = bc$, followed by the reflection $\sigma$ in the bisector of the angle $A$.

(a) $\Phi(B) = C$ and $\Phi(C) = B$, and $\Phi(\Phi(X)) = X$ for every point $X \ne A$.

(b) $\Phi$ takes the ray $AB$ without $A$ onto the ray $AC$ without $A$, and the other way round. It takes the line $BC$ onto $\Gamma$ without $A$, and $\Gamma$ without $A$ onto the line $BC$.

(c) $\Phi$ takes each circle not through $A$ to a circle not through $A$. It keeps touching at points other than $A$, and the angles of curves.
:::

::: proof
The reflection $\sigma$ fixes $A$, keeps distances and takes each ray from $A$ to a ray from $A$. So $\sigma(X)' = \sigma(X')$ for every $X \ne A$.

(a) The inversion takes $B$ to the point of the ray $AB$ at the distance $bc/c = b$ from $A$. The reflection $\sigma$ takes the ray $AB$ onto the ray $AC$, so $\Phi(B)$ is the point of the ray $AC$ at the distance $b$, which is $C$. In the same way $\Phi(C) = B$. As $\sigma$ commutes with the inversion and each map undoes itself, $\Phi(\Phi(X)) = X$.

(b) The inversion keeps each ray from $A$, and $\sigma$ exchanges the rays $AB$ and $AC$. The line $BC$ does not pass through $A$. By @thm:ivc-line-circle (b), its image is a circle through $A$ without $A$, and $\sigma$ keeps this. The circle passes through $\Phi(B) = C$ and $\Phi(C) = B$, so it is $\Gamma$. The second statement follows by (a).

(c) This follows from @thm:ivc-line-circle (d), @prop:ivc-tangent (a) and @prop:ivc-angle, because $\sigma$ keeps distances.
:::

For $b = c$ the bisector is the perpendicular bisector of $BC$, and nothing changes. A circle *touches the ray* $AB$ when it touches the line $AB$ at a point of this ray other than $A$.

::: theorem thm:ivc-mixtilinear (The circles that touch two sides and the circumcircle) {lean="none: G24 writes no Lean; the proof moves the circles with the map of prop:ivc-root-bc"}
(a) Exactly two circles touch the rays $AB$ and $AC$ and touch $\Gamma$. They touch the rays at the distance $t$ from $A$, with $t = bc/s$ or $t = bc/(s - a)$.

(b) The circle with $t = bc/s$ touches the sides $AB$ and $AC$ at inner points $K$ and $L$, and it touches $\Gamma$ from inside. $\Phi$ takes it to the excircle opposite $A$, and $I$ is the midpoint of $KL$.

(c) The circle with $t = bc/(s - a)$ touches the rays at points $K^*$ beyond $B$ and $L^*$ beyond $C$, and it touches $\Gamma$ from outside. $\Phi$ takes it to the incircle, and $I_a$ is the midpoint of $K^* L^*$.
:::

::: proof
*Two lengths on the bisector.* By @thm:law-cosines and @thm:dha-double,
$$ 2 \cos^2 \tfrac{A}{2} = 1 + \cos A = \frac{(b + c)^2 - a^2}{2bc} = \frac{2s(s - a)}{bc} . $$
The right triangles $AFI$ and $AF_aI_a$ of the proof of @prop:tcc-exradius give $\lvert AI \rvert = (s - a)/\cos\frac{A}{2}$ and $\lvert AI_a \rvert = s/\cos\frac{A}{2}$. So $\lvert AI \rvert = bc \cos\frac{A}{2} / s$, $\lvert AI_a \rvert = bc \cos\frac{A}{2} / (s - a)$, and $\lvert AI \rvert \lvert AI_a \rvert = bc$. Both points are on the bisector ray, which $\sigma$ fixes, so $\Phi(I) = I_a$.

*From $\Gamma$ to the line $BC$.* Let a circle $\omega$ touch the rays $AB$ and $AC$ at $K$ and $L$. By @thm:cir-equal-tangents, $\lvert AK \rvert = \lvert AL \rvert = t$. By @prop:iso-apex-line in the triangle $AKL$, the midpoint of $KL$ is on the bisector ray at the distance $t \cos\frac{A}{2}$ from $A$. The point $A$ is not on $\omega$. By @prop:ivc-root-bc, $\Phi(\omega)$ is a circle that touches the rays $AB$ and $AC$ at the distance $x = bc/t$ from $A$. The touch point of $\omega$ and $\Gamma$ is not $A$, so by (a) to (c) of the proposition, $\omega$ touches $\Gamma$ exactly when $\Phi(\omega)$ touches the line $BC$.

*The circles that touch the three lines.* Let a circle touch the rays $AB$ and $AC$ at $Y$ and $Z$, with $\lvert AY \rvert = \lvert AZ \rvert = x$, and touch the line $BC$ at $X$. The tangents from $B$ give $\lvert BX \rvert = \lvert BY \rvert = \lvert x - c \rvert$, and also when $B = Y$. In the same way $\lvert CX \rvert = \lvert x - b \rvert$. If $X$ is not on the side $BC$, then $a = \bigl\lvert \lvert x - c \rvert - \lvert x - b \rvert \bigr\rvert \le \lvert b - c \rvert$. If $X$ is on the side and $x$ is between $b$ and $c$, then $a = \lvert b - c \rvert$. Both are false by the triangle inequality. So either $x \ge b, c$ and $2x - b - c = a$, or $x \le b, c$ and $b + c - 2x = a$.

So $x = s$ or $x = s - a$. By @prop:rax-tangent-converse (b) and @prop:tcc-tangent-lengths, the circle is the excircle opposite $A$ or the incircle. Conversely, both circles touch the three lines. With $t = bc/x$ this proves (a), and $\Phi$ takes the circles to the excircle and the incircle.

*The kind of touching.* Let $W$ and $\rho$ be the centre and the radius of $\omega$. By @prop:hmt-tangent-circles, $\lvert OW \rvert$ is $R + \rho$, $R - \rho$ or $\rho - R$. If $\lvert OW \rvert = R + \rho$ or $\lvert OW \rvert = \rho - R$, then each point $X$ of $\omega$ has $\lvert OX \rvert \ge R$ by the triangle inequality. If $\lvert OW \rvert = R - \rho$, each $X$ has $\lvert OX \rvert \le R$.

For $t = bc/s$ we have $t < c$ and $t < b$, as $s > b$ and $s > c$. So $K$ and $L$ are inner points of the sides, and $K$ is inside $\Gamma$ by @lem:cir-inside. So $\lvert OW \rvert = R - \rho$, and $\omega$ touches $\Gamma$ from inside. The midpoint of $KL$ is at the distance $bc \cos\frac{A}{2}/s = \lvert AI \rvert$ from $A$, so it is $I$. This proves (b).

For $t = bc/(s - a)$ we have $t > c$ and $t > b$, as $s - a < b$ and $s - a < c$. So $K^*$ and $L^*$ lie beyond $B$ and $C$, and $K^*$ is outside $\Gamma$ by @lem:cir-inside. This excludes $\lvert OW \rvert = R - \rho$. If $\lvert OW \rvert = \rho - R$, then $\lvert AW \rvert \le \lvert AO \rvert + \lvert OW \rvert = \rho$. But $\lvert AW \rvert^2 = \rho^2 + t^2$ in the right triangle $AK^*W$. So $\lvert OW \rvert = R + \rho$, and $\omega$ touches $\Gamma$ from outside. The midpoint of $K^* L^*$ is at the distance $bc\cos\frac{A}{2}/(s - a) = \lvert AI_a \rvert$, so it is $I_a$. This proves (c).
:::

The point $T$ where $\omega$ touches $\Gamma$ is on $\Gamma$ and on $\omega$. So $\Phi(T)$ is on the line $BC$ and on the excircle, and it is the touch point $D_a$ of the excircle and the line $BC$. The lines $AT$ and $AD_a$ are therefore mirror images in the bisector of the angle $A$, as @fig:ivc-vertex shows.

::: figure fig:ivc-vertex {fig=g24-ivc-vertex width=0.42}
The triangle with $a = 4$, $b = 6$, $c = 5$, so $bc/s = 4$. The circle $\omega$ touches $AB$ at $K$, $AC$ at $L$ and $\Gamma$ at $T$, and $I$ is the midpoint of $KL$. The map $\Phi$ takes $\omega$ to the excircle and $T$ to $D_a$.
:::

::: check chk:ivc-vertex
1. For $a = 4$, $b = 6$, $c = 5$, find $\lvert AK \rvert$ and $\lvert AK^* \rvert$.
2. The bisector of the angle $A$ meets $BC$ at $D$ and $\Gamma$ again at $N$. What is $\Phi(N)$, and what does this give for $\lvert AD \rvert \lvert AN \rvert$?
3. Why does the inversion with $k^2 = bc$, without the reflection, not take $B$ to $C$?
4. In the proof of @thm:ivc-mixtilinear, why can the image circle not be the excircle opposite $B$?
:::
