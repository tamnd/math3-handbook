---
title: Solutions
---

## Check yourself

::: answer chk:ndpl-opening
1. The element $1 + 2i$ is not a square, and $(2 + i)^3 = 2 + 2i$. So $(1 + 2i) \circ (2 + i) = (1 + 2i)(2 + 2i) = 2 + 6i + 4i^2 = 1$. Also $(2 + i) \circ (1 + 2i) = (2 + i)(1 + i) = 2 + 3i + i^2 = 1$. Both agree with the table.
2. The element $2$ is a square, so $2 \circ x = 2x$. Also $x \circ 2 = x \, \varphi_x(2) = 2x$, since each $\varphi_x$ fixes $\mathbb{F}_3$. For $a = 1 + i$ we have $a \circ i = 1 + 2i$ but $i \circ a = 2 + i$.
3. The line is $[m, 0]$ with $m \circ (1 + i) = 1$. The column of $1 + i$ in the table has $1$ in the row of $2 + 2i$. So it is the line $[2 + 2i, 0]$, that is, $y = (2 + 2i) \circ x$.
:::

::: answer chk:ndpl-ternary
1. The line $l_\infty$ joins $(m)$ and $(\infty)$. The common point of $[m, b]$ and $[0]$ is $(0, T(m, 0, b)) = (0, b)$, by rule 1.
2. The lines through $Y$ other than $l_\infty$ are the lines $[c]$, and the points of $[c]$ off $l_\infty$ all have the first coordinate $c$. Since $x \ne x'$, no line $[c]$ contains both points, and $l_\infty$ contains neither.
3. The second point is lower, so the slope is negative. With $m < 0$ the equations are $-2m + b = 0$ and $m + b = -3$. So $m = -1$ and $b = -2$, and the line is $[-1, -2]$: $y = -x - 2$ for $x \ge 0$ and $y = -2x - 2$ for $x < 0$. With $m \ge 0$ the equations $-m + b = 0$ and $m + b = -3$ give $m < 0$, a contradiction.
:::

::: answer chk:ndpl-quasifield
1. It is $\tau_{u, v}$ with $u = i - 1 = 2 + i$ and $v = 0 - 2 = 1$. It maps $(0, 0)$ to $(2 + i, 1)$, so its centre is the point $(m)$ of the line $[m, 0]$ through these two points. Then $m \circ (2 + i) = 1$, and the table gives $m = 1 + 2i$. The centre is $(1 + 2i)$.
2. Properties 1 to 4 hold. Property 5 fails: $x \cdot 2 = 1$ has no solution. Property 6 fails: $2x = 0 \cdot x + 1$ has no solution.
3. The lines $[0, y]$ are the lines through $(0)$ other than $l_\infty$. The map $h$ fixes $(0)$, since $(0)$ is on the axis $[0, 0]$, and it fixes $l_\infty$, since $l_\infty$ passes through the centre $(\infty)$. So it maps a line through $(0)$ other than $l_\infty$ onto such a line.
:::

::: answer chk:ndpl-spreads
1. The line through $2$ is $\{2, 5, 11, 12\}$, and the line through $3$ and $12$ is $\{3, 6, 9, 12\}$.
2. Suppose that $s \in S$ and $s' \in S'$ are both nonzero. Then $s + s'$ lies in $S$ or in $S'$. If it lies in $S$, then $s' = (s + s') - s \in S \cap S' = 0$, a contradiction. The other case is the same. With two members the set $\{ S, S' \}$ would be $\{ 0, V \}$, and its cosets are not the lines of a plane. With three members no member is $0$: if $S = 0$, then $V = S \oplus S'$ and $V = S \oplus S''$ give $S' = S'' = V$.
3. Take $x = 1$ and $y = i$. Then $(1 + i) \circ i = (1 + i)(-i) = 1 + 2i$, but $1 \circ i + i \circ i = i + 2 = 2 + i$.
:::

::: answer chk:ndpl-hall
1. The point $(i, 1)$ has $y = i x^3$, since $i \cdot i^3 = i \cdot (-i) = 1$, and $N(i) = i^4 = 1$. So the member is $S'_i = \{ (x, i x^3) : x \in \mathbb{F}_9 \}$.
2. For $q = 2$ the set $B$ contains at least $q^2 - q - 1 = 1$ element, and this is not more than half of $q^2 = 4$. So the step that gives $B = E$ fails. By part 2 of @thm:ndpl-hall the plane is $\mathbf{P}^2(\mathbb{F}_4)$. Its kernel is $\mathbb{F}_4$ by @thm:dsrg-coordinates, the groups $T_C$ have $4$ elements, and so they have dimension $1$ over the kernel, as @prop:ndpl-kernel says.
3. The points of $S_1$ are the points $(x, x)$. So a common point has $x = i x^3$, and for $x \ne 0$ this says $x^2 = i^{-1} = 2i$. So $x = \pm(1 + i)$, and the common point is the point $\langle (1 + i, 1 + i) \rangle$ of $\mathbf{P}^3(\mathbb{F}_3)$.
:::

::: answer chk:ndpl-hughes
1. The point $(i, 2i, i) = i (1, 2, 1)$ is the $F$-point $[(1, 2, 1)]$. The point $(1, i, 0) = (1, 0, 0) + i (0, 1, 0)$ has $\ell(X)$ the $F$-line through $[(1, 0, 0)]$ and $[(0, 1, 0)]$, the line $z = 0$. The point $(1, 1 + i, 1 + i) = (1, 1, 1) + i (0, 1, 1)$ has $\ell(X)$ the line $y = z$.
2. For a square $x$ the definition gives $x \circ i = x i$. But $(1 + i) \circ i = (1 + i)(-i) = 1 + 2i$ and $(1 + i) i = 2 + i$. The condition $x + y \circ t + z = 0$ must not depend on the representative $k \circ v$ of $[v]$. By the left distributive law and associativity, $k \circ x + (k \circ y) \circ t + k \circ z = k \circ (x + y \circ t + z)$. With $t \circ y$ in place of $y \circ t$ we would need $t \circ (k \circ y) = k \circ (t \circ y)$, and this fails in general.
3. The proof divides by $\sigma_1$ to get $b = -\rho_1 / \sigma_1$, and it needs $b \ne 0$, so $\rho_1 \ne 0$. These are $\sigma \notin F$ and $\rho \notin F$.
:::

::: answer chk:ndpl-doubling
1. $(1 + e_1)(e_2 + e_4) = e_2 + e_4 + e_1 e_2 + e_1 e_4 = e_2 + e_3 + e_4 + e_5$. Its norm is $4$, and $N(1 + e_1) = N(e_2 + e_4) = 2$.
2. The quaternions $\mathbb{H}$, with $\ell$ in the role of $j$.
3. In the products of three factors of $Q$: $\bar a (a c) = N(a) c$, $\bar a (\bar d b) = (\bar a \bar d) b$, $(c \bar b) b = c N(b)$, $(d a) \bar a = d N(a)$, $b (\bar c \bar a) = (b \bar c) \bar a$ and $b (\bar b d) = N(b) d$.
:::

::: answer chk:ndpl-moufang
1. $N(e_1) = 1$ and $\bar e_1 = -e_1$, so $e_1^{-1} = -e_1$. Then $e_1^{-1} (e_1 e_2) = -e_1 e_3 = e_2$, by @eq:ndpl-octonion-rules.
2. The line $[3, 2]$, since $\tau$ maps $[m, b]$ to $[b, m]$. The collineation $\tau_{0, 1} \eta_1 \sigma$ maps $[0]$ to $[0, 0]$, then to $[1, 0]$, then to $[1, 1]$.
3. The left law gives the image of $[m, b]$ under $\sigma$. The right law gives the image under $\tau$, and it gives $\tau^2 = 1$.
:::

::: answer chk:ndpl-classes
1. The Hall plane of order $9$ is the near-field plane, so it is a translation plane, and all pairs $(C, l_\infty)$ with $C$ on $l_\infty$ lie in $\mathcal{T}(\Pi)$. The pair $((\infty), [0, 0])$ also lies in it, by @prop:ndpl-associative, since the product of the near-field is associative.
2. By the theorem of Artin and Zorn a finite Moufang plane is Desarguesian, so it has the type VII.2.
3. The Hall plane, its dual or the Hughes plane. The plane $\mathbf{P}^2(\mathbb{F}_9)$ has no such subplane: each quadrangle of a subplane of order $2$ has its diagonal points on one line, and by @prop:dsrg-fano this needs $2 = 0$.
:::

## Exercises

::: solution exr:ndpl-near-field-solve
The element $1 + i$ is not a square, so the first equation says $(1 + i) x^3 = i$. We have $(1 + i)(1 + 2i) = 2$, so $(1 + i)^{-1} = 2 (1 + 2i) = 2 + i$, and $x^3 = i (2 + i) = 2 + 2i$. So $x = (2 + 2i)^3 = 2 + i$.

For the second equation, a square $x$ would give $x (1 + i) = i$, and $x = i (1 + i)^{-1}$ is a non-square, a contradiction. So $x$ is not a square, and $x (1 + i)^3 = x (1 + 2i) = i$. Then $x = i (1 + 2i)^{-1} = i (2 + 2i) = 1 + 2i$, and this is a non-square. Both answers agree with the table.
:::

::: solution exr:ndpl-ternary-field
The point $[a : b : 1]$ and $Y$ span the line $x_0 = a x_2$, which meets $OJ$, the line $x_0 = x_1$, in $[a : a : 1]$. In the same way the line through $[a : b : 1]$ and $X$ meets $OJ$ in $[b : b : 1]$. So with $R = F$ and $[c : c : 1] \leftrightarrow c$, the point $[a : b : 1]$ is $(a, b)$. The line through $O$ and $(1, m) = [1 : m : 1]$ meets $x_2 = 0$ in $[1 : m : 0]$, so this is $(m)$. The line $[m, b]$ through $[1 : m : 0]$ and $(0, b) = [0 : b : 1]$ consists of the points $[x : m x + b : 1]$ and $[1 : m : 0]$. So it meets $[x]$ in $(x, m x + b)$, and $T(m, x, b) = m x + b$.
:::

::: solution exr:ndpl-spread-lines
There are $80$ nonzero vectors, and each member contains $8$ of them. So $\Sigma$ has $10$ members. Each member has $81 / 9 = 9$ cosets, so the affine plane has $90$ lines, and its completion has $91$.
:::

::: solution exr:ndpl-octonion-product
With $e_1 = (i, 0)$, $e_2 = (j, 0)$, $e_4 = (0, 1)$ and $e_7 = (0, ij)$, @eq:ndpl-doubling gives $e_1 e_4 = (0, i) = e_5$, $e_1 e_7 = (0, (ij) i) = (0, j) = e_6$, $e_2 e_4 = e_6$ and $e_2 e_7 = (0, (ij) j) = (0, -i) = -e_5$. So $(e_1 + e_2)(e_4 + e_7) = 2 e_6$. Its norm is $4 = 2 \cdot 2 = N(e_1 + e_2) N(e_4 + e_7)$.
:::

::: solution exr:ndpl-square-rule
1. Let $b \ne 0$. Then $b^q = b \cdot b^{q - 1}$, and $b^{q - 1} = (b^{(q - 1)/2})^2$ is a square, since $q$ is odd. So $b^q$ and $b$ lie in the same square class.
2. The element $1$ is a square, so $1 \star c = c^q$, and $c^q \ne c$ for $c \notin \mathbb{F}_q$. So $1$ is not a unit. For such $c$ we get $1 \star (1 \star c) = (c^q)^q = c$, but $(1 \star 1) \star c = 1 \star c = c^q$. So $\star$ is not associative.
:::

::: solution exr:ndpl-moulton-laws
Let $\delta(m, x) = 1$ if $m < 0$ and $x < 0$, and $\delta(m, x) = 0$ otherwise. Then $m \circ x = 2^{\delta(m, x)} m x$, and $m \circ x$ has the sign of $m x$. Let $a, b, c \ne 0$. Then $(a \circ b) \circ c = 2^{\delta(a, b) + \delta(ab, c)} a b c$ and $a \circ (b \circ c) = 2^{\delta(b, c) + \delta(a, bc)} a b c$. A check of the eight sign patterns shows that both exponents are $1$ if at least two of $a$, $b$, $c$ are negative, and $0$ otherwise. If one factor is $0$, both sides are $0$. So $\circ$ is associative. Also $1 \circ x = x$ and $x \circ 1 = x$, since $1 > 0$.

The left law fails, by @ex:ndpl-moulton. The right law fails: $(-1 + 2) \circ (-1) = -1$, but $(-1) \circ (-1) + 2 \circ (-1) = 2 - 2 = 0$.

Properties 1, 2 and 3 of @def:ndpl-quasifield hold, and property 4 fails. Property 5 holds: for $a > 0$ the map $x \mapsto x \circ a = xa$ is a bijection of $\mathbb{R}$, and for $a < 0$ the map $x \mapsto x \circ a$ is continuous, strictly decreasing and unbounded in both directions. Property 6 holds, since $T(m, x, b) = m \circ x + b$ and rule 3 of @def:ndpl-ternary holds in the plane of Moulton.
:::

::: solution exr:ndpl-dual-translation
Let $s_a$ be the shear. It maps the point $(x, m \circ x + b)$ of $[m, b]$ to $(x, m \circ x + a \circ x + b) = (x, (m + a) \circ x + b)$, and $(m)$ to $(m + a)$. So it maps $[m, b]$ onto $[m + a, b]$. It maps $[c]$ onto itself, and $l_\infty$ onto itself. Its inverse is $s_{-a}$. So $s_a$ is a collineation. It fixes each point $(0, y)$ of $[0]$ and the point $(\infty)$, and each line $[c]$ through $(\infty)$. So it lies in $\Gamma((\infty), [0])$.

Let $P = (x, y)$ and $P' = (x, y')$ be two points of a line $[x]$ through $(\infty)$, with $x \ne 0$. By property 5 there is $a$ with $a \circ x = y' - y$, and then $s_a(P) = P'$. On $l_\infty$ take $(m)$ and $(m')$. Then $s_{m' - m}$ maps $(m)$ to $(m')$. So $\Pi(Q)$ is $((\infty), [0])$-transitive. The translation $\tau_{c, 0}$ maps $[0]$ to $[c]$ and fixes $(\infty)$. By the transport step in the proof of @thm:ndpl-moufang, $\Pi(Q)$ is $((\infty), [c])$-transitive. By @thm:ndpl-quasifield it is $((\infty), l_\infty)$-transitive.

In the dual plane, $(\infty)$ is a line $l^*$, and the lines through $(\infty)$ are the points of $l^*$. A collineation with centre $C$ and axis $l$ is, in the dual plane, one with the centre $l$ and the axis $C$. It remains to compare the two kinds of transitivity.

Let $C = (\infty)$, let $l$ be a line through $C$, and let $X \ne C$ be a point of $l$. Let $k$ and $k'$ be two lines through $X$ other than $l$. We need an element of $\Gamma(C, l)$ that maps $k$ onto $k'$. Take a line $m \ne l$ through $C$. It meets $k$ and $k'$ in points $P$ and $P'$. These points are not on $l$, since $X$ is the only point of $k$ and of $k'$ on $l$, and $X$ is not on $m$. So some $\alpha \in \Gamma(C, l)$ maps $P$ to $P'$. It fixes $X$, so it maps $k = XP$ onto $k' = XP'$. So the dual plane is $(P, l^*)$-transitive for each point $P$ of $l^*$, and it is a translation plane with respect to $l^*$.
:::

::: solution exr:ndpl-opposite-regulus
Write the point $[x_0 : x_1 : x_2 : x_3]$ as the nonzero matrix $M = \begin{pmatrix} x_0 & x_1 \\ x_2 & x_3 \end{pmatrix}$, up to a scalar. The points of $r_{s, t}$ and of $r'_{u, v}$ are the matrices $(s, t)^{\top} (u, v)$. For fixed $[s : t]$ they form the subspace spanned by $(s, 0, t, 0)$ and $(0, s, 0, t)$, which has dimension $2$. So $r_{s, t}$ is a line, and in the same way $r'_{u, v}$ is a line.

A matrix $(s, t)^{\top} (u, v)$ has rank $1$, its column space is spanned by $(s, t)^{\top}$, and its row space by $(u, v)$. So it determines $[s : t]$ and $[u : v]$. Hence two different lines $r_{s, t}$ are disjoint, two different lines $r'_{u, v}$ are disjoint, and $r_{s, t} \cap r'_{u, v}$ is the one point $(s, t)^{\top} (u, v)$. The condition $x_0 x_3 = x_1 x_2$ says $\det M = 0$, so $M$ has rank $1$, and $M = (s, t)^{\top} (u, v)$ for some nonzero columns. So both families cover $H$, and $H$ has $(q + 1)^2$ points, one for each pair $([s : t], [u : v])$.
:::

::: solution exr:ndpl-regulus-spreads
The test `TestReguli` of `examples/G25/ternary` lists the $130$ subspaces of dimension $2$ of $\mathbb{F}_3^4$. It completes the four members of $R$ in all possible ways to a set of $10$ members, any two with the sum $\mathbb{F}_3^4$. There are $6$ such spreads. Their kernels have $3$, $9$, $9$, $3$, $3$ and $9$ elements. One of the three with the kernel $\mathbb{F}_9$ is $\Sigma_0$. The three with the kernel $\mathbb{F}_3$ have members of dimension $2$ over the kernel, so by @prop:ndpl-kernel their planes are not Desarguesian. The Hall spread of @thm:ndpl-hall is not among them, since it contains the opposite regulus and not $R$. The same test finds $6$ spreads that contain the opposite regulus.
:::

::: solution exr:ndpl-quasifield-order
Let $a \ne 0$ and $L_a(x) = a \circ x$. The map $L_a$ is additive by property 4. By property 6 with $m' = 0$, the equation $a \circ x = c$ has exactly one solution for each $c$, so $L_a$ is bijective. Also $L_a(1) = a$. So $a$ and $1$ have the same additive order $p$, and $p$ is finite since $Q$ is finite.

Suppose that $p = rs$ with $1 < r, s < p$. Then $r \cdot 1 \ne 0$ and $s \cdot 1 \ne 0$. By property 4, $(r \cdot 1) \circ (s \cdot 1) = s \cdot ((r \cdot 1) \circ 1) = rs \cdot 1 = 0$. But $0$ is the only solution of $(r \cdot 1) \circ x = 0$, so $s \cdot 1 = 0$, a contradiction. So $p$ is a prime. Then $(Q, +)$ is an abelian group in which $p x = 0$ for each $x$. So it is a vector space over $\mathbb{F}_p$, of finite dimension $n$, and $|Q| = p^n$.
:::

::: solution exr:ndpl-octonion-norm
Write $x = (a, b)$ with $a = x_0 + x_1 i + x_2 j + x_3 ij$ and $b = x_4 + x_5 i + x_6 j + x_7 ij$ in $\mathbb{H}$. This is the same element, since $e_4, \dots, e_7$ are $(0, 1)$, $(0, i)$, $(0, j)$ and $(0, ij)$. With $\gamma = -1$, the norm $N(a, b) = N(a) - \gamma N(b)$ of @def:ndpl-doubling gives $N(x) = N(a) + N(b) = x_0^2 + \dots + x_7^2$. So $N(x) = 0$ only for $x = 0$. If $xy = 0$, then $N(x) N(y) = N(xy) = 0$ by part 2 of @thm:ndpl-doubling, so $x = 0$ or $y = 0$. The coordinates of $xy$ are sums of products $x_s y_t$ with integer coefficients, so $N(x) N(y) = N(xy)$ writes the product of two sums of eight squares as a sum of eight squares.
:::

::: solution exr:ndpl-two-elements
From @eq:ndpl-doubling with $\gamma = -1$, and $u^2 = -u \bar u = -N(u)$: $e^2 = (u^2, 0) = -N(u)$, $f^2 = (-\bar b b, 0) = -N(b)$, $ef = (0, bu)$ and $fe = (0, b \bar u) = -ef$. Then
$$ e(ef) = (0, b u^2) = -N(u) f , \quad (ef) f = (-\bar b b u, 0) = -N(b) e , \quad (ef) e = (0, b u \bar u) = N(u) f , $$
$$ f (ef) = (-\bar u \bar b b, 0) = N(b) e , \qquad (ef)^2 = (-\overline{bu} \, bu, 0) = -N(u) N(b) . $$
Put $\alpha = -N(u)$ and $\beta = -N(b)$. The elements $1$, $e$, $f$, $ef$ are linearly independent: $e \notin \mathbb{R}$ since $u \ne 0$ and $\bar u = -u$, and $f = (0, b)$, $ef = (0, bu)$ are independent since $u \notin \mathbb{R}$. By the products above their span is closed under the product, and the products of basis elements are those of $1$, $i$, $j$, $k$ in the quaternion algebra $(\alpha, \beta)_{\mathbb{R}}$ of @def:csa-quaternion-algebra. So the span is a subalgebra isomorphic to it, and it is associative.

Let $a, b \in \mathbb{H}$. Write $a = a_0 + u$ with $a_0 \in \mathbb{R}$ and $\bar u = -u$. If $b = 0$, both elements lie in $\mathbb{H} \oplus 0$. If $u = 0$, they lie in the span of $1$ and $(0, b)$, which is closed under the product since $(0, b)^2 = -N(b)$. Otherwise they lie in the span of $1$, $e$, $f$, $ef$.
:::

::: solution exr:ndpl-quaternion-group
The element $2 = -1$ is a square, so $2 \circ x = x \circ 2 = -x$ for each $x$, by @chk:ndpl-opening. Put $z = 2$. We have $I \circ I = i^2 = z$, and $J \circ J = (1 + i)(1 + i)^3 = (1 + i)^4 = 2 = z$. Also $I \circ J = i (1 + i) = 2 + i$ and $J \circ I = (1 + i)(-i) = 1 + 2i = z \circ (I \circ J)$. The eight elements $z^e \circ I^a \circ J^b$ with $e, a, b \in \{0, 1\}$ are $1$, $i$, $1 + i$, $2 + i$, $2$, $2i$, $2 + 2i$, $1 + 2i$, all the nonzero elements.

In the quaternion group $\{ \pm 1, \pm i, \pm j, \pm k \}$ the same rules hold for $i$, $j$ and $z = -1$: $i^2 = j^2 = z$, $ji = z ij$, $z^2 = 1$, and $z$ commutes with all elements. The product of two words $z^e I^a J^b$ is computed from these rules only, by moving $z$ to the left and $J I$ to $z I J$. So the map $\pm 1 \mapsto z^e$, $i \mapsto I$, $j \mapsto J$, $k \mapsto I \circ J$, extended to the eight words, is an isomorphism of groups.
:::

::: solution exr:ndpl-fano-count
Let $a, b, c, d$ be a quadrangle whose three diagonal points lie on one line. The four points, the three diagonal points, the six sides and the line of the diagonal points form a Fano plane: each side contains two of the four points and one diagonal point. Conversely each quadrangle of a subplane of order $2$ has its diagonal points on one line, and a subplane of order $2$ has $7 \cdot 6 \cdot 4 \cdot 1 = 168$ ordered quadrangles. So the number of subplanes of order $2$ is the number of ordered quadrangles with collinear diagonal points, divided by $168$.

The function `FanoCount` of `examples/G25/ternary` counts in this way, and the test `TestFano` runs it. The counts are $0$ for $\mathbf{P}^2(\mathbb{F}_9)$, $51840$ for the Hall plane, and $33696$ for the Hughes plane. The dual of a Fano plane is a Fano plane, so the dual Hall plane has $51840$ subplanes of order $2$ too.
:::

::: solution exr:ndpl-two-translation-lines
The group $\Gamma(Q, l_1)$ fixes $P$, so it maps $l_2$ onto lines through $P$, and not onto $l_1$. Let $m \ne l_1$ be a line through $P$. The line $QR$ is not $l_1$, since $R \notin l_1$. It is not $m$, since otherwise $m$ contains $P$ and $Q$, so $m = l_1$. So $QR$ meets $m$ in one point $R'$. This point is not on $l_1$: the only point of $l_1$ on $QR$ is $Q$, and $Q \notin m$. Since $l_1$ is a translation line, some $\sigma \in \Gamma(Q, l_1)$ maps $R$ to $R'$. Then $\sigma(l_2)$ is the line through $P$ and $R'$, which is $m$.

By the transport step in the proof of @thm:ndpl-moufang, $\sigma \Gamma(C, l_2) \sigma^{-1} = \Gamma(\sigma C, m)$ for each point $C$ of $l_2$. So $m$ is a translation line, and so is $l_1$.
:::

::: solution exr:ndpl-hughes-dual
The test `TestSelfDual` of `examples/G25/ternary` builds the Hughes plane of order $9$ and its dual. It fixes a quadrangle that generates the plane and tries each ordered quadrangle of the dual as its image, and for each choice it extends the map by joins and meets. One choice gives a bijection from the points to the lines that maps collinear points to concurrent lines, and the test prints it. Hughes states that the plane of order $9$ is self-dual [@hughes1957, Section 3].
:::

::: solution exr:ndpl-lean-nine
The instance $x = 1$, $y = i$, $c = i$ is the one of @chk:ndpl-spreads: $(1 + i) \circ i = 1 + 2i$, but $1 \circ i + i \circ i = 2 + i$. The kernel checks it with `decide`.

```lean
theorem nmul_not_right_distrib : ∃ x y c : F9, nmul (x + y) c ≠ nmul x c + nmul y c :=
  ⟨(1, 0), (0, 1), (0, 1), by decide⟩
```

This proof was checked with Lean and Mathlib.
:::
