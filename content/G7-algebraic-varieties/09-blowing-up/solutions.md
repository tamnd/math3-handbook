---
title: Solutions
---

## Check yourself

::: answer chk:blw-opening
1. We get $x^2y_1^2 = x^3$, that is, $x^2(y_1^2 - x) = 0$. The new curve is the parabola $x = y_1^2$. It meets the line $x = 0$ only in the origin.
2. The points $(0, y)$ with $y \ne 0$. A point with $x \ne 0$ is the image of $(x, y/x)$, and the origin is the image of all points $(0, y_1)$.
3. The equation $xy_1 = cx$ gives $y_1 = c$ for $x \ne 0$. So the lines through the origin become the horizontal lines $y_1 = c$. They are parallel, and they meet the line $x = 0$ in different points.
:::

::: answer chk:blw-point
1. The first chart is the set $u \ne 0$, so the point $[0 : 1]$ is missing. It belongs to the line $x = 0$.
2. Outside $p$ the map is an isomorphism. Let $p$ be the origin of an affine space, and let $t$ be a uniformizer of $X$ at $p$. Then $x_i = ta_i$ with regular functions $a_i$ near $p$. Not all $a_i(p)$ are $0$, because the $x_i$ generate the maximal ideal. So near $p$ the projection $\pi_p = [a_1 : \dots : a_n]$ is a morphism, also in $p$. Its graph is closed (@prop:mrat-graph) and contains one point over $p$. This graph is $\widetilde{X}$, and $\sigma$ is an isomorphism.
3. $X$ is the union of the plane $x = 0$ and the line $y = z = 0$. The plane gives the line $x = 0$ of $\mathbb{P}^2$, and the line gives the point $[1 : 0 : 0]$. So $E$ is the union of a line and a point that is not on it.
:::

::: answer chk:blw-strict
1. The point of $E$ that is missing in the first chart is the direction of $x = 0$. By @prop:blw-strict, used in the second chart, the strict transform contains only the directions of tangent lines of $f$.
2. In two points, the directions of $x = 0$ and of $y = 0$. The tangent line $y = 0$ has the multiplicity $1$, so its point is smooth. The tangent line $x = 0$ has the multiplicity $2$, so its point has multiplicity $1$ or $2$.
3. The polynomial is irreducible, because $y$ is not a square. So every element of $I(X)$ is a multiple of it, and its lowest part defines the tangent cone. At the origin this is $z^2$, and the cone is the plane $z = 0$. At $(0, 1, 0)$ we put $y = 1 + v$ and get $z^2 - x^2 - x^2v$ with the lowest part $z^2 - x^2$. The cone is the union of the planes $z = x$ and $z = -x$. In characteristic $2$ it is the one plane $z = x$.
:::

::: answer chk:blw-resolution
1. The multiplicity is $2$, and the strict transform is smooth. So $\delta = 1$. In $k[t^2, t^3]$ the only exponent that is missing is $1$, which is again one.
2. The strict transform has $m$ different points over $p$, one for each tangent line. Each tangent line has the multiplicity $1$, so these points are smooth by @prop:blw-strict. Hence $\delta(p) = m(m - 1)/2$.
3. For $f = x$ the element $x$ is $0$ in $\mathcal{O} = R/(x)$, so $\mathcal{O}[1/x]$ is the zero ring and does not contain $\mathcal{O}$. The curve $x = 0$ is smooth, but its strict transform has no point in the first chart.
:::

::: answer chk:blw-noether
1. At the origin the multiplicities are $2$ and $1$. The strict transforms are $x = y_1^2$ and $y_1 = 0$. They meet at the origin of the first chart, both with the multiplicity $1$, and have different tangents there. So there is one common infinitely near point, and $i = 2 \cdot 1 + 1 \cdot 1 = 3$. This is the order of $y = t^3$ on the cusp.
2. The ideal $(y - x^2, x^5)$ gives $i = 5$. Both curves are smooth, so all products of multiplicities are $1$, and there are five common points: the origin and four infinitely near points.
3. On $E$ there are $m$ common points, one for each tangent line, and both curves have multiplicity $1$ there. So the sum in @eq:blw-noether contains $m \cdot m$ and $m$ more terms, each equal to $1$.
:::

::: answer chk:blw-genus
1. By @prop:blw-double, $\delta = 2$. So $g = 3 - 2 = 1$.
2. First, the genus would be at most $3 - 3 - 1 < 0$. Second, let $L$ be the line through the two points. It meets the quartic at least $3 + 2 = 5$ times, so it is a component by Bézout's theorem.
3. Here $d = 3$, and the only singular point $[0 : 0 : 1]$ has the multiplicity $2$ and then $1$. So $g = 1 - 1 = 0$.
:::

::: answer chk:blw-maps
1. $\sigma$ contracts $E_1, E_2, E_3$, and $\tau$ contracts $L_1, L_2, L_3$. Take the strict transform of a line $y = cx$ with $c \ne 0$. The map $\sigma$ sends it onto this line, and $\tau$ sends it onto the line $x' = cy'$.
2. In the affine plane $z = 1$ the morphism is the second projection $B \to \mathbb{P}^1$. Its fibre over $[u : v]$ is the strict transform of the line through $p_3$ with this direction. The strict transform is isomorphic to the line, so all fibres are isomorphic to $\mathbb{P}^1$. The curve $E$ meets each of them in one point.
:::

::: answer chk:blw-classes
1. The class is $(3; 2)$, so the number is $9 - 4 = 5$.
2. The class of such a line is $(1; 1)$. The product of two of these classes is $1 - 1 = 0$, so two different lines give disjoint curves by @thm:blw-classes.
3. Both classes are $(2; 1, 1, 1, 1)$ and their product is $4 - 4 = 0$. If the conics have no common component, the strict transforms have no common point.
:::

## Exercises

::: solution exr:blw-two-charts
In the first chart $y = xy_1$ gives $x^2y_1 = x^3 + x^3y_1^3$. We divide by $x^2$:
$$ y_1 = x(1 + y_1^3) . $$
For $x = 0$ we get $y_1 = 0$. So the chart shows the branch with the tangent line $y = 0$.

In the second chart $x = x_1y$ gives $x_1 = y(1 + x_1^3)$ in the same way. It meets $E$, which is $y = 0$, in the point $x_1 = 0$, and it shows the branch with the tangent line $x = 0$. Near these two points both equations have a linear part, $y_1 - x$ and $x_1 - y$, so the strict transform is smooth there.
:::

::: solution exr:blw-cone-point
Let $f = x^2 + y^2 - z^2 - z^3$. As a polynomial in $x$ it is $x^2 - (z^3 + z^2 - y^2)$. The bracket has the odd degree $3$, so it is not a square in $k[y, z]$. Hence $f$ is irreducible and $I(X) = (f)$. The lowest part of $gf$ is $g_*f_*$. So $C_0X$ is the cone $x^2 + y^2 = z^2$.

In characteristic $2$ we have $x^2 + y^2 - z^2 = (x + y + z)^2$. The polynomial $f$ is still irreducible, and the tangent cone is the plane $x + y + z = 0$.
:::

::: solution exr:blw-seven
With $y = xy_1$ the equation $y^2 = x^7$ becomes $y_1^2 = x^5$. The next steps give $y_2^2 = x^3$ and $y_3^2 = x$. The last curve is smooth. In each step there is only one point over the origin. So three blow-ups are needed, at points of the multiplicity $2$, and $\delta = 1 + 1 + 1 = 3$.

With $x = t^2$ and $y = t^7$ the ring of the curve is $k[t^2, t^7]$, and its integral closure is $k[t]$. The exponents that do not occur are $1, 3, 5$. There are three of them.
:::

::: solution exr:blw-line-class
The line $L$ has degree $1$ and multiplicity $1$ at $p_1, p_2, p_3$. So its strict transform has the class $(1; 1, 1, 1, 0)$ with the self-intersection number $1 - 3 = -2$. The line $M$ contains $p_1$ and $p_4$, but not $p_2$ and $p_3$, because $L$ and $M$ have only $p_1$ in common. So its strict transform has the class $(1; 1, 0, 0, 1)$ with the number $1 - 2 = -1$. The product is $1 - 1 = 0$. By @thm:blw-classes the strict transforms are disjoint, although $L$ and $M$ meet in $p_1$.
:::

::: solution exr:blw-ordinary
Let $p$ be the origin of an affine plane, and choose the coordinates such that $x = 0$ is no tangent line. Then all points of the strict transform over $p$ are in the first chart. They are the zeros of $f_m(1, y_1)$. This polynomial has the degree $m$, because the coefficient of $y^m$ in $f_m$ is not $0$. Its zeros $c$ correspond to the tangent lines $y = cx$, with the same multiplicities. So there are $m$ different points over $p$ exactly when there are $m$ different tangent lines.

In this case each tangent line has the multiplicity $r = 1$. By part 3 of @prop:blw-strict its point $q$ is smooth on $f_1$, and $E$ is not tangent to $f_1$ at $q$. So $\delta(q) = 0$ for all these points, and @eq:blw-delta gives $\delta(p) = m(m - 1)/2$.
:::

::: solution exr:blw-near-34
1. The lowest part of $f = y^3 - x^4$ is $y^3$. So the multiplicity is $3$, and the only direction is $y_1 = 0$. We get $f_1 = y_1^3 - x$. This curve is smooth, so all later multiplicities are $1$ or $0$. Hence $\delta = 3$. With $x = t^3$ and $y = t^4$ we find the ring $k[t^3, t^4]$. The missing exponents are $1, 2, 5$, three of them.

2. *The line $y = 0$.* The multiplicities at the origin are $3$ and $1$. The strict transforms $y_1^3 = x$ and $y_1 = 0$ meet at the origin $q_1$ of the first chart, where their tangent lines $x = 0$ and $y_1 = 0$ are different. So the number is $3 \cdot 1 + 1 \cdot 1 = 4$.

*The line $x = 0$.* It is not tangent to $f$. So no point of $E$ lies on both strict transforms, and the number is $3 \cdot 1 = 3$.

*The cusp $y^2 = x^3$.* The multiplicities at the origin are $3$ and $2$. The strict transforms are $y_1^3 = x$ and $y_1^2 = x$. Both are smooth at $q_1$ with the tangent line $x = 0$. We put $x = x_1y_1$ and get $y_1^2 = x_1$ and $y_1 = x_1$. These curves are smooth at the origin $q_2$ of this chart, with different tangent lines. So the number is $3 \cdot 2 + 1 \cdot 1 + 1 \cdot 1 = 8$. We can check this on the cusp with $x = t^2$, $y = t^3$. There $f = t^9 - t^8$ has the order $8$.
:::

::: solution exr:blw-not-affine
Suppose that $B$ is affine. The closed subset $E$ is then affine too. But $E$ is isomorphic to $\mathbb{P}^1$, so it is projective and infinite. This contradicts @cor:mrat-affine-projective.

Now let $h$ be a regular function on $B$. On the first chart it is a polynomial in $x$ and $y_1 = y/x$, and on the second a polynomial in $y$ and $x_1 = x/y$. We compare the two in the field $k(x, y)$. The first is a combination of monomials $x^{a - b}y^b$ with $a, b \ge 0$. So in every monomial of $h$ the exponent of $y$ is at least $0$. The second is a combination of monomials $x^cy^{e - c}$ with $c, e \ge 0$. So the exponent of $x$ is at least $0$ too. Different monomials $x^iy^j$ with $i, j \in \mathbb{Z}$ are linearly independent, so the two combinations are equal term by term. Hence $h$ is a polynomial $f(x, y)$. This is an equation in $k(x, y) = k(B)$, and so $h = f \circ \sigma$ on $B$.
:::

::: solution exr:blw-a6
1. By @prop:blw-double a point of type $A_6$ has $\delta = 3$. A quartic has $(d - 1)(d - 2)/2 = 3$. So @thm:blw-genus says $g = 3 - 3 - s$, where $s \ge 0$ is the sum of $\delta$ over the other singular points. Since $g \ge 0$, we get $s = 0$ and $g = 0$. Each singular point has $\delta \ge 1$, so there is no other one. By @prop:cdiv-low-genus the smooth model is isomorphic to $\mathbb{P}^1$. The function field of the quartic is then $k(t)$, and the quartic is rational.

2. In the part $z = 1$ the equation is $(y - x^2)^2 = xy^3$, with the double tangent line $y = 0$. With $y = xy_1$ we get $(y_1 - x)^2 = x^2y_1^3$. This has the only point $y_1 = 0$ over the origin, with the lowest part $(y_1 - x)^2$. With $y_1 = x(1 + w)$ we get $w^2 = x^3(1 + w)^3$, which has a double point with the lowest part $w^2$. With $w = xw_1$ we get $w_1^2 = x(1 + xw_1)^3$, which is smooth at the origin. So the multiplicities are $2, 2, 2$ and then $1$, and $\delta = 3$.

For the second claim put $x = c^2$, $y = c^4$ and $z = 1 + c^3$. Then
$$ yz - x^2 = c^4(1 + c^3) - c^4 = c^7 , \qquad (yz - x^2)^2 = c^{14} = c^2 \cdot c^{12} = xy^3 . $$
For $c \ne 0$ we divide $c^7$ by $xy = c^6$ and find
$$ c = \frac{yz - x^2}{xy} . $$
For $c = 0$ the point is $[0 : 0 : 1]$, the point of type $A_6$.
:::

::: solution exr:blw-conics
A conic contains $p_1$ exactly when its equation has no term $x^2$, and similarly for $p_2$ and $p_3$. We use that $\kappa$ is its own inverse on the set $xyz \ne 0$.

*Conics through all three points.* The equation is $ayz + bxz + cxy = 0$. With $[x' : y' : z'] = [yz : xz : xy]$ it says $ax' + by' + cz' = 0$. The conic is irreducible exactly when $abc \ne 0$. Indeed, if $a = 0$, then $x$ divides the equation, and similarly for $b$ and $c$. Conversely, let the equation be a product of two linear forms with the coefficients $l_i$ and $m_i$. Then $l_im_i = 0$ for $i = 1, 2, 3$. So one of the forms has two coefficients $0$, and it is a multiple of a coordinate. Then one of $a, b, c$ is $0$. An irreducible conic is not a coordinate line, so it has infinitely many points with $xyz \ne 0$. Their images lie on the line $ax' + by' + cz' = 0$, and the closure of this set is the line. The line contains $p_1$ exactly when $a = 0$, and so on. So we get the lines with $abc \ne 0$, which contain none of the three points, and each of them occurs.

*Conics through $p_1$ and $p_2$ only.* The equation is
$$ \alpha z^2 + ayz + bxz + cxy = 0 , \qquad \alpha \ne 0 . $$
Put $x = y'z'$, $y = x'z'$ and $z = x'y'$, and divide by $x'y'$:
$$ \alpha x'y' + ax'z' + by'z' + cz'^2 = 0 . $$
If $c = 0$, then $z$ divides the first equation, so $c \ne 0$ for an irreducible conic. The two equations are products of linear forms under the same condition $\alpha c = ab$. For the first one the products are $(cx + az)(cy + bz)$, up to a factor. For the second one they are $(\alpha x' + bz')(\alpha y' + az')$. To see that there are no others, note that the terms $x^2$ and $y^2$ do not occur. If one factor contained neither $x$ nor $y$, it would be a multiple of $z$, and then $c$ or $\alpha$ would be $0$. So one factor contains $x$ but not $y$, and the other $y$ but not $x$. So the images of these conics are irreducible conics through $p_1$ and $p_2$ but not through $p_3$. Since $\kappa \circ \kappa = \mathrm{id}$, the map $\kappa$ permutes this family.
:::

::: solution exr:blw-quadric
*The first projection.* We use the planes $X = 1$, $Y = 1$ and $Z = 1$ of $\mathbb{P}^2$. Over $Z = 1$ the first equation is $Xb = a$. So $[a : b] = [X : 1]$ is determined by the point. The second equation is $Xd = Yc$, and this is @eq:blw-plane with $X, Y$ for $x, y$ and $[c : d]$ for $[u : v]$. So over this plane $B_2$ is the blow-up of the point $X = Y = 0$, which is $p_3$. Over $Y = 1$ we get $[c : d] = [X : 1]$ and $Xb = Za$, the blow-up of $p_2$. Over $X = 1$ we get $[a : b] = [1 : Z]$ and $[c : d] = [1 : Y]$, so the projection is an isomorphism there. This proves the first claim. In particular $B_2$ is irreducible.

*The other projection.* Call it $\rho$. For $([a : b], [c : d]) \ne o$ the point $[X : Y : Z] = [ac : ad : bc]$ satisfies both equations, and its coordinates are not all $0$: from $ac = ad = 0$ follows $a = 0$, and then $bc = 0$ gives $c = 0$. We show that it is the only point. If $a = c = 1$, then $Z = Xb$ and $Y = Xd$. If $a = 1$ and $c = 0$, then $d \ne 0$, and so $X = 0$ and $Z = 0$. If $a = 0$ and $c = 1$, then $X = 0$ and $Y = 0$. So over the complement of $o$ the set $B_2$ is the graph of the morphism $[ac : ad : bc]$. In the Segre embedding with the coordinates $[ac : ad : bc : bd]$ the point $o$ is $[0 : 0 : 0 : 1]$, and this morphism is the projection $\pi_o$. Since $B_2$ is closed and irreducible, it is the closure of this graph. By @def:blw-variety it is the blow-up of the quadric at $o$.

*The curves.* Over $o$ we have $a = c = 0$, and the equations say $X = 0$. So the exceptional curve is $\{ X = 0 \} \times \{ o \}$. Over a point of the line $X = 0$ with $Y \ne 0$ and $Z \ne 0$ the equations give $a = 0$ and $c = 0$. So the strict transform of this line is contained in the exceptional curve. Both are irreducible curves, and they are equal.

A point of the line $a = 0$ of the quadric other than $o$ goes to $[0 : 0 : bc] = p_3$. The points of $B_2$ over $p_3$ satisfy $Za = 0$, so $a = 0$, and $[c : d]$ is free. Hence the curve over $p_3$ is the strict transform of the line $a = 0$. In the same way the curve over $p_2$ is the strict transform of the line $c = 0$.
:::

::: solution exr:blw-cone-resolved
Let $C = V(F) \subseteq \mathbb{P}^2$. We work in the chart with the coordinates $x, y_1, z_1$, where $y = xy_1$ and $z = xz_1$. The other two charts are similar. We have
$$ F(x, xy_1, xz_1) = x^dF(1, y_1, z_1) . $$
Let $C_1 \subseteq \mathbb{A}^2$ be the curve $F(1, y_1, z_1) = 0$, the part $x \ne 0$ of $C$. The graph of the projection from $0$ consists in this chart of the points of $\mathbb{A}^1 \times C_1$ with $x \ne 0$. Its closure is $\mathbb{A}^1 \times C_1$, because $\mathbb{A}^1 \setminus \{ 0 \}$ is dense in $\mathbb{A}^1$. The curve $C_1$ is smooth, so $\mathbb{A}^1 \times C_1$ is smooth: it is given by the polynomial $F(1, y_1, z_1)$, whose derivatives have no common zero on it. So $\widetilde{X}$ is smooth of dimension $2$.

The set $E$ is given by $x = 0$ in this chart, so it is $\{ 0 \} \times C_1$. The three charts together give $E = \{ 0 \} \times C$.

If $d = 1$, then $X$ is a plane and smooth. Let $d \ge 2$. A smooth form has no repeated factors, so $F$ generates $I(X)$. All derivatives of $F$ vanish at $0$, so $T_0X$ has dimension $3$, and $X$ has dimension $2$. Hence $X$ is smooth at $0$ only for $d = 1$.
:::

::: solution exr:blw-hyperelliptic
Let $f = \alpha\prod_i(x - a_i)$ with different $a_i$. The polynomial $y^2 - f(x)$ is irreducible, because $f$ is not a square. A singular point of the affine curve would satisfy $2y = 0$ and $f'(x) = 0$, and $x$ would be a multiple root. So the affine curve is smooth. For $z = 0$ the equation of the projective curve gives $x = 0$, so the only other point is $[0 : 1 : 0]$. We use the coordinates $x, z$ with $y = 1$ there.

*Degree $5$.* The equation is $z^3 = \alpha\prod(x - a_iz)$. The multiplicity is $3$, and the only tangent line is $z = 0$. With $z = xz_1$ we get
$$ z_1^3 = \alpha x^2\prod(1 - a_iz_1) . $$
The only point over the first one is the origin. It has multiplicity $2$ with the tangent line $x = 0$. With $x = x_1z_1$ we get $z_1 = \alpha x_1^2\prod(1 - a_iz_1)$, and this is smooth at the origin. So
$$ g = 6 - 3 - 1 = 2 . $$

*Degree $6$.* Now $z^4 = \alpha\prod(x - a_iz)$, with multiplicity $4$ and the tangent line $z = 0$. With $z = xz_1$ we get $z_1^4 = \alpha x^2\prod(1 - a_iz_1)$, a point of multiplicity $2$ with the tangent line $x = 0$. With $x = x_1z_1$ we get $z_1^2 = \alpha x_1^2\prod(1 - a_iz_1)$. This is a node, and the next blow-up gives two smooth points. So
$$ g = 10 - 6 - 1 - 1 = 2 . $$

In @ex:cdiv-double-covering we found the genus $m$ for the degrees $2m + 1$ and $2m + 2$, here with $m = 2$. The points over infinity agree too: one point for degree $5$, two points for degree $6$.
:::

::: solution exr:blw-dual-cubic
*The map is injective.* Let $\gamma : C \to C^*$ be the map $p \mapsto T_pC$, with the coordinates $[F_x(p) : F_y(p) : F_z(p)]$. It is a morphism, since $C$ is smooth, and its image is closed. So the image is $C^*$. If the line $L$ is the tangent line at $p$ and at $q \ne p$, then $i_p(F, L) + i_q(F, L) \ge 4 > 3$, and $L$ is a component of $C$. But $C$ is irreducible. So $\gamma$ is injective, and $C^*$ is an irreducible curve.

*The resolution.* Let $\nu : C' \to C^*$ be the resolution of @thm:blw-resolution. By @prop:cdiv-extend the rational map $\nu^{-1} \circ \gamma$ is a morphism $\gamma' : C \to C'$, and $\nu \circ \gamma' = \gamma$. So $\gamma'$ is injective. By @thm:cdiv-hurwitz it is ramified at only finitely many points. A fibre without such points consists of $\deg \gamma'$ points (@thm:cdiv-degree). Hence $\deg \gamma' = 1$, and $\gamma'$ is an isomorphism (@cor:cdiv-fields). So $\gamma$ is a resolution of $C^*$.

*Intersection numbers.* Let $M$ be a line of the dual plane. It consists of the lines through a point $[a : b : c]$ of $\mathbb{P}^2$. Its equation, composed with $\gamma$, is the form $G = aF_x + bF_y + cF_z$ of degree $2$. It is not $0$: otherwise $F$ would depend on two variables only, in suitable coordinates, and $C$ would have a singular point. So $F$ does not divide $G$, and $M$ is no component of $C^*$. Let $P = \gamma(p)$. We use part 4 of @lem:blw-ring for all blow-ups over $P$. At the end we have the ring of the only point $p$ over $P$. So $i_P(C^*, M)$ is the order at $p$ of the equation of $M$, composed with $\gamma$.

*The degree.* By @prop:bzt-order and Bézout's theorem
$$ \deg C^* = \sum_P i_P(C^*, M) = \sum_{p \in C}i_p(F, G) = 3 \cdot 2 = 6 . $$

*The singular points.* Let $p$ be the origin of affine coordinates $u, v$, with the tangent line $v = 0$. The function $u$ is a uniformizer, and $v = au^2 + bu^3 + \cdots$ on $C$. The tangent line at the point $(u, v)$ is $V - v = v'(U - u)$ with the derivative $v' = dv/du$. Its coefficients are $[-v' : 1 : uv' - v]$, with
$$ v' = 2au + 3bu^2 + \cdots , \qquad uv' - v = au^2 + 2bu^3 + \cdots . $$
The point $P$ is $[0 : 1 : 0]$. So the lines $M$ through $P$ give the functions $\lambda v' + \mu(uv' - v)$ with $(\lambda, \mu) \ne 0$. By @prop:bzt-multiplicities, $m_P(C^*)$ is the smallest order of these functions.

If $p$ is no flex, then $a \ne 0$. The smallest order is $1$, and $P$ is a smooth point of $C^*$. If $p$ is a flex, then $a = 0$ and $b \ne 0$, since $i_p(F, T_pC) \le 3$. Then $v'$ has the order $2$ and $uv' - v$ the order $3$. So $P$ is a double point. For all lines $M$ with $\lambda \ne 0$ the number is $2$. So these lines are not tangent, and the line with $\lambda = 0$ is the only tangent line. It has the number $3$, and by @exr:pcrv-one-tangent $P$ is a cusp.

By @cor:bzt-flexes the numbers $i_p(F, T_pC) - 2$ have the sum $9$. Each flex gives $1$, so there are nine flexes. Since $\gamma$ is injective, $C^*$ has nine cusps. The genus formula gives $5 \cdot 4/2 - 9 = 1$, and this is the genus of $C$.
:::

::: solution exr:blw-total
Let $s, t$ be local parameters at $p$. They generate $\mathfrak{m}_p$, so
$$ f = \sum_{i = 0}^m a_is^{m - i}t^i , \qquad a_i \in \mathcal{O}_{S, p} . $$
Not all $a_i$ lie in $\mathfrak{m}_p$, because $f \notin \mathfrak{m}_p^{m + 1}$. At a point $q = (p, [1 : c])$ of $E$ we use @prop:blw-local. There $e = s$ is an equation of $E$, and $b = t/s$ is a regular function, a coordinate on $E$. We get
$$ f \circ \sigma = s^mf' , \qquad f' = \sum_{i = 0}^m (a_i \circ \sigma)\,b^i . $$
On $E$ we have $f' = \sum_i a_i(p)b^i$, a polynomial in $b$ that is not $0$. So $f'$ does not vanish on all of $E$. For $q = (p, [0 : 1])$ we exchange $s$ and $t$. So $E$ occurs in the total transform with multiplicity exactly $m$.

For a plane curve of degree $d$ the total transform then has the class $(d; 0, \dots, 0)$, by @eq:blw-total-class. The product with the class $(0; 0, \dots, -1, \dots, 0)$ of $E_i$ is $d \cdot 0 - 0 \cdot (-1) = 0$.
:::

::: solution exr:blw-noether-ordinary
Let $C = V(F)$ be irreducible of degree $d$. Let $N(C)$ be the sum of $\delta(p)$ over the multiple points of $C$ that are not ordinary. Suppose that $p$ is such a point, with $m = m_p(F) \ge 2$. So $d \ge 2$, and $C$ contains no line. We find a transformation with $N(D) < N(C)$ for the new curve $D$. Then the claim follows by induction.

*General lines.* Let $q$ be a point of $\mathbb{P}^2$ with $\mu = m_q(F) \ge 0$. We claim that all but finitely many lines through $q$ meet $C$ outside $q$ in $d - \mu$ different points, each with the intersection number $1$, and are not tangent to $C$ at $q$. Take $q$ as the origin, $f = F(x, y, 1)$, and the lines $y = cx$. By @eq:blw-strict, $f(x, cx) = x^\mu f_1(x, c)$. The polynomial $f_1(x, y_1)$ is irreducible: for $\mu \ge 1$ this is @prop:blw-strict, and the proof is the same for $\mu = 0$. It has the degree $d - \mu$ in $x$. This is not $0$, because otherwise $f$ is a form and $C$ consists of lines. In characteristic $0$ the irreducible polynomial $f_1$ is separable over $k(y_1)$, so its discriminant is a nonzero polynomial in $y_1$. For all $c$ outside its zeros, and outside the zeros of $f_\mu(1, c)$ and of the leading coefficient $f_d(1, c)$, the polynomial $f_1(x, c)$ has $d - \mu$ different roots, none of them $0$.

*The coordinates.* Take $p = [0 : 0 : 1]$, and choose two general lines through $p$ in this sense as the lines $x = 0$ and $y = 0$. Choose a point $p_1$ on $y = 0$ that is not on $C$. Now take a line through $p_1$ that is general in the same sense, and that meets the line $x = 0$ in a point $p_2 \ne p$ outside $C$. Only finitely many lines through $p_1$ are excluded. Let it be the line $z = 0$. So $C$ contains $p = p_3$ but not $p_1$ and $p_2$. Each coordinate line meets $C$ outside $p$ in different points with the intersection number $1$: the lines $x = 0$ and $y = 0$ in $d - m$ points, the line $z = 0$ in $d$ points.

*The new curve.* We use $\sigma$ and $\tau$ from @prop:blw-cremona. Let $\widetilde{C} \subseteq G$ be the strict transform of $C$ under $\sigma$, and let $D = \tau(\widetilde{C})$. This is the image of $C$ under $\kappa$. The curve $\widetilde{C}$ is also the strict transform of $D$ under $\tau$. It does not meet $E_1$ and $E_2$. The map $\tau$ is an isomorphism outside the curves $L_1, L_2, L_3$, and it contracts them to three points $p_1', p_2', p_3'$. So $D$ has three kinds of points.

First, the points outside $p_1', p_2', p_3'$ that do not come from $E_3$. Near them $\kappa$ gives an isomorphism between $C$ and $D$. So ordinary points stay ordinary, and $\delta$ does not change.

Second, the points of $\widetilde{C}$ on $E_3$. These points over $p$ do not lie on $L_1$ or $L_2$, because $x = 0$ and $y = 0$ are not tangent to $C$ at $p$. They do not lie on $L_3$, because $L_3$ and $E_3$ are disjoint. So $\tau$ is an isomorphism near them. By @eq:blw-delta the sum of their $\delta$ is $\delta(p) - m(m - 1)/2$.

Third, the points $p_i'$. The strict transform $\widetilde{C}$ of $D$ meets the exceptional curve $L_1$ over $p_1'$ in the $d - m$ points that $C$ has on the line $x = 0$ outside $p$. At each of them the intersection number is $1$. The multiplicity of $D$ at $p_1'$ is the sum of these numbers (@thm:blw-classes), so it is $d - m$. This equals the number of points over $p_1'$. So by @exr:blw-ordinary the point $p_1'$ is an ordinary point or a smooth point of $D$. The same is true for $p_2'$, and for $p_3'$ with $d$ points.

Altogether $N(D) \le N(C) - m(m - 1)/2 < N(C)$.
:::

::: solution exr:blw-double-points
Let a surface have the equation $h = 0$. In each chart of a blow-up we substitute in $h$ and divide by the highest power of the coordinate of $E$, as in @eq:blw-strict. The result is the equation of the strict transform. Indeed, every component of its zero set has dimension $2$. So a component over the centre would be the whole plane where the coordinate of $E$ is $0$. Then this coordinate would divide the result, but we divided by its highest power.

1. Let $X_n$ be the surface $xy = z^{n + 1}$ for $n \ge 0$. The surface $X_0$ is isomorphic to a plane. For $n \ge 1$ the only singular point is $0$, because the derivatives $y$ and $x$ vanish only for $x = y = 0$, and then $z = 0$. Let $A$ be the line $x = z = 0$ and $B$ the line $y = z = 0$ on $X_n$. We prove two statements by induction for $n \ge 1$. The exceptional curves form a chain $C_1, \dots, C_n$ of curves isomorphic to $\mathbb{P}^1$, and curves that meet have one common point. The strict transforms of $A$ and $B$ are disjoint, that of $A$ meets only $C_1$, and that of $B$ meets only $C_n$.

*One blow-up.* In the chart of $x$ we get $y_1 = x^{n - 1}z_1^{n + 1}$. This surface is a graph, so it is smooth. The chart of $y$ is similar. In the chart of $z$ we get
$$ x_1y_1 = z^{n - 1} . $$
By @thm:blw-tangent-cone, $E$ is for $n = 1$ the conic $xy = z^2$ in $\mathbb{P}^2$, and for $n \ge 2$ the union of the two lines $E' = \{ x = 0 \}$ and $E'' = \{ y = 0 \}$ of $\mathbb{P}^2$. The strict transforms of $A$ and $B$ meet $E$ in the points $[0 : 1 : 0]$ and $[1 : 0 : 0]$ and are disjoint.

*The case $n = 1$.* The surface in the chart of $z$ is $x_1y_1 = 1$, which is smooth. The conic $E$ is isomorphic to $\mathbb{P}^1$ and contains both points. This is the claim with one dot.

*The case $n \ge 2$.* The surface in the chart of $z$ is $X_{n - 2}$. On it $E'$ is the line $x_1 = z = 0$, and $E''$ is the line $y_1 = z = 0$. These are the lines $A$ and $B$ of $X_{n - 2}$. For $n = 2$ the new surface is smooth, and the two curves $E'$ and $E''$ meet in one point. For $n \ge 3$ the only singular point is the origin of this chart. By induction its resolution gives a chain $C_1, \dots, C_{n - 2}$. The strict transform of $E'$ meets only $C_1$, that of $E''$ meets only $C_{n - 2}$, and the two are disjoint. So $E', C_1, \dots, C_{n - 2}, E''$ is a chain of $n$ curves. The blow-up of a line at a point of it is isomorphic to the line (@chk:blw-point), so $E'$ and $E''$ stay isomorphic to $\mathbb{P}^1$. The points $[0 : 1 : 0] \in E'$ and $[1 : 0 : 0] \in E''$ are not in the chart of $z$. So the strict transform of $A$ meets only $E'$, and that of $B$ meets only $E''$.

2. Let $h = x^2 + yz(y + z)$. At a singular point $2x = 0$, so $x = 0$ and $yz(y + z) = 0$. This is the equation of three different lines in the plane $x = 0$, and all derivatives vanish only in their common point $0$. The lowest part of $h$ is $x^2$. So $E$ is the line $x = 0$ of $\mathbb{P}^2$, and the chart of $x$ contains no point of it. In the chart $x = yx_1$, $z = yz_1$ we get
$$ x_1^2 + yz_1(1 + z_1) = 0 , $$
and $E$ is the line $x_1 = y = 0$. On $E$ the derivatives in $x_1$ and in $z_1$ are $0$, and the derivative in $y$ is $z_1(1 + z_1)$. So the singular points are $z_1 = 0$ and $z_1 = -1$. By symmetry the chart of $z$ has the singular points $y_1 = 0$ and $y_1 = -1$, and the last one is $z_1 = -1$ again. So there are three singular points on $E$, one for each of the lines $y = 0$, $z = 0$ and $y + z = 0$.

At $z_1 = 0$ the lowest part is $q = x_1^2 + yz_1$. At $z_1 = -1$ we put $z_1 = -1 + w$ and get the lowest part $x_1^2 - yw$. The third point is like the first. In each case $q$ is a smooth conic. We blow up such a point. In a chart the new equation is $q(1, v, w) + x_1(\cdots) = 0$, or the same with another coordinate in the place of $x_1$. On the exceptional curve, the conic $q = 0$, one derivative of $q(1, v, w)$ is not $0$. So the new surface is smooth there, and the new exceptional curve is isomorphic to $\mathbb{P}^1$. The strict transform of the line $E$ meets the conic in one point, the direction of $E$. The three conics lie over different points, so they are disjoint. The diagram has four dots, and the dot of $E$ is joined to the other three.
:::

::: solution exr:blw-compute
The polynomial $x^b + 1$ has $b$ simple roots. So $y^a - (x^b + 1)$ is irreducible by the criterion of Eisenstein in $k[x][y]$, and the affine curve is smooth. If $\lvert a - b \rvert \le 1$, the projective curve is smooth at infinity too. If $b \ge a + 2$, the only singular point is $[0 : 1 : 0]$ with the equation $z^{b - a} = x^b + z^b$. If $a \ge b + 2$, it is $[1 : 0 : 0]$ with the equation $y^a = z^{a - b} + z^a$. The program finds the following numbers. For $a = 1$ or $b = 1$ the genus is $0$.

| $a$ | $b = 2$ | $b = 3$ | $b = 4$ | $b = 5$ | $b = 6$ | $b = 7$ |
| --- | --- | --- | --- | --- | --- | --- |
| $2$ | $0$ | $1$ | $1$ | $2$ | $2$ | $3$ |
| $3$ | $1$ | $1$ | $3$ | $4$ | $4$ | $6$ |
| $4$ | $1$ | $3$ | $3$ | $6$ | $7$ | $9$ |
| $5$ | $2$ | $4$ | $6$ | $6$ | $10$ | $12$ |
| $6$ | $2$ | $4$ | $7$ | $10$ | $10$ | $15$ |
| $7$ | $3$ | $6$ | $9$ | $12$ | $15$ | $15$ |

*The formula.* Let $C$ be the smooth model, and let $e = \gcd(a, b)$, $a = ea'$, $b = eb'$. The function $x : C \to \mathbb{P}^1$ has degree $a$. Over a root of $x^b + 1$ we have $a \operatorname{ord}_P y = e_P$. So there is one point, with the ramification index $a$. Over the other points of $k$ there are $a$ different values of $y$, and the index is $1$. Let $P$ be a point over $\infty$. Then $a \operatorname{ord}_P y = -be_P$, so $a'$ divides $e_P$, and there are at most $e$ points over $\infty$. The function $w = y^{a'}/x^{b'}$ satisfies $w^e = 1 + x^{-b}$, so $w(P)$ is an $e$-th root of unity. The automorphisms $y \mapsto \varepsilon y$ with $\varepsilon^a = 1$ multiply $w$ by $\varepsilon^{a'}$, and these are all $e$-th roots of unity. So all $e$ values occur. Hence there are exactly $e$ points over $\infty$, each with the index $a'$. The formula of Riemann and Hurwitz gives
$$ 2g - 2 = -2a + b(a - 1) + (a - e) , \qquad g = \frac{(a - 1)(b - 1) + 1 - \gcd(a, b)}{2} . $$
This agrees with the table.
:::

::: solution exr:blw-lean
The first statement is an identity in a commutative ring. In the second, the two equations differ by the factor $x^2$ after we remove the denominator.

```lean
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

example {R : Type*} [CommRing R] (x s : R) :
    (x * s) ^ 2 - x ^ 3 - x ^ 2 = x ^ 2 * (s ^ 2 - x - 1) := by
  ring

example {k : Type*} [Field k] {x y : k} (hx : x ≠ 0) :
    y ^ 2 = x ^ 3 + x ^ 2 ↔ (y / x) ^ 2 = x + 1 := by
  rw [div_pow, div_eq_iff (pow_ne_zero 2 hx)]
  constructor <;> intro h <;> linear_combination h
```
:::
