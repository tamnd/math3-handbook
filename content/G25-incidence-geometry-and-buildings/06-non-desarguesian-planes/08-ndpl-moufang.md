---
title: Moufang planes
---

A Desarguesian plane is $(C, l)$-transitive for all points $C$ and lines $l$ (@cor:dsrg-all). A translation plane is $(C, l)$-transitive for the points $C$ of one line $l$. Between the two lies a class named after Ruth Moufang: the planes that are $(C, l)$-transitive whenever $C$ lies on $l$. This section shows that the octonions of Section 6.7 give such a plane, and that this plane is not Desarguesian.

::: definition def:ndpl-moufang (Moufang plane) {lean="none: Mathlib has no central collineations of a plane; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
A projective plane is a **Moufang plane** if it is $(C, l)$-transitive (@def:dsrg-transitive) for each line $l$ and each point $C$ on $l$.
:::

So a plane is a Moufang plane if and only if each of its lines is a translation line. By @thm:dsrg-baer it is a Moufang plane if and only if it is $(C, l)$-Desarguesian for each point $C$ on a line $l$. Each Desarguesian plane is a Moufang plane.

## Alternative division rings

::: definition def:ndpl-alternative (Alternative division ring) {lean="none: Mathlib has no alternative rings; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
An **alternative division ring** is a set $D$ with two operations $+$ and $\cdot$, written $xy$ for $x \cdot y$, and the following properties.

1. $(D, +)$ is an abelian group with neutral element $0$.
2. $a(x + y) = ax + ay$ and $(x + y)a = xa + ya$ for all $a$, $x$, $y$.
3. There is an element $1 \ne 0$ with $1x = x1 = x$ for each $x$.
4. $x(xy) = x^2 y$ and $(yx)x = y x^2$ for all $x$, $y$, where $x^2 = xx$.
5. If $a \ne 0$, then for each $b$ the equations $ax = b$ and $ya = b$ have exactly one solution each.
:::

Each division ring is an alternative division ring. Let $C$ be a Cayley-Dickson doubling in which $N(x) \ne 0$ for each $x \ne 0$. Then $C$ is an alternative division ring: its product is bilinear, part 4 of @thm:ndpl-doubling gives property 4, and @eq:ndpl-doubling-inverse gives property 5. In particular $\mathbb{O}$ is an alternative division ring, and it is not associative by @ex:ndpl-octonions.

The definition does not ask for inverses with $a^{-1}(ab) = b$. In $\mathbb{O}$ we found them with the norm. In general they come from the laws, as follows. The associator of $x$, $y$, $z$ is
$$ (x, y, z) = (xy)z - x(yz) . $$
By property 2 it is additive in each of its three places. Property 4 says that $(x, x, y) = 0$ and $(y, x, x) = 0$.

::: lemma lem:ndpl-inverse (Inverses in an alternative division ring) {lean="none: Mathlib has no alternative rings"}
Let $D$ be an alternative division ring and $a \in D$, $a \ne 0$. There is exactly one element $a^{-1}$ with $a a^{-1} = 1$, and also $a^{-1} a = 1$. For each $b \in D$,
$$ a^{-1}(ab) = b = (ba)a^{-1} , \qquad a(a^{-1} b) = b = (b a^{-1}) a . $$
:::

::: proof
*Step 1.* For all $x$, $y$, $z$,
$$ 0 = (x + z, x + z, y) = (x, x, y) + (x, z, y) + (z, x, y) + (z, z, y) = (x, z, y) + (z, x, y) . $$
In the same way $(y, x, z) + (y, z, x) = 0$. So the associator changes its sign when we swap the first two or the last two places. In particular $(x, y, x) = -(x, x, y) = 0$, that is, $(xy)x = x(yx)$. We write $xyx$ for this element.

*Step 2.* For all $w$, $x$, $y$, $z$,
$$ (wx, y, z) - (w, xy, z) + (w, x, yz) = w(x, y, z) + (w, x, y)z . $$ {#eq:ndpl-teichmuller}
Indeed, when we expand the six associators, the terms $(wx)(yz)$ cancel, and both sides become $((wx)y)z - (w(xy))z + w((xy)z) - w(x(yz))$.

*Step 3.* Put $w = x$ in @eq:ndpl-teichmuller. Since $(x, x, yz) = 0$ and $(x, x, y) = 0$, we get
$$ (x, xy, z) = (x^2, y, z) - x(x, y, z) . $$ {#eq:ndpl-teich-square}

*Step 4.* We show that $(xyx)z = x(y(xz))$ for all $x$, $y$, $z$. We have
$$ (xyx)z - x(y(xz)) = \big((xy)x\big)z - (xy)(xz) + (xy)(xz) - x\big(y(xz)\big) = (xy, x, z) + (x, y, xz) . $$
By step 1 this is $-(x, xy, z) - (x, xz, y)$. By @eq:ndpl-teich-square, once for $y$ and once for $z$, it is
$$ -(x^2, y, z) - (x^2, z, y) + x\big((x, y, z) + (x, z, y)\big) = 0 , $$
since both sums change sign under a swap of the last two places and are therefore $0$.

*Step 5.* Let $u$ be the solution of $ua = 1$. By step 1, $(au)a = a(ua) = a = 1a$. The equation $ya = a$ has only one solution, so $au = 1$. Now step 4 with $x = a$ and $y = u$ gives $az = \big(a(ua)\big)z = a\big(u(az)\big)$ for each $z$. The equation $aw = az$ has only one solution, so $u(az) = z$. If also $av = 1$, then $v = u(av) = u1 = u$. So $a^{-1} = u$ is the one element with $a a^{-1} = 1$, and $a^{-1}(ab) = b$.

*Step 6.* Let $D^{\mathrm{op}}$ be the set $D$ with the product $x * y = yx$. Properties 1 to 5 hold for it, since they come in pairs that the new product swaps. The inverse of $a$ in $D^{\mathrm{op}}$ is again $a^{-1}$, so step 5 in $D^{\mathrm{op}}$ gives $(ba)a^{-1} = b$. The inverse of $a^{-1}$ is $a$, so the two identities for $a^{-1}$ in place of $a$ give $a(a^{-1} b) = b = (b a^{-1}) a$.
:::

The identity of step 4 is the left Moufang identity.

## The plane over an alternative division ring

Let $D$ be an alternative division ring. We use the points and lines of Section 6.3: the points $(x, y)$, $(m)$ and $(\infty)$, the lines $[m, b]$ with the equation $y = mx + b$, the lines $[c]$ with the equation $x = c$, and $l_\infty$. The point $(m)$ lies on $l_\infty$ and on the lines $[m, b]$, and $(\infty)$ lies on $l_\infty$ and on the lines $[c]$.

::: theorem thm:ndpl-moufang (The plane over an alternative division ring) {lean="none: this library has not stated it yet"}
Let $D$ be an alternative division ring.

1. $D$ is a quasifield, so $y = mx + b$ defines a translation plane $\Pi(D)$ with respect to $l_\infty$.
2. $\Pi(D)$ is a Moufang plane.
3. $\Pi(D)$ is Desarguesian if and only if the product of $D$ is associative.
:::

The plan of the proof:

1. Part 1 follows from @thm:ndpl-quasifield.
2. A collineation that maps $l$ to $l'$ carries $(C, l)$-transitivity over to $(C', l')$-transitivity.
3. Translations, shears and two involutions move $l_\infty$ to each line, so each line is a translation line.
4. Part 3 follows from @cor:ndpl-desarguesian.

::: proof
*Part 1.* We check @def:ndpl-quasifield. Properties 1, 3 and 4 are properties of $D$. From $0x = (0 + 0)x = 0x + 0x$ we get $0x = 0$, and in the same way $x0 = 0$. Property 5 is a part of property 5 of $D$. For $m \ne m'$ the equation $mx = m'x + c$ means $(m - m')x = c$, by the right distributive law, and this has exactly one solution. So $D$ is a quasifield, and @thm:ndpl-quasifield gives part 1.

*Transport.* Let $g$ be a collineation, $C$ a point and $l$ a line. A collineation $\alpha$ fixes each point of $l$ and each line through $C$ if and only if $g \alpha g^{-1}$ fixes each point of $g(l)$ and each line through $g(C)$. So $g \Gamma(C, l) g^{-1} = \Gamma(g(C), g(l))$. Let $\Pi(D)$ be $(C, l)$-transitive, and let $P'$, $P''$ be points of a line through $g(C)$, not $g(C)$ and not on $g(l)$. Some $\alpha \in \Gamma(C, l)$ maps $g^{-1}(P')$ to $g^{-1}(P'')$, and then $g \alpha g^{-1}$ maps $P'$ to $P''$. So $\Pi(D)$ is $(g(C), g(l))$-transitive. In particular, if $l$ is a translation line, then $g(l)$ is a translation line.

*Four kinds of collineations.* Each of the following maps is a bijection of the points that maps each line onto a line. Its inverse is of the same kind, so it is a collineation.

- The translations $\tau_{u, v}$ of @thm:ndpl-quasifield map $[m, b]$ to $[m, b + v - mu]$ and $[c]$ to $[c + u]$.
- For $k \in D$, the shear $\eta_k$ maps $(x, y)$ to $(x, y + kx)$ and $(m)$ to $(m + k)$, and fixes $(\infty)$. By the right distributive law, $mx + b + kx = (m + k)x + b$. So $\eta_k$ maps $[m, b]$ to $[m + k, b]$, and it fixes each $[c]$ and $l_\infty$. Its inverse is $\eta_{-k}$.
- The map $\sigma$ maps $(x, y)$ to $(y, x)$, exchanges $(0)$ and $(\infty)$, and maps $(m)$ to $(m^{-1})$ for $m \ne 0$. Let $m \ne 0$. The point $(x, mx + b)$ of $[m, b]$ goes to $(X, x)$ with $X = mx + b$, and by @lem:ndpl-inverse, $x = m^{-1}(mx) = m^{-1}X - m^{-1}b$. As $x$ runs through $D$, so does $X$. So $\sigma$ maps $[m, b]$ to $[m^{-1}, -m^{-1}b]$. It maps $[0, b]$ to $[b]$, $[c]$ to $[0, c]$, and $l_\infty$ to $l_\infty$. Also $\sigma^2 = 1$.
- The map $\tau$ maps $(x, y)$ to $(x^{-1}, y x^{-1})$ if $x \ne 0$, maps $(0, y)$ to $(y)$ and $(m)$ to $(0, m)$, and fixes $(\infty)$. For $x \ne 0$ the point $(x, mx + b)$ of $[m, b]$ goes to $(X, (mx)x^{-1} + bX)$ with $X = x^{-1}$, and $(mx)x^{-1} = m$ by @lem:ndpl-inverse. So the image is the point $(X, bX + m)$ of $[b, m]$. The other two points $(0, b)$ and $(m)$ of $[m, b]$ go to the points $(b)$ and $(0, m)$ of $[b, m]$. So $\tau$ maps $[m, b]$ to $[b, m]$. For $c \ne 0$ it maps $[c]$ to $[c^{-1}]$, since $y \mapsto y c^{-1}$ is a bijection. It exchanges $[0]$ and $l_\infty$. Also $\tau^2 = 1$, since $(y x^{-1}) x = y$ by @lem:ndpl-inverse.

*Part 2.* By part 1, $l_\infty$ is a translation line. Now $\tau$ maps $l_\infty$ to $[0]$, $\sigma$ maps $[0]$ to $[0, 0]$, $\eta_m$ maps $[0, 0]$ to $[m, 0]$, and $\tau_{0, b}$ maps $[m, 0]$ to $[m, b]$. Also $\tau_{c, 0}$ maps $[0]$ to $[c]$. So each line is the image of $l_\infty$ under a collineation, and by the transport step each line is a translation line.

*Part 3.* By @cor:ndpl-desarguesian, $\Pi(D)$ is Desarguesian if and only if the product is associative and $(x + y)a = xa + ya$ for all $x$, $y$, $a$. The second condition holds in $D$.
:::

So the plane $\Pi(\mathbb{O})$ over the octonions is a Moufang plane that is not Desarguesian. It is an infinite plane. The following two facts are stated without proof.

- Each Moufang plane is isomorphic to $\Pi(D)$ for an alternative division ring $D$. Szilasi states this with the little theorem of Desargues as the definition of a Moufang plane, which is our definition by @thm:dsrg-baer. For a proof he refers to the books of Hughes and Piper and of Stevenson [@szilasi2023, Sections 1 and 2]. He also states the theorem of Bruck and Kleinfeld and of Skornyakov: an alternative division ring is associative, or it is a Cayley-Dickson algebra over a field.
- By the theorem of Artin and Zorn, each finite alternative division ring is a field. So each finite Moufang plane is Desarguesian, and even Pappian [@keppens2020, Section 4.3].

So a finite plane that is not Desarguesian has a line that is not a translation line. The planes of Sections 6.1, 6.3, 6.4 and 6.5 have a translation line, and their duals have a translation point. @exr:ndpl-two-translation-lines shows what a second translation line forces.

::: check chk:ndpl-moufang
1. In $\mathbb{O}$, find $e_1^{-1}$ and check $e_1^{-1}(e_1 e_2) = e_2$.
2. Which line does the map $\tau$ of the proof send to $[2, 3]$? Which collineation of the proof sends $[0]$ to $[1, 1]$?
3. Where does the proof of part 2 of @thm:ndpl-moufang use the left inverse law $m^{-1}(mx) = x$, and where the right one?
:::
