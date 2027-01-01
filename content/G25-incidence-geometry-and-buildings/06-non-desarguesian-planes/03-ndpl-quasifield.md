---
title: Quasifields and translation planes
---

The plane of Section 6.1 has a large group of collineations: the maps $(x, y) \mapsto (x + u, y + v)$. In this section we show that these maps exist exactly when $T(m, x, b) = m \circ x + b$ for a product $\circ$ that distributes from the left. Then we find the collineations that the other laws give. The sets $R$ may be infinite, so no step counts elements.

Recall from Chapter 2 that $\Gamma(C, l)$ is the group of the collineations that fix each point of $l$ and each line through $C$. The plane is $(C, l)$-transitive if for each line $m \ne l$ through $C$ and any two points $P$, $P'$ of $m$ that are not $C$ and not on $l$, some element of $\Gamma(C, l)$ maps $P$ to $P'$ (@def:dsrg-transitive).

::: definition def:ndpl-translation-plane (Translation plane) {lean="none: Mathlib has no central collineations of a plane; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
Let $l$ be a line of a projective plane $\Pi$. Then $\Pi$ is a **translation plane** with respect to $l$ if it is $(C, l)$-transitive for each point $C$ of $l$. We also say that $l$ is a translation line of $\Pi$. The elations with the axis $l$, together with $1$, are then called the translations.
:::

By @lem:dsrg-translations the translations form an abelian group $T$, and for any two points $P$, $P'$ off $l$ exactly one translation maps $P$ to $P'$. An affine plane is called a translation plane if its projective completion is one with respect to the line at infinity.

::: definition def:ndpl-quasifield (Quasifield, near-field) {lean="none: Mathlib has no quasifields; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
A **quasifield** is a set $Q$ with two operations $+$ and $\circ$ and the following properties.

1. $(Q, +)$ is an abelian group with neutral element $0$.
2. $0 \circ x = x \circ 0 = 0$ for each $x$.
3. There is an element $1 \ne 0$ with $1 \circ x = x \circ 1 = x$ for each $x$.
4. $a \circ (x + y) = a \circ x + a \circ y$ for all $a$, $x$, $y$.
5. If $a \ne 0$, then for each $c$ the equation $x \circ a = c$ has exactly one solution $x$.
6. If $m \ne m'$, then for each $c$ the equation $m \circ x = m' \circ x + c$ has exactly one solution $x$.

A quasifield in which $\circ$ is associative is called a near-field.
:::

With $m' = 0$, rule 6 says that for $a \ne 0$ the equation $a \circ x = c$ has exactly one solution. We write $m \circ x + b$ for $(m \circ x) + b$. A division ring is a quasifield, since $m x = m' x + c$ means $(m - m') x = c$. By Section 6.1 the product @eq:ndpl-nine makes $\mathbb{F}_9$ a near-field, and it is not a division ring. If $Q$ is finite, rule 6 follows from the others: the map $x \mapsto m \circ x - m' \circ x$ is injective, since $m \circ d = m' \circ d$ with $d \ne 0$ gives $m = m'$ by rule 5, and $m \circ x - m \circ y = m \circ (x - y)$ by rule 4.

In a near-field each $a \ne 0$ has an inverse from both sides. Let $a'$ be the solution of $x \circ a = 1$. Then $(a \circ a') \circ a = a \circ (a' \circ a) = a = 1 \circ a$, so $a \circ a' = 1$ by rule 5. We write $a^{-1} = a'$.

## The translations

::: theorem thm:ndpl-quasifield (Quasifields give translation planes) {lean="none: this library has not stated it yet"}
1. Let $Q$ be a quasifield. Then $T(m, x, b) = m \circ x + b$ makes $Q$ a planar ternary ring. Its plane $\Pi(Q)$ is a translation plane with respect to $l_\infty$, and the translations are the maps $\tau_{u, v} \colon (x, y) \mapsto (x + u, y + v)$ that fix each point of $l_\infty$.
2. Let $\Pi$ be a plane with four points $O$, $X$, $Y$, $J$ and its planar ternary ring $(R, T)$ as in @thm:ndpl-ternary. Suppose that $\Pi$ is a translation plane with respect to $l_\infty = XY$. Then there are operations $+$ and $\circ$ on $R$ that make $R$ a quasifield, with the elements $0$ and $1$ of $R$, such that $T(m, x, b) = m \circ x + b$ for all $m$, $x$, $b$.
:::

::: proof
*Part 1, the ternary ring.* We check the rules of @def:ndpl-ternary. Rules 1 and 2 follow from the properties 2 and 3 of a quasifield. Rule 3: $m \circ x + b = m' \circ x + b'$ means $m \circ x = m' \circ x + (b' - b)$, and this has one solution by property 6. Rule 4: $b = y - m \circ x$. Rule 5: let $x \ne x'$. By property 4, $m \circ x = m \circ (x - x') + m \circ x'$. So the two equations $m \circ x + b = y$ and $m \circ x' + b = y'$ hold if and only if $m \circ (x - x') = y - y'$ and $b = y' - m \circ x'$. By property 5 there is exactly one such $m$, and then one $b$.

*Part 1, the translations.* Let $u, v \in Q$, and let $\tau = \tau_{u, v}$ fix each point of $l_\infty$. The point $(x, m \circ x + b)$ of $[m, b]$ goes to $(x + u, m \circ x + b + v)$. Let $x' = x + u$. By property 4, $m \circ x = m \circ x' - m \circ u$. Since $+$ is commutative, the image is $(x', m \circ x' + b')$ with $b' = b + v - m \circ u$. So $\tau$ maps $[m, b]$ onto $[m, b']$. It maps $[c]$ onto $[c + u]$ and $l_\infty$ onto itself. It is a bijection of the points with the inverse $\tau_{-u, -v}$, so it is a collineation, and it fixes each point of $l_\infty$.

Let $C = (m)$. For $u \in Q$ the map $\tau_{u, m \circ u}$ maps each line $[m, b]$ onto $[m, b + m \circ u - m \circ u] = [m, b]$. So it fixes each line through $(m)$, and it lies in $\Gamma((m), l_\infty)$. Let $P = (x, m \circ x + b)$ and $P' = (x', m \circ x' + b)$ be points of $[m, b]$, and $u = x' - x$. Then $\tau_{u, m \circ u}(P) = (x', m \circ x + m \circ u + b) = P'$ by property 4. For $C = (\infty)$ the maps $\tau_{0, v}$ fix each line $[c]$, and $\tau_{0, y' - y}$ maps $(c, y)$ to $(c, y')$. So $\Pi(Q)$ is $(C, l_\infty)$-transitive for each $C$ on $l_\infty$. An elation with the axis $l_\infty$ that maps $(0, 0)$ to $(u, v)$ is unique by @lem:dsrg-translations, so the translations are the maps $\tau_{u, v}$.

*Part 2, the sum.* Let $T$ be the group of the translations. For $v \in R$ let $\beta_v \in T$ be the translation with $\beta_v(0, 0) = (0, v)$. It fixes $Y$, which is on its axis, and its centre is $Y$ if $v \ne 0$. So it maps each line $[c]$ onto itself. It also fixes $X$, so it maps each line through $X$ other than $l_\infty$ onto such a line. By rule 1 these lines are the lines $[0, y]$. The point $(x, y)$ is the common point of $[x]$ and $[0, y]$. So there is a map $h_v \colon R \to R$ with $\beta_v(x, y) = (x, h_v(y))$ for all $x$ and $y$, and $h_v(0) = v$. The line $[m, b]$ passes through $(m)$ and $(0, b)$, so its image passes through $(m)$ and $(0, h_v(b))$, and it is $[m, h_v(b)]$. The image of the point $(x, T(m, x, b))$ lies on it, so
$$ h_v\bigl(T(m, x, b)\bigr) = T\bigl(m, x, h_v(b)\bigr) \quad \text{and, with } b = 0, \quad h_v\bigl(T(m, x, 0)\bigr) = T(m, x, v) . $$ {#eq:ndpl-vertical}
We define $y + v = h_v(y)$ and $m \circ x = T(m, x, 0)$. Then @eq:ndpl-vertical says $T(m, x, v) = m \circ x + v$.

Now $\beta_0 = 1$, so $y + 0 = y$, and $0 + v = h_v(0) = v$. The translation $\beta_w \beta_v$ maps $(0, 0)$ to $\beta_w(0, v) = (0, v + w)$. By the uniqueness in @lem:dsrg-translations, $\beta_w \beta_v = \beta_{v + w}$, and so $(y + v) + w = y + (v + w)$. The inverse of $\beta_v$ fixes $[0]$, so it is $\beta_{v'}$ for some $v'$, and $\beta_{v + v'} = \beta_{v'} \beta_v = 1$ gives $v + v' = 0$. The group $T$ is abelian by @lem:dsrg-translations. So $\beta_{v + w} = \beta_w \beta_v = \beta_v \beta_w = \beta_{w + v}$, and applied to $(0, 0)$ this gives $v + w = w + v$. So $(R, +)$ is an abelian group with the neutral element $0$. The map $v \mapsto \beta_v$ is an isomorphism from it onto the group of the translations with centre $Y$.

*Part 2, the left distributive law.* For $u \in R$ let $\alpha_u \in T$ be the translation with $\alpha_u(0, 0) = (u, 0)$. Its centre is $X$ if $u \ne 0$, so it fixes each line $[0, y]$, and it maps lines through $Y$ to lines through $Y$. So $\alpha_u(x, y) = (k_u(x), y)$ for a map $k_u \colon R \to R$. The image of $[m, 0]$ passes through $(m)$ and $(u, 0)$, so it is $[m, b']$ with $m \circ u + b' = 0$. The image $(k_u(x), m \circ x)$ of the point $(x, m \circ x)$ lies on it, so
$$ m \circ x = m \circ k_u(x) - m \circ u . $$ {#eq:ndpl-horizontal}
For $m = 1$ this gives $k_u(x) = x + u$. Then @eq:ndpl-horizontal says $m \circ (x + u) = m \circ x + m \circ u$.

*Part 2, the other properties.* By rule 1, $0 \circ x = T(0, x, 0) = 0$ and $x \circ 0 = T(x, 0, 0) = 0$. By rule 2, $1 \circ x = x$ and $x \circ 1 = x$. Let $a \ne 0$. By rule 5 for the points $(0, 0)$ and $(a, c)$ there is exactly one pair $(m, b)$ with $T(m, 0, b) = 0$ and $T(m, a, b) = c$. The first equation says $b = 0$, so there is exactly one $m$ with $m \circ a = c$. By rule 3 with $b = 0$ and $b' = c$, for $m \ne m'$ there is exactly one $x$ with $m \circ x = m' \circ x + c$. So $R$ is a quasifield.
:::

The sum of part 2 is $x + b = T(1, x, b)$, and the product is $m \circ x = T(m, x, 0)$. So both are determined by $T$, and the proof shows more: if $\Pi$ is a translation plane with respect to $l_\infty$, then each coordinatization with $l_\infty = XY$ gives a quasifield.

Moulton's plane is not a translation plane with respect to $l_\infty$. Otherwise the quasifield of part 2 would have the sum $T(1, x, b) = x + b$ and the product $T(m, x, 0)$ of @eq:ndpl-moulton. This product does not distribute from the left, by @ex:ndpl-moulton.

## Shears and associativity

The other laws of a division ring give other central collineations. Recall that $X = (0)$ and $Y = (\infty)$, that the $x$-axis is $[0, 0]$, and that the $y$-axis is $[0]$.

::: proposition prop:ndpl-associative (Associativity and two kinds of homologies) {lean="none: this library has not stated it yet"}
Let $Q$ be a quasifield. The following are equivalent.

1. The product $\circ$ is associative, so $Q$ is a near-field.
2. $\Pi(Q)$ is $((\infty), [0, 0])$-transitive.
3. $\Pi(Q)$ is $((0), [0])$-transitive.
:::

::: proof
*1 implies 2.* Let $a \ne 0$, and let $h_a(x, y) = (x, a \circ y)$, $h_a(m) = (a \circ m)$ and $h_a(\infty) = (\infty)$. By rule 4 and associativity
$$ a \circ (m \circ x + b) = (a \circ m) \circ x + a \circ b , $$ {#eq:ndpl-h}
so $h_a$ maps $[m, b]$ onto $[a \circ m, a \circ b]$. It maps each $[c]$ onto itself and $l_\infty$ onto itself. It is a bijection of the points with the inverse $h_{a^{-1}}$, so it is a collineation. It fixes each point $(x, 0)$ and the point $(0)$ of $[0, 0]$, and each line through $(\infty)$. So $h_a \in \Gamma((\infty), [0, 0])$. The lines through $(\infty)$ other than $[0, 0]$ are the lines $[c]$ and $l_\infty$. On $[c]$ take $(c, y)$ and $(c, y')$ with $y, y' \ne 0$. Let $a$ solve $a \circ y = y'$ by rule 5. Then $a \ne 0$ and $h_a(c, y) = (c, y')$. On $l_\infty$ take $(m)$ and $(m')$ with $m, m' \ne 0$, and $a$ with $a \circ m = m'$.

*2 implies 1.* Let $a \ne 0$. By 2 there is $h \in \Gamma((\infty), [0, 0])$ with $h(0, 1) = (0, a)$, since both points lie on $[0]$ and not on $[0, 0]$. The map $h$ fixes each line $[x]$, and it fixes $(0)$, so it maps each line $[0, y]$ onto a line $[0, y']$. So $h(x, y) = (x, \varphi(y))$ for a map $\varphi$ with $\varphi(0) = 0$ and $\varphi(1) = a$. The line $l_\infty$ passes through the centre, so $h$ maps $(m)$ to a point $(m')$. It fixes $O$, so it maps $[m, 0]$ onto $[m', 0]$, and $\varphi(m \circ x) = m' \circ x$ for all $x$. With $x = 1$ we get $m' = \varphi(m)$. So $\varphi(m \circ x) = \varphi(m) \circ x$ for all $m$ and $x$. With $m = 1$ this gives $\varphi(x) = a \circ x$. So $a \circ (m \circ x) = (a \circ m) \circ x$. For $a = 0$ both sides are $0$.

*1 implies 3.* Let $a \ne 0$, and let $g_a(x, y) = (a \circ x, y)$, $g_a(m) = (m \circ a^{-1})$ and $g_a(\infty) = (\infty)$. The point $(x, m \circ x + b)$ goes to $(a \circ x, m \circ x + b)$, and by associativity $m \circ x = (m \circ a^{-1}) \circ (a \circ x)$. So $g_a$ maps $[m, b]$ onto $[m \circ a^{-1}, b]$. It maps $[c]$ onto $[a \circ c]$ and $l_\infty$ onto itself, and it has the inverse $g_{a^{-1}}$. So it is a collineation. It fixes each point $(0, y)$ and $(\infty)$ of $[0]$, and each line through $(0)$: the lines $[0, b]$ and $l_\infty$. So $g_a \in \Gamma((0), [0])$. On $[0, b]$ take $(x, b)$ and $(x', b)$ with $x, x' \ne 0$, and let $a$ solve $a \circ x = x'$. On $l_\infty$ take $(m)$ and $(m')$ with $m, m' \ne 0$. Let $z$ solve $m \circ z = m'$, so $z \ne 0$, and let $a = z^{-1}$.

*3 implies 1.* Let $a \ne 0$. By 3 there is $g \in \Gamma((0), [0])$ with $g(1, 1) = (a, 1)$, since both points lie on $[0, 1]$ and not on $[0]$. The map $g$ fixes each line $[0, y]$, and it fixes $(\infty)$, so it maps each line $[x]$ onto a line $[x']$. So $g(x, y) = (\psi(x), y)$ with $\psi(0) = 0$ and $\psi(1) = a$. It maps $(m)$ to some $(m'')$, and it fixes $O$, so it maps $[m, 0]$ onto $[m'', 0]$. So $m'' \circ \psi(x) = m \circ x$ for all $x$. With $x = 1$ we get $m'' \circ a = m$. With $m = a$ we get $m'' = 1$, so $\psi(x) = a \circ x$. So $m'' \circ (a \circ x) = (m'' \circ a) \circ x$ for all $x$. As $m$ runs through $Q$, the solution $m''$ of $m'' \circ a = m$ runs through $Q$, so $n \circ (a \circ x) = (n \circ a) \circ x$ for all $n$ and $x$.
:::

The elements of $\Gamma((\infty), [0, 0])$ and $\Gamma((0), [0])$ are homologies, since the centre is not on the axis. The collineations $(x, y) \mapsto (x, y + a \circ x)$ are called shears. They need the right distributive law, and @exr:ndpl-dual-translation asks what they give.

## The origin and the figure of Desargues

::: corollary cor:ndpl-desarguesian (When a translation plane is Desarguesian) {lean="none: this library has not stated it yet"}
Let $Q$ be a quasifield, and $O = (0, 0)$. The following are equivalent.

1. $Q$ is a division ring: $\circ$ is associative and $(x + y) \circ a = x \circ a + y \circ a$ for all $x$, $y$, $a$.
2. $\Pi(Q)$ is $(O, l_\infty)$-transitive.
3. $\Pi(Q)$ is Desarguesian.
:::

::: proof
*1 implies 2.* Let $a \ne 0$, let $k_a(x, y) = (x \circ a, y \circ a)$, and let $k_a$ fix each point of $l_\infty$. By the right distributive law and associativity, $(m \circ x + b) \circ a = m \circ (x \circ a) + b \circ a$. So $k_a$ maps $[m, b]$ onto $[m, b \circ a]$, and $[c]$ onto $[c \circ a]$. It has the inverse $k_{a^{-1}}$, so it is a collineation. It fixes each line through $O$: the lines $[m, 0]$ and $[0]$. So $k_a \in \Gamma(O, l_\infty)$. On $[m, 0]$ take $(x, m \circ x)$ and $(x', m \circ x')$ with $x, x' \ne 0$, and let $a = x^{-1} \circ x'$. Then $k_a$ maps the first point to the second. On $[0]$ take $(0, y)$ and $(0, y')$ with $y, y' \ne 0$, and $a = y^{-1} \circ y'$.

*2 implies 1.* Let $a \ne 0$. By 2 there is $k \in \Gamma(O, l_\infty)$ with $k(1, 1) = (a, a)$, since both points lie on $[1, 0]$. The map $k$ fixes $X$ and $Y$, so it maps lines through $Y$ to lines through $Y$ and lines through $X$ to lines through $X$. So $k(x, y) = (\kappa_1(x), \kappa_2(y))$. It fixes the line $[1, 0]$ through $O$, whose points are the points $(x, x)$, so $\kappa_1 = \kappa_2$. We write $\kappa$ for this map. Then $\kappa(0) = 0$ and $\kappa(1) = a$. The line $[m, 0]$ passes through $O$, so it is fixed, and $\kappa(m \circ x) = m \circ \kappa(x)$. With $x = 1$ this gives $\kappa(m) = m \circ a$, and so $(m \circ x) \circ a = m \circ (x \circ a)$. The line $[1, b]$ goes to the line through $(1)$ and $(0, \kappa(b))$, which is $[1, \kappa(b)]$. So $\kappa(x + b) = \kappa(x) + \kappa(b)$, which is $(x + b) \circ a = x \circ a + b \circ a$. For $a = 0$ both laws hold. So $Q$ is a ring with $1$ in which each $a \ne 0$ has an inverse, that is, a division ring.

*2 implies 3.* By @thm:ndpl-quasifield the plane $\Pi(Q)$ is $(C, l_\infty)$-transitive for each $C$ on $l_\infty$, and by 2 it is $(O, l_\infty)$-transitive. By part 1 of @thm:dsrg-coordinates it is isomorphic to $\mathbf{P}^2(D)$ for a division ring $D$. This plane is Desarguesian by @thm:dsrg-desargues.

*3 implies 2.* By @cor:dsrg-all a Desarguesian plane is $(C, l)$-transitive for each point $C$ and each line $l$.
:::

So the plane of Section 6.1 is a translation plane with respect to $l_\infty$. It is $((\infty), [0, 0])$-transitive and $((0), [0])$-transitive, since the product is associative. It is not $(O, l_\infty)$-transitive, and not Desarguesian, since the right distributive law fails. This is a second proof that the figure of @ex:ndpl-nine-figure can fail to close, and it needs no search.

The translation group $T$ of $\Pi(Q)$ is the group $Q \times Q$ with the sum of pairs. Chapter 2 asked for the numbers that stretch all translations and keep their directions. Here they form a subset of $Q$, and Section 6.4 computes it.

::: check chk:ndpl-quasifield
1. In the plane of Section 6.1, give the translation that maps $(1, 2)$ to $(i, 0)$, and find its centre.
2. Which rules of @def:ndpl-quasifield fail for the integers with the usual sum and product?
3. In the proof of "2 implies 1" in @prop:ndpl-associative, why does $h$ map the line $[0, y]$ onto a line $[0, y']$?
:::
