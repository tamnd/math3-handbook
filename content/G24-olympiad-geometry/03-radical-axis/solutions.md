---
title: Solutions
---

## Check yourself

::: answer chk:rax-directed-lengths
1. $\overline{AC} = 3 - (-2) = 5$ and $\overline{CA} = -5$. By @lem:rax-directed-rules (b), $\overline{BD} + \overline{DA} = \overline{BA} = -3$. Also $r(C) = 5/(1 - 3) = -5/2$.
2. For $P$ at $p$, $r(P) = p/(6 - p)$. The equation $p/(6 - p) = 2$ gives $p = 4$, the value $-3$ gives $p = 9$, and the value $-\tfrac12$ gives $p = -6$.
3. A second ruler gives $\varepsilon \overline{AB}$ with $\varepsilon = \pm 1$, so the sign of $\overline{AB}$ depends on the ruler. A product of two directed lengths gets the factor $\varepsilon^2 = 1$, by @lem:rax-directed-rules (c).
:::

::: answer chk:rax-power
1. $\overline{PA} \cdot \overline{PB} = \operatorname{pow}(P, \Gamma) = 9 - 25 = -16$. So $\lvert PA \rvert \lvert PB \rvert = 16$ and $\lvert PB \rvert = 8$.
2. $\overline{PA} \cdot \overline{PB} = 12$ and $\overline{PC} \cdot \overline{PD} = 12$, so the four points are concyclic by @thm:rax-power-converse. With $\overline{PD} = 4$ the second product is $-12 \ne 12$, so they are not.
3. No. The point $P$ is on the radical axis, so its powers for $\Gamma_1$ and $\Gamma_2$ are equal and have the same sign.
:::

::: answer chk:rax-axis
1. The powers are $x^2 + y^2 - 9$ and $x^2 - 10x + 25 + y^2 - 1$. They are equal when $10x = 33$, so the axis is the line $x = 3.3$. The circles do not meet, because $5 > 3 + 1$ (@prop:cns-two-circles (b)).
2. $\overline{O_1 K} = (64 + 25 - 9)/16 = 5$, so $K$ is on $\Gamma_1$. As $8 = 5 + 3$, the circles touch, and by @thm:rax-radical-axis (c) the point $K$ is the point of contact $T$.
3. No. By @thm:rax-radical-axis (d), every point of the axis is outside both circles. If the centres are equal, no point has equal powers.
:::

::: answer chk:rax-centre
1. $D = (5, 0)$, so $\overline{HA} \cdot \overline{HD} = (12 - \tfrac{15}{4})(0 - \tfrac{15}{4}) = -\tfrac{495}{16}$ on the line $x = 5$, directed upwards. By @ex:rax-orthocentre, $\overline{HB} \cdot \overline{HE} = -\tfrac{495}{16}$ too.
2. Never as one point. By @thm:rax-radical-centre (b) the three axes are parallel or one line. In the second case every point of this line has equal powers for the three circles.
3. Yes, because $5^2 = 3^2 + 4^2$ (@prop:rax-orthogonal). The common points are $(1.8, \pm 2.4)$, and the tangents to the first circle there pass through $(5, 0)$. They are the lines $3x + 4y = 15$ and $3x - 4y = 15$.
:::

::: answer chk:rax-coaxal
1. $\rho^2 = 25 - 4 = 21$, so $\rho = \sqrt{21}$. The limit points are $(\pm 2, 0)$. The power of $(2, 0)$ is $9 - 21 = -12 < 0$, so $(2, 0)$ is inside, and the power of $(-2, 0)$ is $49 - 21 = 28$.
2. The axis $\ell$ is the $y$-axis, $m$ is the $x$-axis and $K$ is the origin. The circle with the centre $(q, 0)$ has $\rho^2 = q^2 + 9$, so $c = q^2 - \rho^2 = -9$.
3. The circles of $\mathcal{F}'$ have the power $9$ at $K$, so $16 - \sigma^2 = 9$. It is the circle $x^2 + (y - 4)^2 = 7$.
:::

::: answer chk:rax-olympiad
1. As $P$ is between $A$ and $C$, $\lvert OP \rvert^2 - R^2 = \operatorname{pow}(P, \Omega) = -\lvert AP \rvert \lvert PC \rvert$ by @prop:rax-power, and the same holds for $Q$. So $\lvert OP \rvert^2 = \lvert OQ \rvert^2$ exactly when the products are equal.
2. The point $X$ itself, since $M = N = X$.
3. The point $P$ is on the radical axis $XY$, so $\overline{PC} \cdot \overline{PM} = \overline{PB} \cdot \overline{PN}$, and @thm:rax-power-converse applies.
:::

## Solutions to the exercises

::: solution exr:rax-euler-four
Take a ruler on the line, with the numbers $a$, $b$, $c$, $d$. The sum is $(b - a)(d - c) + (c - a)(b - d) + (d - a)(c - b)$. When we multiply out, each of the six products $ab$, $ac$, $ad$, $bc$, $bd$, $cd$ comes once with each sign, so the sum is $0$.
:::

::: solution exr:rax-power-numbers
The power of $P$ is $13^2 - 5^2 = 144$, so a tangent has the length $12$ by @prop:rax-power. The power is positive, so $P$ is not between $A$ and $B$, and $\lvert PA \rvert \lvert PB \rvert = 144$. Hence $\lvert PB \rvert = 16$.
:::

::: solution exr:rax-incircle-power
The lines $AE$ and $AF$ touch the incircle, so $\lvert AE \rvert^2 = \operatorname{pow}(A) = \lvert AF \rvert^2$ by @prop:rax-power. Put $x = \lvert AE \rvert = \lvert AF \rvert$, $y = \lvert BF \rvert = \lvert BD \rvert$ and $z = \lvert CD \rvert = \lvert CE \rvert$. The touch points are on the sides, so $x + y = c$, $y + z = a$ and $z + x = b$. Adding gives $x + y + z = s$, so $x = s - a$, $y = s - b$, $z = s - c$. For $a = 14$, $b = 15$, $c = 13$ we have $s = 21$, and the powers of $A$, $B$, $C$ are $7^2 = 49$, $6^2 = 36$ and $8^2 = 64$.
:::

::: solution exr:rax-axis-equation
The difference of the powers is $(x^2 + y^2 - 9) - (x^2 - 12x + 36 + y^2 - 4) = 12x - 41$, so the axis is the line $x = 41/12$. The circles do not meet, because $6 > 3 + 2$ (@prop:cns-two-circles (b)). The point $K = (41/12, 0)$ has the power $1681/144 - 9 = 385/144$, which is positive, as @thm:rax-radical-axis (d) says.
:::

::: solution exr:rax-tangent-midpoints
The circles are not concentric: a common tangent of concentric circles would have the distance $\rho_1$ and the distance $\rho_2$ from the centre, and the circles would be equal. Let $M$ be the midpoint of $ST$. The line $MS$ touches $\Gamma_1$ at $S$, so @prop:rax-power gives $\operatorname{pow}(M, \Gamma_1) = \lvert MS \rvert^2$. In the same way $\operatorname{pow}(M, \Gamma_2) = \lvert MT \rvert^2 = \lvert MS \rvert^2$. So $M$ is on the radical axis, and all such midpoints are on this one line.
:::

::: solution exr:rax-cevian-circles
Let $A'$ and $B'$ be the feet of the altitudes from $A$ and $B$, and let $\omega$ and $\omega'$ be the circles with the diameters $AD$ and $BE$. The foot $A'$ is on $BC$, so $A' \ne A$. The point $A'$ is on $\omega$, by @cor:cir-semicircle (b) when $A' \ne D$, and because $D$ is on $\omega$ when $A' = D$. So the line $AA'$ meets $\omega$ at $A$ and $A'$, and $\operatorname{pow}(H, \omega) = \overline{HA} \cdot \overline{HA'}$ by @prop:rax-power. In the same way $\operatorname{pow}(H, \omega') = \overline{HB} \cdot \overline{HB'}$. These products are equal by @ex:rax-orthocentre. The centres differ: if the midpoints of $AD$ and $BE$ were equal, $ABDE$ would be a parallelogram, and $AE \parallel BD$, but these lines meet at $C$. So $H$ is on the radical axis.
:::

::: solution exr:rax-two-points-line
The points $A$ and $B$ are on the same side of $t$, so $P$ is not between them, and $\overline{PA} \cdot \overline{PB} = \lvert PA \rvert \lvert PB \rvert > 0$ (@lem:rax-directed-rules (d)). If a circle through $A$ and $B$ touches $t$ at $T$, then @prop:rax-power for the lines $AB$ and $t$ gives $\lvert PT \rvert^2 = \lvert PA \rvert \lvert PB \rvert$. So $T$ is one of the two points $T_1$, $T_2$ of $t$ at the distance $\sqrt{\lvert PA \rvert \lvert PB \rvert}$ from $P$. Conversely, $T_i \ne P$ is not on $AB$, so one circle passes through $A$, $B$, $T_i$ (@prop:cir-three-points), and it touches $t$ at $T_i$ by @prop:rax-tangent-converse (a). The two circles touch $t$ at different points, so they are different.
:::

::: solution exr:rax-power-difference
By @lem:rax-difference, the condition is $\delta(P) = h/(2d)$, that is, the foot $F$ of the perpendicular from $P$ to $O_1 O_2$ is the point with $\overline{KF} = h/(2d)$. These points $P$ form the perpendicular to $O_1 O_2$ at this point $F$, and it is parallel to the radical axis or equal to it. For $P = O_2$, the difference is $(d^2 - \rho_1^2) - (0 - \rho_2^2) = d^2 - \rho_1^2 + \rho_2^2$.
:::

::: solution exr:rax-construct-axis
*Construction.* Choose $A_1$ on $\Gamma_1$ and $A_2$ on $\Gamma_2$, both on the same side of the line $O_1 O_2$, and draw the perpendicular bisector $b$ of $A_1 A_2$. Choose $S$ on $b$, not on the lines $O_1 O_2$, $O_1 A_1$, $O_2 A_2$. Draw the circle $\Sigma$ with the centre $S$ through $A_1$ and $A_2$. Draw the line $g_1$ through the two common points of $\Sigma$ and $\Gamma_1$, and the line $g_2$ for $\Sigma$ and $\Gamma_2$. Let $R$ be their common point. The radical axis is the perpendicular from $R$ to $O_1 O_2$.

*Proof.* A choice of $S$ exists: $b$ is not $O_1 O_2$, because $A_2$ is not the reflection of $A_1$ in it. It is not $O_1 A_1$ or $O_2 A_2$, because $A_1, A_2 \notin b$. So $b$ meets each of the three lines at most once. The circles $\Sigma$ and $\Gamma_1$ have the common point $A_1$. The point $S$ is not on $O_1 A_1$, so $S O_1 A_1$ is a triangle, and its triangle inequalities (@thm:iso-triangle-inequality) are strict. So by @prop:cns-two-circles (a) the circles have two common points, and $g_1$ is their radical axis by @thm:rax-radical-axis (b). The same holds for $g_2$. The centres $O_1$, $O_2$, $S$ are not collinear. So by @thm:rax-radical-centre (a) the lines $g_1$, $g_2$ meet at the radical centre $R$, and $R$ has equal powers for $\Gamma_1$ and $\Gamma_2$. By @thm:rax-radical-axis (a) the axis is the line through $R$ perpendicular to $O_1 O_2$.
:::

::: solution exr:rax-equal-powers-three
Let the incircle touch $CA$ at $E$ and $AB$ at $F$. By @exr:rax-incircle-power, $\lvert AE \rvert = \lvert AF \rvert = s - a$, so the circle $\omega_A$ with the centre $A$ and the radius $s - a$ passes through $E$ and $F$. The radius $IE$ is perpendicular to $CA$ by @thm:cir-tangent-radius (b), so @thm:pyt-similar gives $\lvert IA \rvert^2 = (s - a)^2 + r^2$. Hence $\operatorname{pow}(I, \omega_A) = r^2$, and in the same way for $\omega_B$ and $\omega_C$. The equation $\lvert IA \rvert^2 = (s - a)^2 + r^2$ says that the incircle and $\omega_A$ are orthogonal (@prop:rax-orthogonal). By @cor:rax-orthogonal-three, the incircle is the only circle orthogonal to all three. For the triangle with the sides $13$, $14$, $15$, the common power is $r^2 = 16$.
:::

::: solution exr:rax-limit-points
The difference of the powers is $(x^2 + y^2 - 1) - (x^2 - 8x + 16 + y^2 - 4) = 8x - 13$, so $\ell$ is the line $x = 13/8$, and $K = (13/8, 0)$. Then $c = \operatorname{pow}(K, \Gamma_1) = 169/64 - 1 = 105/64 > 0$. The limit points are $(13/8 \pm \sqrt{105}/8, 0)$, about $(0.344, 0)$ and $(2.906, 0)$. The first is inside $\Gamma_1$, as $0.344 < 1$, and outside $\Gamma_2$. The second is inside $\Gamma_2$, as $\lvert 4 - 2.906 \rvert < 2$, and outside $\Gamma_1$.
:::

::: solution exr:rax-apollonius
The condition $\lvert PA \rvert^2 = k^2 \lvert PB \rvert^2$ for $P = (x, y)$ is $(x + 1)^2 + y^2 = k^2 ((x - 1)^2 + y^2)$, that is,
$$ x^2 + y^2 + 2ux + 1 = 0 , \qquad u = \frac{1 + k^2}{1 - k^2} . $$
As $\lvert u \rvert > 1$, this is the circle with the centre $(-u, 0)$ and $\rho^2 = u^2 - 1 > 0$. Its power at the origin $K$ is $u^2 - \rho^2 = 1$. By @prop:rax-limit-points (a) it belongs to the coaxal set with the axis $\ell$ (the $y$-axis), the line $m$ (the $x$-axis) and $c = 1$, whose limit points are $(\pm 1, 0)$. A circle through $A$ and $B$ has its centre on the perpendicular bisector $\ell$ of $AB$, and its power at $K$ is $\overline{KA} \cdot \overline{KB} = -1$. So it is in $\mathcal{F}'$, and @prop:rax-orthogonal-family (b) ends the proof.
:::

::: hint exr:rax-cyclic-axes
Take the circle $\Omega$ through $A$, $B$, $C$, $D$ and the circles $PAB$ and $PCD$. Their radical axes are $AB$, $CD$ and $PQ$. As $AB$ and $CD$ are different lines with a common point, @thm:rax-radical-centre (b) shows that the centres are not collinear. Then $E$ is the radical centre.
:::

::: hint exr:rax-gauss-bodenmiller
Take a triangle made by three of the four lines. Each diagonal joins a vertex of this triangle to a point of the opposite side line. As in @exr:rax-cevian-circles and @ex:rax-orthocentre, the orthocentre has the same power for the three circles. Do this for two triangles that share a vertex where two lines that are not perpendicular meet, and show that their orthocentres are different. Then two points have equal powers for every two of the circles. The proof of @exr:rax-cevian-circles works for every triangle and for points on the side lines. The centres are different: two diagonals with a common midpoint would be the diagonals of a parallelogram, but no two of the lines are parallel.
:::

::: hint exr:rax-imo2008
The circles through $H$ with the centres at the midpoints of $BC$ and $CA$ both pass through $H$, and their line of centres is parallel to $AB$. So their radical axis is the altitude from $C$, and $C$ has equal powers. By @thm:rax-power-converse, $A_1$, $A_2$, $B_1$, $B_2$ are on one circle. Its centre is on the perpendicular bisectors of $A_1 A_2$ and $B_1 B_2$, so it is the circumcentre $O$. Do the same for the other pairs.
:::

::: hint exr:rax-imo2000
Let $MN$ meet $AB$ at $K$. The powers give $\lvert KA \rvert^2 = \lvert KB \rvert^2$, so $K$ is the midpoint of $AB$. The points $P$ and $Q$ are on the line $CD$, which is parallel to $AB$, so $M$ is the midpoint of $PQ$. With the tangent at $A$ and $AB \parallel CD$, show that $AB$ bisects the angle $EAM$, and in the same way at $B$. Then $E$ is the reflection of $M$ in $AB$, and $EM$ is the perpendicular bisector of $PQ$.
:::
