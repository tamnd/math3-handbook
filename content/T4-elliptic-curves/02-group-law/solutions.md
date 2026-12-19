---
title: Solutions
---

## Check yourself

::: answer chk:glaw-group
1. The line $x = 0$ through them has third point $O$, so the sum is $O * O = O$. 2. The line $y = x + 1$ passes through $P = (2, 3)$, $2P = (0, 1)$ and $3P = (-1, 0)$. So $P + 2P = O * 3P = -3P$. 3. It is its own reflection, so it is its own inverse, and it is not $O$.
:::

::: answer chk:glaw-formulas
1. The slope is $\lambda = (0 - 3)/(-1 - 2) = 1$. Then $x_3 = 1 - 2 - (-1) = 0$ and $y_3 = -(1 \cdot (0 - 2) + 3) = -1$. So $(2, 3) + (-1, 0) = (0, -1)$, which is $P + 3P = 4P$ in the table of @fig:glaw-e1-table. 2. Here $-(x, y) = (x, -y - 1)$. So $-(1, 0) = (1, -1)$ and $-(-1, -1) = (-1, 0)$. 3. A point of order 2 equals its own inverse: $y_1 = -y_1 - a_1x_1 - a_3$, that is, $2y_1 + a_1x_1 + a_3 = 0$.
:::

::: answer chk:glaw-associativity
1. Apply $O * {\cdot}$ to both sides. Since $A + B = O * (A * B)$, the left side becomes $(P + Q) + R$ and the right side becomes $P + (Q + R)$. 2. The line $\ell_2$ contains $P + Q$, $R$ and $X$; the line $m_3$ contains $P$, $Q + R$ and $Y$. After the proof, $X = Y$ lies on both. 3. All nine points lie on $E$, and a line that is not a component of $E$ meets it in at most three points by @lem:glaw-line-divides.
:::

::: answer chk:glaw-weierstrass
1. The equation is $[1, 0, 1, 0, 0]$. So $b_2 = 1 + 0 = 1$, $b_4 = 0 + 1 \cdot 1 = 1$ and $b_6 = 1 + 0 = 1$. 2. No. Its discriminant is $-432 = -16 \cdot 27$, which is 0 in $\mathbb{F}_3$. Indeed $x^3 + 1 = (x + 1)^3$ in characteristic 3. 3. With $x$ of weight 2 and $y$ of weight 3, every term has weight 6. The coefficient $a_5$ would multiply a monomial of weight 1, and there is none.
:::

::: answer chk:glaw-j-invariant
1. The equation has $a = 0$, so $c_4 = 0$ and $j = 0$. 2. The scaling $[\tfrac12, 0, 0, 0]$, that is $x = x'/4$ and $y = y'/8$. This gives $y'^2 = x'^3 + 64$. 3. For real $u$ the number $u^6 = (u^3)^2$ is at least 0. In $\mathbb{C}$ every number has six sixth roots.
:::

::: answer chk:glaw-nagell
1. The derivative of $F$ with respect to $z$ at $P = [0 : 1 : 0]$ is $d$, and the other two derivatives are 0 there. The point is nonsingular, so $d \neq 0$. 2. With $k = 9$, $X = 12 \cdot 9/3 = 36$ and $Y = 36 \cdot 9 \cdot 1/3 = 108$. So $(2, 1)$ goes to $(36, 108)$. 3. It sends $Y$ to $-Y$ and keeps $X$. On the model it is the map $P \mapsto -P$.
:::

::: answer chk:glaw-fields
1. One. Its discriminant is $-432 < 0$, so $x^3 + 1$ has one real root, $-1$. 2. $P + 8P = 9P = O$, since $P$ has order 9. 3. Each of the $p$ values of $x$ gives at most two values of $y$, and $O$ adds one.
:::

## Exercises

::: solution exr:glaw-double-three-five
Here $\lambda = 27/10$. Then $x_3 = \lambda^2 - 2x_1 = 729/100 - 6 = 129/100$, and
$$ y_3 = -\left( \lambda(x_3 - x_1) + y_1 \right) = -\left( \frac{27}{10} \cdot \left( -\frac{171}{100} \right) + 5 \right) = -\frac{383}{1000} . $$
So $2P = (129/100, -383/1000)$. On the curve: $(129/100)^3 - 2 = 146689/10^6 = (383/1000)^2$.
:::

::: solution exr:glaw-37a-inverse
Here $a_1 = 0$ and $a_3 = 1$, so $-(x, y) = (x, -y - 1)$, and $-(2, -3) = (2, 2)$. Both give $y^2 + y = 6 = x^3 - x$.
:::

::: solution exr:glaw-delta-32a
The equation is $[0, 0, 0, -1, 0]$. So $b_2 = 0$, $b_4 = -2$, $b_6 = 0$ and $b_8 = -1$. Then $c_4 = 0 - 24(-2) = 48$, $c_6 = 0$, and $\Delta = -8(-2)^3 = 64$. Also $j = 48^3/64 = 110592/64 = 1728$. Since $\Delta = 64 > 0$, the cubic $x^3 - x$ has three real roots $-1, 0, 1$, so $E(\mathbb{R})$ has two components: an oval over $[-1, 0]$ and an unbounded branch over $[1, \infty)$.
:::

::: solution exr:glaw-collinear-sum
If $P$, $Q$, $R$ lie on one line, then $R = P * Q$, so $P + Q = O * R = -R$ and $P + Q + R = O$. Conversely, if $P + Q + R = O$, then $R = -(P + Q) = O * (O * (P * Q))$. Since $O * (O * S) = S$, this is $R = P * Q$. In particular $P * Q = -(P + Q)$.
:::

::: solution exr:glaw-lean-delta
The simp set unfolds `Δ` into the $a_i$, and `norm_num` evaluates the result.

```lean
import Mathlib.AlgebraicGeometry.EllipticCurve.Weierstrass

/-- The curve y^2 = x^3 - x over the rationals. -/
def E32 : WeierstrassCurve ℚ := { a₁ := 0, a₂ := 0, a₃ := 0, a₄ := -1, a₆ := 0 }

example : E32.Δ = 64 := by
  norm_num [E32, WeierstrassCurve.Δ, WeierstrassCurve.b₂, WeierstrassCurve.b₄,
    WeierstrassCurve.b₆, WeierstrassCurve.b₈]
```
:::

::: solution exr:glaw-37a-multiples
Here $a_3 = 1$, $a_4 = -1$ and the other coefficients are 0. For $4P = 3P + P$, the chord through $(-1, -1)$ and $(0, 0)$ is $y = x$, with $\lambda = 1$ and $\nu = 0$. So $x_3 = 1 + 1 - 0 = 2$ and $y_3 = -2 - 0 - 1 = -3$, and $4P = (2, -3)$. For $5P$, the chord through $(2, -3)$ and $(0, 0)$ is $y = -\tfrac32 x$. So $x_3 = \tfrac94 - 2 = \tfrac14$ and $y_3 = \tfrac32 \cdot \tfrac14 - 1 = -\tfrac58$, and $5P = (\tfrac14, -\tfrac58)$. For $6P$, the chord through $(\tfrac14, -\tfrac58)$ and $(0, 0)$ is $y = -\tfrac52 x$. So $x_3 = \tfrac{25}{4} - \tfrac14 = 6$ and $y_3 = \tfrac52 \cdot 6 - 1 = 14$, and $6P = (6, 14)$.
:::

::: solution exr:glaw-xy-weierstrass
Here $b_2 = 1$, $b_4 = 0$, $b_6 = -4$ and $b_8 = -1$, and with $\eta = 2y + x$ the curve is $\eta^2 = 4x^3 + x^2 - 4$. Then $c_4 = 1$ and $c_6 = 863$, and the substitution $x = (X - 3)/36$, $\eta = Y/108$ gives
$$ Y^2 = X^3 - 27X - 46602 . $$
The discriminant of the original equation is $\Delta = -1 \cdot (-1) - 27 \cdot 16 = -431$, and $j = c_4^3/\Delta = -1/431$. For the new equation, $-16(4 \cdot (-27)^3 + 27 \cdot 46602^2) = -938193186816 = 6^{12} \cdot (-431)$. The change has $u = 1/6$, so this is $u^{-12}\Delta$, as @prop:glaw-delta-scale says.
:::

::: solution exr:glaw-j-zero-f7
By @alg:glaw-short-form every curve is a short form, and $j = 0$ means $a = 0$, with $b \neq 0$. A change between short forms is a scaling, with $b' = u^{-6}b = b$, since $u^6 = 1$ in $\mathbb{F}_7^\times$. So the six curves $y^2 = x^3 + b$ are pairwise non-isomorphic. Their point counts are 12, 9, 13, 3, 7 and 4.
:::

::: solution exr:glaw-order-f5
The multiples are listed in @sec:glaw-fields: $P = (0, 1)$, $2P = (4, 2)$, $3P = (2, 1)$, $4P = (3, 4)$, $5P = (3, 1)$, $6P = (2, 4)$, $7P = (4, 3)$, $8P = (0, 4)$ and $9P = O$. The point $(2, 1) = 3P$ has order $9/\gcd(3, 9) = 3$, and $(3, 4) = 4P$ has order $9/\gcd(4, 9) = 9$.
:::

::: solution exr:glaw-flex-order-three
By @exr:glaw-collinear-sum, $P * P = -2P$. The point $P$ is a flex exactly when the tangent at $P$ meets $E$ only at $P$, that is, when $P * P = P$. This says $-2P = P$, or $3P = O$. On $y^2 = x^3 + 1$ the points of order 3 in the group $\mathbb{Z}/6\mathbb{Z}$ of @prop:glaw-e1-z6 are $2P = (0, 1)$ and $4P = (0, -1)$. The tangent there is $y = \pm 1$, which meets the curve where $x^3 = 0$, three times. The point $O$ is always a flex, so the rational flexes are $O$, $(0, 1)$ and $(0, -1)$.
:::

::: solution exr:glaw-sum-cubes-26
With $k = 26$, the point $(3, -1)$ goes to $X = 12 \cdot 26/2 = 156$ and $Y = 36 \cdot 26 \cdot 4/2 = 1872$, on $Y^2 = X^3 - 292032$. The tangent slope there is $39/2$, so $2P = (273/4, -1287/8)$. The map back gives
$$ u = \frac{936 - 1287/8}{6 \cdot 273/4} = \frac{53}{28} , \qquad v = \frac{936 + 1287/8}{6 \cdot 273/4} = \frac{75}{28} . $$
Indeed $53^3 + 75^3 = 148877 + 421875 = 570752 = 26 \cdot 28^3$. So $26 = (53/28)^3 + (75/28)^3$.
:::

::: solution exr:glaw-assoc-thousand
The test `TestAssociativityThousand` in `examples/T4/ellcurve/ellcurve_test.go` does this with a fixed seed. All 1000 triples pass. The $x$-coordinate of $30P$, the largest sum, has 528 digits above the bar and 526 below. The test checks the code, not the law (@pit:glaw-assoc-numbers).
:::

::: solution exr:glaw-cayley-bacharach-distinct
(a) If a line $L = 0$ contained four of the points, then $F_1$ and $F_2$ would vanish at four points of it. By @lem:glaw-line-divides with $d = 3$, the form $L$ would divide both, a common factor.

(b) Let $Q$ be a conic through seven of the points. If $Q$ is a product of two lines over $K$, one of them contains four of the points, against (a). Two conjugate lines over $\bar K$ share at most one $K$-point. So $Q$ is irreducible over $\bar K$, and since $2 \neq 0$ its symmetric matrix is invertible. Over $\bar K$, @prop:cubc-bezout-conic shows that it meets a cubic with no common component in at most six points. So $Q$ divides $F_1$ and $F_2$, a common factor.

(c) The forms $F_1$ and $F_2$ are not multiples of each other, since they have no common factor. With (a) and (b), the hypotheses of @thm:glaw-cayley-bacharach hold, for any order of the nine points.
:::

::: solution exr:glaw-delta-scale
(a) The shift, then the shear, then the scaling compose to $x = u^2x' + r$, $y = u^3y' + su^2x' + t$.

(b) Under the scaling, @eq:glaw-change-a gives $a_i' = u^{-i}a_i$, and so $b_i' = u^{-i}b_i$, since $b_i$ has weight $i$. Under the shear, direct expansion gives $b_i' = b_i$. Under the shift, $b_2' = b_2 + 12r$, $b_4' = b_4 + rb_2 + 6r^2$, $b_6' = b_6 + 2rb_4 + r^2b_2 + 4r^3$, and $b_8' = b_8 + 3rb_6 + 3r^2b_4 + r^3b_2 + 3r^4$.

(c) The scaling multiplies $c_4$, $c_6$ and $\Delta$ by $u^{-4}$, $u^{-6}$ and $u^{-12}$, by weight. The shear changes nothing. For the shift, substitute into $c_4 = b_2^2 - 24b_4$:
$$ (b_2 + 12r)^2 - 24(b_4 + rb_2 + 6r^2) = b_2^2 - 24b_4 . $$
The same substitution in $c_6$ and in @eq:glaw-delta gives $c_6' = c_6$ and $\Delta' = \Delta$. These are identities with integer coefficients, so they hold over every field.
:::

::: solution exr:glaw-j-classifies
Equal j-invariants give $a^3b'^2 = a'^3b^2$, as in the proof of @thm:glaw-j-classifies. Since $K$ is algebraically closed, there is $u$ with $u^4 = a/a'$. Then
$$ (u^6)^2 = u^{12} = \frac{a^3}{a'^3} = \frac{b^2}{b'^2} , $$
so $u^6 = \pm b/b'$. If the sign is $-$, replace $u$ by $iu$, where $i^2 = -1$. This keeps $u^4$ and changes the sign of $u^6$. Now $a' = u^{-4}a$ and $b' = u^{-6}b$, so the scaling $[u, 0, 0, 0]$ takes the first curve to the second, by @eq:glaw-short-scaling.

Over $\mathbb{Q}$ take $y^2 = x^3 + x + 1$ and $y^2 = x^3 + 4x + 8$. Both have $4a^3/(4a^3 + 27b^2) = 4/31$, so the same $j$. An isomorphism over $\mathbb{Q}$ would be a scaling with $u^4 = 1/4$ and $u^6 = 1/8$, so $u^2 = \tfrac12$. No rational number has square $\tfrac12$.
:::

::: solution exr:glaw-real-circles
(a) Conjugating the series shows that $\bar\Lambda$ has the real invariants $g_2$ and $g_3$. Both lattices have the same $j$, so $\bar\Lambda = c\Lambda$ for some $c \neq 0$ by @thm:ell-uniformization and @prop:ell-similar-lattices. By @eq:ell-scaling, $c^4 = 1$ if $g_2 \neq 0$ and $c^6 = 1$ if $g_3 \neq 0$. If $g_2g_3 \neq 0$, then $c = \pm 1$. If $g_3 = 0$ or $g_2 = 0$, then $\Lambda$ is similar to $\Lambda_i$ or $\Lambda_\rho$, which is stable under the fourth or sixth roots of unity. In every case $c\Lambda = \Lambda$, so $\bar\Lambda = \Lambda$.

(b) From the series, $\Phi(\bar z) = \overline{\Phi(z)}$. So $\Phi(z)$ is real exactly when $\Phi(\bar z) = \Phi(z)$, that is, when $\bar z - z \in \Lambda$.

(c) Let $\omega_1 > 0$ generate $\Lambda \cap \mathbb{R}$ and $i\omega_2$ with $\omega_2 > 0$ generate $\Lambda \cap i\mathbb{R}$. Since $2\omega = (\omega + \bar\omega) + (\omega - \bar\omega)$, either $\Lambda = \mathbb{Z}\omega_1 + \mathbb{Z}i\omega_2$, the rectangular case, or $\Lambda$ also contains $(\omega_1 + i\omega_2)/2$. The condition $\bar z - z = -2i \operatorname{Im} z \in \Lambda$ says $\operatorname{Im} z \in \tfrac{\omega_2}{2}\mathbb{Z}$. In the rectangular case the solutions modulo $\Lambda$ are the two circles $\mathbb{R}/\mathbb{Z}\omega_1$ and $\tfrac{i\omega_2}{2} + \mathbb{R}/\mathbb{Z}\omega_1$, and the group is $\mathbb{R}/\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$. In the other case $\tfrac{i\omega_2}{2} \equiv -\tfrac{\omega_1}{2}$ modulo $\Lambda$, so the second circle is the first, and the group is $\mathbb{R}/\mathbb{Z}$.

(d) The group $\mathbb{R}/\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ has three elements of order 2 and $\mathbb{R}/\mathbb{Z}$ has one. The real points $(e, 0)$ of order 2 number three when $\Delta > 0$ and one when $\Delta < 0$.
:::

::: solution exr:glaw-poincare
(a) and (b) For any $A$ and $B$, @exr:glaw-collinear-sum gives $A * B = -(A + B)$. So
$$ P \oplus Q = T * (P * Q) = -\big( T - (P + Q) \big) = P + Q - T . $$
The bijection $\varphi(P) = P - T$ satisfies $\varphi(P \oplus Q) = \varphi(P) + \varphi(Q)$, so $\oplus$ is a group law with zero $T$ and $\varphi$ is an isomorphism.

(c) The groups $(E(\mathbb{Q}), \oplus)$ and $(E(\mathbb{Q}), +)$ are isomorphic, so they have the same structure and need the same number of generators.
:::

::: solution exr:glaw-nagell
(a) The third point $Q$ of the tangent at $P$ is rational by fact 2 of @sec:glaw-group, and $Q \neq P$ since $P$ is not a flex.

(b) With $Q = [0 : 1 : 0]$, the coefficient of $y^3$ is $F(0, 1, 0) = 0$, so $F = y^2L + yM + N$ with $L$, $M$, $N$ forms in $x$ and $z$ of degrees 1, 2 and 3.

(c) Expanding, $(2Ly + M)^2 = 4L^2y^2 + 4LMy + M^2 = 4L(F - N) + M^2$. So $4LF = (2Ly + M)^2 - G$ with $G = M^2 - 4LN$. The lines through $Q$ are $\beta x = \alpha z$, and the other two points of such a line coincide exactly when the discriminant $G(\alpha, \beta)$ vanishes. The line through $Q$ and $P$ is the tangent at $P$, so $G$ vanishes there. The root is simple. Take $P$ in the chart $z = 1$ and put $f = F(x, y, 1)$. At $P$, $f = 0$ and $f_y = 2Ly + M = 0$, so differentiating $4Lf = (2Ly + M)^2 - G$ in $x$ gives $4Lf_x = -G_x$. Here $f_x \neq 0$ since $P$ is nonsingular, and $L \neq 0$ at $P$, since otherwise the tangent at $Q$, which is $L = 0$, would also be the tangent at $P$. So $G_x \neq 0$ at $P$.

(d) Write $g(x) = g_1(x - r) + g_2(x - r)^2 + g_3(x - r)^3 + g_4(x - r)^4$, with $g_1 = g'(r) \neq 0$. Put $x = r + 1/t$ and $w = \eta t^2$. Then
$$ w^2 = g_1t^3 + g_2t^2 + g_3t + g_4 . $$
Multiply by $g_1^2$ and put $W = g_1t$, $V = g_1w$:
$$ V^2 = W^3 + g_2W^2 + g_1g_3W + g_1^2g_4 , $$
a Weierstrass equation. The root $x = r$ goes to $t = \infty$, which is the point $O$.
:::
