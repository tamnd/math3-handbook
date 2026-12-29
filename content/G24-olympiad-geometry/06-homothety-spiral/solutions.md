---
title: Solutions
---

## Answers to the checks

::: answer chk:hmt-homothety
1. The point is $(1, 0) - 2\,(1, 3) = (-1, -6)$.
2. Here $k_1 = -1$ and $k_2 = 2$, so $k_1 k_2 = -2 \ne 1$. By @prop:hmt-composition (a) the result is the homothety with the factor $-2$ and the centre $(4 O_1 - O_2)/3$.
3. $C' - B' = \tfrac12 (B - C) = -\tfrac12 (C - B)$, so $k = -\tfrac12$. The centre is $(A' + \tfrac12 A)/\tfrac32 = (2A' + A)/3 = \tfrac13 (A + B + C)$, the centroid $G$.
:::

::: answer chk:hmt-two-circles
1. $I = (2 \cdot 0 + 1 \cdot 6)/3 = 2$ and $E = (1 \cdot 6 - 2 \cdot 0)/(1 - 2) = -6$. So $I = (2, 0)$ and $E = (-6, 0)$.
2. $\lvert O_1 I \rvert = 4 \cdot 5/6 = 10/3 < 4$, so $I$ is inside $\omega_1$, and no line through $I$ touches $\omega_1$. There are no common tangents through $I$. $E = 2O_2 - O_1$ has the distance $10 > 4$ from $O_1$, so two lines through $E$ touch $\omega_1$. By @prop:hmt-common-tangents (c) both touch $\omega_2$.
3. Here $d = r_1 + r_2$, so the point of contact $T$ is $I$ by @prop:hmt-tangent-circles. The common tangent at $T$ passes through $T = I$.
:::

::: answer chk:hmt-triangle
1. The angle at $A$ is right, so $O = (3, 4)$ is the midpoint of $BC$, and $H = A = (0, 0)$. $G = (2, \tfrac83)$. The image of $O$ is $G - \tfrac12 (O - G) = (\tfrac32, 2)$, and this is the midpoint of $OH$.
2. $s = 21$ and $s - a = 7$, so the factor is $3$. The altitude from $A$ is $12$, since $13^2 - 5^2 = 15^2 - 9^2 = 144$ and $5 + 9 = 14$. So the area is $\tfrac12 \cdot 14 \cdot 12 = 84$, so $r = 84/21 = 4$ and $r_a = 84/7 = 12 = 3r$.
3. The proof of @prop:hmt-diameter shows that the signed distance from $D^*$ to $BC$ is $2r > 0$.
:::

::: answer chk:hmt-spiral
1. $w = (d - c)/(b - a) = 4i/2 = 2i$, and $o = (c - wa)/(1 - w) = (4 + 2i)/(1 - 2i) = 2i$.
2. The line $AB$ is the real axis and $CD$ is the line $\operatorname{Re} z = 4$, so $X = 4$. The circle $XAC$ has the centre $2 + i$ and $r^2 = 5$, and $\lvert 2i - (2 + i) \rvert^2 = 5$. The circle $XBD$ has the centre $3 + 3i$ and $r^2 = 10$, and $\lvert 2i - (3 + 3i) \rvert^2 = 10$.
3. The map must have $w = (d - c)/(b - a)$ and $v = c - wa$, and $w$ is real by @eq:hmt-arg. It is a spiral similarity exactly when $w \ne 1$; then it is a homothety with the factor $w$. For $w = 1$ it is the translation by $c - a$.
:::

::: answer chk:hmt-same-sense
1. $A' = 4$, $B' = 4 + 2i$, $C' = 2$. The midpoints are $2$, $\tfrac52 + i$ and $1 + \tfrac12 i$. Then $(1 + \tfrac12 i - 2)/(\tfrac52 + i - 2) = (-1 + \tfrac12 i)/(\tfrac12 + i) = i$, and $(c - a)/(b - a) = i/1 = i$.
2. Here $w = 3$, so $t(w - 1) = -1$ gives $t = -\tfrac12$. The point is $o = 2/(1 - 3) = -1$.
3. For a translation $w = 1$, so $t(w - 1) = 0 \ne -1$ for every $t$.
:::

## Solutions to the exercises

::: solution exr:hmt-coordinates
$h(X) = (2, 1) + 3(X - (2, 1))$, so $h(4, -1) = (2, 1) + 3(2, -2) = (8, -5)$. The image of the line $y = x$ is a parallel line (@prop:hmt-image (b)). It contains $h(0, 0) = (-4, -2)$, so it is the line $y = x + 2$. The image of the circle is the circle with the centre $h(3, 1) = (5, 1)$ and the radius $3$ (@prop:hmt-image (c)).
:::

::: solution exr:hmt-two-homotheties
$h_1(z) = 2z$ and $h_2(z) = 3 - \tfrac12 (z - 3) = \tfrac92 - \tfrac12 z$. So $h_2(h_1(z)) = \tfrac92 - z$, the half turn about $\tfrac94$, and $h_1(h_2(z)) = 9 - z$, the half turn about $\tfrac92$. The centres differ, so the order matters. With the factor $\tfrac12$, $h_2(z) = \tfrac32 + \tfrac12 z$. Then $h_2(h_1(z)) = z + \tfrac32$ and $h_1(h_2(z)) = z + 3$. These are translations, as @prop:hmt-composition (b) says for $k_1 k_2 = 1$.
:::

::: solution exr:hmt-centres-numbers
By @prop:hmt-two-circles, $I = (2 \cdot 0 + 3 \cdot 10)/5 = 6$ and $E = (3 \cdot 10 - 2 \cdot 0)/(3 - 2) = 30$. So $I = (6, 0)$ and $E = (30, 0)$. By @thm:cir-tangent-radius and Pythagoras, a tangent from $E$ to $\omega_1$ has the length $\sqrt{30^2 - 3^2} = 9\sqrt{11}$, and a tangent from $I$ has the length $\sqrt{6^2 - 3^2} = 3\sqrt3$.
:::

::: solution exr:hmt-spiral-numbers
$w = (d - c)/(b - a) = (1 + i)/2$, so the ratio is $\lvert w \rvert = 1/\sqrt2$ and the angle is $45^\circ$. The centre is $o = (c - wa)/(1 - w) = \bigl(i - \tfrac12 (1 + i)\bigr) \big/ \tfrac12 (1 - i) = -1$. The line $AB$ is the real axis, and the line $CD$ is $i + t(1 + i)$, which meets it at $t = -1$. So $X = -1 = O$. The point $X$ is none of the four points, so the circles are $XAC$ and $XBD$. The first has the centre $0$ and the radius $1$, the second the centre $1$ and the radius $2$. The distance of the centres is $1 = 2 - 1$, so the circles touch at $X$, and $O = X$ is the touching case of @thm:hmt-spiral-centre (b).
:::

::: solution exr:hmt-square
Take a point $S$ on $AB$ near $B$, let $P$ be its foot on $BC$, and draw the square $SPQT$ with $Q$ on the ray $PC$ and $T$ above $BC$. Then $T$ is on the side of $AB$ that contains $C$, so the ray $BT$ lies inside the angle at $B$ and meets $AC$ at a point $T'$. The homothety with the centre $B$ and the factor $\lvert BT' \rvert / \lvert BT \rvert$ takes the square to a square $S'P'Q'T'$ (@prop:hmt-image). Here $S'$ is on the ray $BA$, $P'$ and $Q'$ are on the ray $BC$, and $T'$ is on $AC$. Its top side lies at the height $x < h$, so $S'$ is on the side $AB$. The angles at $B$ and $C$ are acute, so the feet of the points of $AB$ and $AC$ on the line $BC$ lie on the side $BC$. This puts $P'$ and $Q'$ on $BC$.

The line at the height $x$ meets $AB$ and $AC$ in the images of $B$ and $C$ under the homothety with the centre $A$ and the factor $(h - x)/h$. So $x = \lvert S'T' \rvert = a(h - x)/h$, and $x = ah/(a + h)$.
:::

::: solution exr:hmt-follower
Let $M = \tfrac12 (A + B)$. Then $G = \tfrac23 M + \tfrac13 P = M + \tfrac13 (P - M)$, so $G$ is the image of $P$ under the homothety with the centre $M$ and the factor $\tfrac13$. By @prop:hmt-image (c), $G$ moves on the whole circle with the centre $M + \tfrac13 (K - M)$ and the radius $\rho/3$.
:::

::: solution exr:hmt-touch-two-sides
Put $V = 0$ and let the bisector be the positive real axis, so that the sides are the rays through $e^{i\varphi}$ and $e^{-i\varphi}$ with $0 < \varphi < 90^\circ$. The centre $K$ of a circle that touches a line is at the distance of the radius from it. So the centre of a circle that touches both sides lies on a bisector of the two lines. Its points of contact are the feet of $K$ on the lines, and they lie on the rays only when $K = u > 0$ is on the positive real axis. Then the radius is $u \sin\varphi$. So these circles are the images of the circle $\omega_0$ with the centre $1$ and the radius $\sin\varphi$ under the homotheties with the centre $V$ and the factors $u > 0$.

Such a circle passes through $P$ exactly when $P/u$ is on $\omega_0$. Let the ray $VP$ make the angle $\psi$ with the bisector, $\lvert \psi \rvert < \varphi$. The line $VP$ has the distance $\sin\lvert\psi\rvert < \sin\varphi$ from the centre $1$, so it meets $\omega_0$ at two points $s_1 e^{i\psi}$ and $s_2 e^{i\psi}$. The numbers $s_j$ solve $s^2 - 2s\cos\psi + \cos^2\varphi = 0$, so $s_1 s_2 > 0$ and $s_1 + s_2 > 0$, and both points are on the ray $VP$. Each gives one factor $u_j = \lvert VP \rvert / s_j$, and so there are exactly two circles. To construct them, draw one circle that touches both sides, mark its two points on the ray $VP$, and apply the homotheties at $V$ that take these points to $P$.
:::

::: solution exr:hmt-excircle
Let $h$ be the homothety with the centre $A$ and the factor $\lambda = (s - a)/s$, with $0 < \lambda < 1$. By @prop:hmt-diameter (a), $h$ takes the excircle opposite $A$ to the incircle. The line $BC$ touches the excircle, so $h(BC)$ is a line parallel to $BC$ that touches the incircle (@prop:hmt-image). It is not $BC$, because its signed distance from $BC$ is $(1 - \lambda)$ times that of $A$. So $h(BC)$ is the line $B'C'$, and $h(B)$, which is on $AB$ and on this line, is $B'$. In the same way $h(C) = C'$. So $\lvert B'C' \rvert = \lambda a = a(s - a)/s$.

The homothety takes $ABC$ to $AB'C'$. It has a positive factor, so it keeps the order of points on each ray from $A$. So it takes the circle that touches $BC$ and the lines $AB$ and $AC$ beyond $B$ and $C$ to the circle with the same property for $AB'C'$. This means that the incircle of $ABC$ is the excircle of $AB'C'$ opposite $A$.
:::

::: solution exr:hmt-johnson
Let the centres be $O_1$, $O_2$, $O_3$; they are different because the circles are. The point $P_{ij} = O_i + O_j - P$ has $\lvert P_{ij} - O_i \rvert = \lvert O_j - P \rvert = \rho$ and $\lvert P_{ij} - O_j \rvert = \rho$, so it is on both circles. It is not $P$, since $P_{ij} = P$ would make $P$ the midpoint of $O_i O_j$, and then the circles touch at $P$. Two circles meet in at most two points, so $P_{ij}$ is the second common point.

Put $S = O_1 + O_2 + O_3$. Then $P_{ij} = (S - P) - O_k$, where $k$ is the third index. The circle with the centre $P$ and the radius $\rho$ contains $O_1$, $O_2$, $O_3$. The half turn $Z \mapsto (S - P) - Z$ takes it to the circle with the centre $S - 2P$ and the radius $\rho$. This circle contains the three points $P_{ij}$.
:::

::: solution exr:hmt-two-squares
Put $A = 0$. The squares are counterclockwise, so $d = ib$ and $d' = ib'$. Then $d' - d = i(b' - b)$, and $b' \ne b$ because $B'$ is not on $AB$. So $\lvert DD' \rvert = \lvert BB' \rvert$, and the lines are perpendicular by @eq:hmt-arg. In particular they meet at one point $Y$.

The map $z \mapsto iz$ is a spiral similarity with the centre $A$ that takes $B$ to $D$ and $B'$ to $D'$. Apply @thm:hmt-spiral-centre to the segments $BB'$ and $DD'$; here $B \ne D$ and $B' \ne D'$. By part (b) the centre $A$ lies on the circle $\Gamma_B$. If $Y$ is not $B$ or $D$, this is the circle $YBD$. It contains $A$, $B$, $D$, so it is the circumcircle of $ABCD$, and $Y$ lies on it. If $Y$ is $B$ or $D$, then $Y$ is a vertex of the square and lies on the circumcircle too. The same argument with $\Gamma_{B'}$ puts $Y$ on the circumcircle of $AB'C'D'$.
:::

::: solution exr:hmt-monge-again
(a) By @prop:hmt-two-circles, the homothety $h_{12}$ with the centre $E_{12}$ and the factor $r_2/r_1$ takes $\omega_1$ to $\omega_2$. In the same way $h_{23}$, with the centre $E_{23}$ and the factor $r_3/r_2$, takes $\omega_2$ to $\omega_3$. Then $f = h_{23} \circ h_{12}$ takes $\omega_1$ to $\omega_3$, and by @prop:hmt-composition (a) it is a homothety with the factor $k = r_3/r_1 \ne 1$. Its centre lies on the line $E_{12} E_{23}$, or is $E_{12}$ when $E_{12} = E_{23}$. From $f(O_1) = O_3$ the centre is $(O_3 - kO_1)/(1 - k) = (r_1 O_3 - r_3 O_1)/(r_1 - r_3)$, which is $E_{31}$. So the three points lie on one line.

(b) Use the homotheties at $I_{12}$ and $I_{23}$ with the factors $-r_2/r_1$ and $-r_3/r_2$. Their product is again $r_3/r_1 \ne 1$, and the same argument puts $E_{31}$ on the line $I_{12} I_{23}$.
:::

::: solution exr:hmt-chord
Put $B = 0$. A point $z \ne 0$ is on $\omega_1$ exactly when $\lvert z - o_1 \rvert^2 = \lvert o_1 \rvert^2$, that is $\lvert z \rvert^2 = 2\operatorname{Re}(\bar o_1 z)$. Divide by $\lvert z \rvert^2$: this means $\operatorname{Re}(o_1/z) = \tfrac12$. So the points of $\omega_1$ other than $B$ are $z = 2o_1/(1 + i\tau)$, one for each real $\tau$, and those of $\omega_2$ are $2o_2/(1 + i\tau)$. The map is $f(z) = wz$ with $w = o_2/o_1 \ne 1$. It takes the point of $\omega_1$ with the number $\tau$ to the point of $\omega_2$ with the same number.

Let $A$ have the numbers $\alpha$ on $\omega_1$ and $\beta$ on $\omega_2$, so $2o_1/(1 + i\alpha) = a = 2o_2/(1 + i\beta)$. Let $P$ have the number $\tau$ and $Q$ the number $\sigma$. As $P \ne A$ and $Q \ne A$ (the line is not a tangent), $\tau \ne \alpha$ and $\sigma \ne \beta$. Then
$$ p - a = \frac{2o_1\,i(\alpha - \tau)}{(1 + i\tau)(1 + i\alpha)} , \qquad q - a = \frac{2o_2\,i(\beta - \sigma)}{(1 + i\sigma)(1 + i\beta)} , $$
and with $o_2 (1 + i\alpha) = o_1 (1 + i\beta)$ we get
$$ \frac{q - a}{p - a} = \frac{\beta - \sigma}{\alpha - \tau} \cdot \frac{1 + i\tau}{1 + i\sigma} . $$
This is real because $A$, $P$, $Q$ are on one line. Now $(1 + i\tau)(1 - i\sigma) = 1 + \tau\sigma + i(\tau - \sigma)$, so the quotient is real only for $\sigma = \tau$. So $Q = f(P)$.

Then $q - p = (w - 1)p$, so $\lvert PQ \rvert = \lvert o_2 - o_1 \rvert \, \lvert PB \rvert / \lvert o_1 \rvert = (d/r_1)\lvert PB \rvert$, with $d = \lvert O_1 O_2 \rvert$. The chord $PB$ is at most the diameter $2r_1$, so $\lvert PQ \rvert \le 2d$.
:::

::: solution exr:hmt-triangle-squares
A reflection in a line keeps lengths, squares and circles, so we may let $A$, $B$, $C$ run counterclockwise. Put $A = 0$. Then $C$ is on the left of the direction from $A$ to $B$, and the square $ABDE$ is on the right, so $e = -ib$. In the same way $B$ is on the right of the direction from $A$ to $C$, and $g = ic$.

The quarter turn $f(z) = iz$ takes $E$ to $B$ and $C$ to $G$. So $g - b = i(c - e)$. Here $c \ne e$, because $C$ is not on the right of $AB$. So $\lvert BG \rvert = \lvert CE \rvert$, and $BG \perp CE$ by @eq:hmt-arg. In particular the lines meet at one point $Y$.

Apply @thm:hmt-spiral-centre to $f$ and the segments $EC$ and $BG$; here $E \ne B$ and $C \ne G$. By part (b), the centre $A$ lies on the circle $\Gamma_E$. If $Y$ is not $E$ or $B$, this is the circle $YEB$. It contains $A$, $B$, $E$, so it is the circumcircle of $ABDE$, and $Y$ is on it. If $Y$ is $E$ or $B$, then $Y$ is a vertex of the square. The circle $\Gamma_C$ puts $Y$ on the circumcircle of $ACFG$ in the same way.

If the angle at $A$ is right, then $c = itb$ with $t > 0$. So $g = -tb$ is on the line $AB$, and $e = -ib$ is on the line $AC$. The lines $BG$ and $CE$ are then $AB$ and $AC$, and $Y = A$. The two circles touch at $A$, the case $O = X$ of @thm:hmt-spiral-centre (b).
:::

::: hint exr:hmt-cyclic-miquel
The Miquel point $M$ is on the circles $XAD$, $XBC$, $YAB$ and $YCD$. It is not a vertex of the four lines, so $M$ is not $X$, $Y$ or $B$ (@thm:cyq-miquel). By @thm:dan-concyclic on the circles $XBC$, $ABCD$ and $YAB$, $\measuredangle(MB, MX) \equiv \measuredangle(CB, CD) \equiv \measuredangle(AB, AD) \equiv \measuredangle(MB, MY)$. So $M$ is on the line $XY$ (@cor:dan-collinear). The line $XY$ meets the circle $YAB$ at $Y$ and $M$, and $AB$ meets it at $A$ and $B$. So @prop:rax-power gives $\overline{XM} \cdot \overline{XY} = \overline{XA} \cdot \overline{XB} = \lvert XO \rvert^2 - R^2$. In the same way, the circle $XBC$ gives $\overline{YM} \cdot \overline{YX} = \lvert YO \rvert^2 - R^2$. Subtract, and conclude that $\lvert XO \rvert^2 - \lvert XM \rvert^2 = \lvert YO \rvert^2 - \lvert YM \rvert^2$. Then $(X - Y) \cdot (M - O) = 0$. This is Fact 8 in [@zhao2009cq].
:::

::: hint exr:hmt-imo1981
The centres $O_A$, $O_B$, $O_C$ of the circles lie on the bisectors $IA$, $IB$, $IC$, at the distance $\rho$ from two sides. So the side $O_B O_C$ is parallel to $BC$, and the triangle $O_A O_B O_C$ is the image of $ABC$ under the homothety with the centre $I$ and the factor $(r - \rho)/r$. It is not $0$, because the three circles are different. The point $O$ is at the distance $\rho$ from the three centres, so it is the circumcentre of $O_A O_B O_C$. The homothety takes the circumcentre of $ABC$ to $O$.
:::

::: hint exr:hmt-imo1983
The circles meet at two points and have different radii, so both tangents pass through $E$ (@prop:hmt-common-tangents (b)). The homothety $h$ at $E$ with the factor $r_2/r_1$ takes $P_1$, $Q_1$, $M_1$, $O_1$ to $P_2$, $Q_2$, $M_2$, $O_2$. It takes $A$ to a point $A'$ of $C_2$ on the ray $EA$. The power of $E$ on $C_2$, and the right triangle $EP_2O_2$ with the altitude $P_2M_2$, give $\lvert EA \rvert \lvert EA' \rvert = \lvert EP_2 \rvert^2 = \lvert EM_2 \rvert \lvert EO_2 \rvert$. So $A$, $A'$, $M_2$, $O_2$ lie on one circle, with $A$ and $A'$ on the same side of $EO_2$. Deduce that the turn from $AO_1$ to $AM_1$ equals the turn from $AO_2$ to $AM_2$, with the same sense, and add the turn from $AM_1$ to $AO_2$.
:::
