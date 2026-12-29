---
title: Solutions
---

## Check yourself

::: answer chk:bry-areas
1. The midpoint of $AB$ is $(\tfrac12, \tfrac12, 0)$. The triple $(3 : -1 : 2)$ has the sum $4$, so the point is $(\tfrac34, -\tfrac14, \tfrac12)$. The signs are $(+, -, +)$. So the point is on the side of $A$ of $BC$ and on the side of $C$ of $AB$, but not on the side of $B$ of $CA$. It is in the region that borders the side $CA$ from outside.
2. Its sum is $0$. The triple gives the displacement $A - B$, a vector, and no point.
:::

::: answer chk:bry-lines
1. By @prop:bry-line (c), the determinant with the rows $(x, y, z)$, $(1, 1, 1)$, $(a, b, c)$ gives $(c - b)x + (a - c)y + (b - a)z = 0$. The coefficients are not all equal, since the triangle is not equilateral.
2. With @prop:bry-parallel, $\mathbf{w}$ for $(1, -1, 0)$ and $(0, 1, -2)$ is $(2, 2, 1)$, with the sum $5$. The point is $(\tfrac25, \tfrac25, \tfrac15)$.
3. The determinant is $0 - \tfrac12 (0 - \tfrac14) + \tfrac12 (\tfrac14 - 0) = \tfrac14$, so the area is $\tfrac14 [ABC]$. This is the triangle of the midpoints.
:::

::: answer chk:bry-distance
1. The displacement $M_a - A$ is $(-1, \tfrac12, \tfrac12)$, so $\lvert AM_a \rvert^2 = -\tfrac14 a^2 + \tfrac12 b^2 + \tfrac12 c^2 = \tfrac14 (2b^2 + 2c^2 - a^2)$.
2. Take $\mathbf{d} = (-2, 1, 1)$ and $\mathbf{e} = (0, -1, 1)$, both not $\mathbf{0}$. The right side of @prop:bry-perpendicular is $a^2 (1 - 1) + b^2 (0 - 2) + c^2 (2 + 0) = 2(c^2 - b^2)$. It is $0$ exactly when $b = c$.
:::

::: answer chk:bry-circles
1. For $G = (\tfrac13, \tfrac13, \tfrac13)$, @thm:bry-circle (a) with $u = v = w = 0$ gives $-\tfrac19 (a^2 + b^2 + c^2)$. So $\lvert OG \rvert^2 = R^2 - \tfrac19 (a^2 + b^2 + c^2)$.
2. The difference of the powers is $-\tfrac12 (S_A x + S_B y + S_C z)$. For a triangle that is not equilateral, $S_A$, $S_B$, $S_C$ are not all equal, so the difference is not constant and the centres are different. The axis is $S_A x + S_B y + S_C z = 0$. For $b = c \ne a$, its direction $(0, S_A - S_B, S_B - S_A)$ is that of $BC$.
:::

::: answer chk:bry-conjugates
1. The Gergonne point is inside, so it is off the side lines and off $\Gamma$. Its conjugate is $\bigl( a^2 (s - a) : b^2 (s - b) : c^2 (s - c) \bigr)$.
2. With $x = 0$, the equation $c^2 y + b^2 z = 0$ gives the triple $(0, b^2, -c^2)$, with the sum $b^2 - c^2$. If $b \ne c$, the point is $(0 : b^2 : -c^2)$. For $b = c$ the sum is $0$, and the tangent is parallel to $BC$.
3. The coefficients are $(a - b)^2$, $0$, $0$, so the axis is $x = 0$, the line $BC$. Both circles pass through $M_a$: the incircle touches $BC$ at $D = M_a$ (@prop:tcc-touch-points), and $M_a$ is one of the nine points. Both centres are on the axis of symmetry, which is perpendicular to $BC$ at $M_a$. So both circles touch $BC$ at $M_a$, and $BC$ is the radical axis.
:::

::: answer chk:bry-choice
1. The triple $(-196, 450, 338)$ has the sum $592$, so $S = (-\tfrac{49}{148}, \tfrac{225}{296}, \tfrac{169}{296})$.
2. With $y = 0$, the equation $2c^2 x + a^2 z = 0$ gives the triple $(a^2, 0, -2c^2)$. If $a^2 \ne 2c^2$, its sum is not $0$, and the point is $(a^2 : 0 : -2c^2)$. If $a^2 = 2c^2$, the sum is $0$, and $BM$ is parallel to $AC$.
:::

## Solutions to the exercises

::: solution exr:bry-ten-points
$M_a = (0 : 1 : 1)$, $M_b = (1 : 0 : 1)$, $M_c = (1 : 1 : 0)$. The feet of the altitudes are $(0 : S_C : S_B)$, $(S_C : 0 : S_A)$, $(S_B : S_A : 0)$, as in @ex:bry-feet-circle. As in the proof of @prop:bry-centres, $D = (0 : s - c : s - b)$ and $D' = (0 : s - b : s - c)$. As for $I_a$ in @prop:bry-centres, $I_b = (a : -b : c)$ and $I_c = (a : b : -c)$.
:::

::: solution exr:bry-regions
The triple $(1 : 1 : -3)$ has the sum $-1$ and gives $(-1, -1, 3)$, the same as $(-1 : -1 : 3)$. Its signs $(-, -, +)$ mark the region at the vertex $C$, opposite the triangle. The triple $(2 : -1 : 1)$ gives $(1, -\tfrac12, \tfrac12)$, in the region that borders $CA$ from outside.
:::

::: solution exr:bry-midline
The determinant with the rows $(x, y, z)$, $(1, 0, 1)$, $(1, 1, 0)$ is $-x + y + z$, so the line is $x = y + z$. With $BC$, that is $x = 0$, the determinant with the rows $(1, 1, 1)$, $(1, -1, -1)$, $(1, 0, 0)$ is $0$. By @prop:bry-parallel (a) the lines are parallel. The median is $y = z$, so the meeting point is $(2 : 1 : 1)$, the midpoint of $AM_a$.
:::

::: solution exr:bry-incentre-distance
The displacement $I - A$ is $\tfrac{1}{2s} (-(b + c), b, c)$. By @thm:bry-distance,
$$ 4s^2 \lvert AI \rvert^2 = -a^2 bc + b^2 c (b + c) + c^2 b (b + c) = bc \bigl( (b + c)^2 - a^2 \bigr) = bc \cdot 2(s - a) \cdot 2s . $$
So $\lvert AI \rvert^2 = bc(s - a)/s$.
:::

::: solution exr:bry-euler-line
As $a^2 = S_B + S_C$, the first entry of $O$ is $S_A S_B + S_A S_C = \sigma - S_B S_C$, and the same holds for the others. So the row of $O$ is $\sigma$ times the row of $G$ minus the row of $H$. The determinant is linear in each row, since each of its six products has one entry from each row. So it is $\sigma$ times a determinant with two rows $G$ minus a determinant with two rows $H$, that is $0$. By @prop:bry-area-formula, $O$, $G$, $H$ are collinear.
:::

::: solution exr:bry-nagel-line
The normalized triple of $N_a$ is $\tfrac1s (s - a, s - b, s - c) = (1, 1, 1) - \tfrac1s (a, b, c)$. This is $3G - 2I$, since $G = \tfrac13 (1, 1, 1)$ and $I = \tfrac{1}{2s} (a, b, c)$. So $N_a - G = -2(I - G)$. If you have read Chapter 6, compare with @thm:hmt-nagel-line.
:::

::: solution exr:bry-bisector-length
The displacement from $A$ to the foot is $(-1, \tfrac{b}{b + c}, \tfrac{c}{b + c})$. By @thm:bry-distance the squared length is $-\tfrac{a^2 bc}{(b + c)^2} + \tfrac{b^2 c}{b + c} + \tfrac{c^2 b}{b + c} = bc \bigl( 1 - \tfrac{a^2}{(b + c)^2} \bigr)$, as in @cor:lgt-bisector.
:::

::: solution exr:bry-euler-formula
For $I = \tfrac{1}{2s} (a, b, c)$, @thm:bry-circle (a) gives the power $-\tfrac{1}{4s^2} (a^2 bc + b^2 ca + c^2 ab) = -\tfrac{abc}{2s}$. By @prop:law-area and @thm:law-sines-circle, $K = \tfrac12 ab \sin C$ with $\sin C = c/(2R)$, so $abc = 4RK$, and $K = rs$ (@prop:tcc-exradius (c)). So the power is $-2Rr$. By @def:cir-power it is $\lvert OI \rvert^2 - R^2$.
:::

::: solution exr:bry-incircle-touch
With $x = 0$ the equation is $-a^2 yz + \bigl( (s - b)^2 y + (s - c)^2 z \bigr)(y + z) = 0$. As $a = (s - b) + (s - c)$, the coefficient of $yz$ is $(s - b)^2 + (s - c)^2 - a^2 = -2(s - b)(s - c)$. So the left side is $\bigl( (s - b) y - (s - c) z \bigr)^2$. It is $0$ only for $(0 : s - c : s - b) = D$.
:::

::: solution exr:bry-excircle
Let $E_a$ and $D'$ be the touch points on the lines $CA$ and $BC$. As in the proof of @cor:bry-circles-named (b), the power of a vertex is the square of its tangent length. By @prop:tcc-tangent-lengths these are $\lvert AE_a \rvert = s$, $\lvert BD' \rvert = s - c$, $\lvert CD' \rvert = s - b$.
:::

::: solution exr:bry-line-oi
The points $O$ and $I$ are different, since the triangle is not equilateral (@thm:tcc-euler-relation (c)). By @prop:bry-line (c), the first coefficient of the line through $I = (a : b : c)$ and $O = (a^2 S_A : b^2 S_B : c^2 S_C)$ is $bc(c S_C - b S_B)$. Now
$$ 2(c S_C - b S_B) = (c - b) a^2 + b^3 - c^3 + bc(b - c) = (b - c) \bigl( (b + c)^2 - a^2 \bigr) , $$
and $(b + c)^2 - a^2 = 4s(s - a)$. So the coefficient is $2s \cdot bc(b - c)(s - a)$. The other two follow by the cyclic shift. For $b = c \ne a$ the line is $ab(a - b)(s - b)(z - y) = 0$, that is $y = z$, the axis of the triangle.
:::

::: solution exr:bry-bic-circle
The powers of $B$ and $C$ are $0$. By @exr:bry-euler-formula the quadratic part at $I$ is $\tfrac{abc}{2s}$, so $u \cdot \tfrac{a}{2s} = \tfrac{abc}{2s}$ and $u = bc$. For $I_a = \tfrac{1}{2(s - a)} (-a, b, c)$, the power is
$$ -\frac{abc}{2(s - a)} - \frac{abc(a - b - c)}{4(s - a)^2} = -\frac{abc}{2(s - a)} + \frac{abc}{2(s - a)} = 0 . $$
So $B$, $C$, $I$, $I_a$ are concyclic, as @cor:tcc-incentre-excentre also shows.
:::

::: solution exr:bry-touch-area
$D = (0 : s - c : s - b)$, $E = (s - c : 0 : s - a)$, $F = (s - b : s - a : 0)$, with the sums $a$, $b$, $c$. The determinant is $(s - c)(s - a)(s - b) + (s - b)(s - c)(s - a) = 2(s - a)(s - b)(s - c)$. By @prop:bry-area-formula, $[DEF]/[ABC] = 2(s - a)(s - b)(s - c)/(abc)$. The right triangle $AFI$ has the legs $r$ and $s - a$ (@prop:tcc-tangent-lengths). So @thm:pyth-theorem and @exr:bry-incentre-distance give $r^2 = bc(s - a)/s - (s - a)^2$. As $bc - s(s - a) = (s - b)(s - c)$, this is $r^2 s = (s - a)(s - b)(s - c)$. Also $abc = 4RK = 4Rrs$, as in @exr:bry-euler-formula. The ratio is $2r^2 s/(4Rrs) = r/(2R)$.
:::

::: solution exr:bry-symmedian-squares
By @thm:bry-areas and the sign rule, $d_a = 2Kx/a$, $d_b = 2Ky/b$, $d_c = 2Kz/c$ for the normalized $(x, y, z)$. So $a d_a + b d_b + c d_c = 2K(x + y + z) = 2K$. Expand both sides to check that
$$ \begin{aligned} &(a^2 + b^2 + c^2)(d_a^2 + d_b^2 + d_c^2) - (a d_a + b d_b + c d_c)^2 \\ &\quad = (a d_b - b d_a)^2 + (b d_c - c d_b)^2 + (c d_a - a d_c)^2 . \end{aligned} $$
The right side is at least $0$, so $d_a^2 + d_b^2 + d_c^2 \ge 4K^2/(a^2 + b^2 + c^2)$. Equality holds exactly when $d_a : d_b : d_c = a : b : c$, that is when $x : y : z = a^2 : b^2 : c^2$. This is the symmedian point (@prop:bry-centres).
:::

::: solution exr:bry-newton-line
The fourth line passes through no vertex and is parallel to no side, so $p$, $q$, $r$ are different and not $0$. It meets $BC$, $CA$, $AB$ at $(0 : r : -q)$, $(-r : 0 : p)$, $(q : -p : 0)$. The midpoints of the diagonals are $(r - q : r : -q)$, $(-r : p - r : p)$, $(q : -p : q - p)$. The three rows add up to $(0, 0, 0)$. So the first row is minus the sum of the two others. As in @exr:bry-euler-line, the determinant splits into two determinants with two equal rows. So it is $0$, and the midpoints are collinear by @prop:bry-area-formula.
:::

::: hint exr:bry-imo1991
By @eq:bry-foot, $A' = (0 : b : c)$, and $I = (aA + (b + c)A')/(a + b + c)$. So $\lvert AI \rvert / \lvert AA' \rvert = (b + c)/(2s)$. The three ratios add up to $2$, and each is more than $\tfrac12$ by the triangle inequality. The mean inequality for three numbers (@thm:ieq-mean-three) gives the upper bound. For the lower bound, write the ratios as $\tfrac12 + \alpha$, $\tfrac12 + \beta$, $\tfrac12 + \gamma$ with $\alpha + \beta + \gamma = \tfrac12$, and expand the product. Equality on the right holds for the equilateral triangle.
:::
