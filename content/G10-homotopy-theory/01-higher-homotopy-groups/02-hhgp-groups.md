---
title: The homotopy groups
---

Take a map $f$ of the square $I^2$ to a space $X$ that sends the whole boundary to one point $x_0$. Glue the boundary of the square to one point, and you get a sphere. So $f$ is a map of $S^2$ that sends one point to $x_0$. Two such maps of the square sit side by side in a wider rectangle, and squeezing the rectangle back to a square gives a new map. This is the sum of the two maps, and it is the start of the group $\pi_2(X, x_0)$.

## Maps of cubes

Let $n \ge 1$. The cube $I^n$ has the points $s = (s_1, \ldots, s_n)$ with $0 \le s_i \le 1$, and its boundary $\partial I^n$ is the set of points with some $s_i \in \{ 0, 1 \}$. We write $s = (s_1, s')$ with $s' = (s_2, \ldots, s_n)$. A map $f \colon (I^n, \partial I^n) \to (X, x_0)$ is a map $f \colon I^n \to X$ with $f(\partial I^n) = x_0$. A homotopy of such maps is a homotopy $F \colon I^n \times I \to X$ with $F(s, t) = x_0$ for all $s \in \partial I^n$ and all $t$. The constant map with the value $x_0$ is $c$.

::: definition def:hhgp-homotopy-group (Homotopy groups) {lean="none: Mathlib defines HomotopyGroup, but math3-lean has no tie to this label yet"}
Let $X$ be a space with a point $x_0$, and let $n \ge 1$. The $n$-th **homotopy group** $\pi_n(X, x_0)$ is the set of homotopy classes $[f]$ of maps $f \colon (I^n, \partial I^n) \to (X, x_0)$, with the sum $[f] + [g] = [f + g]$ given by
$$ (f + g)(s_1, s') = \begin{cases} f(2 s_1, s') & \text{if } s_1 \le \frac{1}{2} , \\ g(2 s_1 - 1, s') & \text{if } s_1 \ge \frac{1}{2} . \end{cases} $$ {#eq:hhgp-sum}
The set $\pi_0(X, x_0)$ is the set of path components of $X$, with the component of $x_0$ as its base point.
:::

The two lines of @eq:hhgp-sum agree at $s_1 = \frac{1}{2}$, where both give $x_0$. So $f + g$ is continuous by the pasting lemma (@thm:tmap-pasting), and it sends $\partial I^n$ to $x_0$. If $F$ is a homotopy from $f$ to $f'$ and $G$ one from $g$ to $g'$, apply the same formula to $F_t$ and $G_t$ for each $t$. This gives a homotopy from $f + g$ to $f' + g'$. So the sum of classes is well defined. @fig:hhgp-sum shows it for $n = 2$.

::: figure fig:hhgp-sum {fig=g10-hhgp-sum width=0.8}
The sum $f + g$ for $n = 2$. The left half of the square carries $f$, squeezed to half its width, and the right half carries $g$. The boundary of the square and the middle line $s_1 = \frac{1}{2}$ go to $x_0$.
:::

For $n = 1$ the cube is the interval, a map $(I, \partial I) \to (X, x_0)$ is a loop at $x_0$, and @eq:hhgp-sum is the product of loops of G5. So $\pi_1(X, x_0)$ is the fundamental group, and @thm:fgrp-group says that it is a group.

## Cubes and spheres

The quotient $I^n / \partial I^n$ is a sphere. We fix a homeomorphism once, since the degree of a map needs it.

Let $S^n \subseteq \mathbb{R}^{n+1}$ have the coordinates $(y_0, \ldots, y_n)$, and let $s_0 = (1, 0, \ldots, 0)$ be its base point. For $s \in I^n$ put $u = 2 s - (1, \ldots, 1)$, so that $u \in [-1, 1]^n$. Let $|u|$ be the Euclidean norm and $\| u \|_\infty = \max_i |u_i|$. Put $v = (\| u \|_\infty / |u|) \, u$ for $u \ne 0$ and $v = 0$ for $u = 0$. Then let
$$ \varphi_n(s) = \Bigl( - \cos \pi |v| , \; - \sin(\pi |v|) \, \frac{v}{|v|} \Bigr) \in S^n , $$ {#eq:hhgp-phi}
with $\varphi_n(s) = (-1, 0, \ldots, 0)$ when $v = 0$. For $n = 1$ this is $\varphi_1(s) = (\cos 2 \pi s, \sin 2 \pi s)$.

::: lemma lem:hhgp-cube-sphere (Cubes and spheres) {lean="none: the statement uses a fixed homeomorphism of this text, which math3-lean has not stated"}
Let $n \ge 1$.

1. The map $\varphi_n$ sends $\partial I^n$ to $s_0$, and it induces a homeomorphism $\bar{\varphi}_n \colon I^n / \partial I^n \to S^n$.
2. The rule $f \mapsto f \circ \varphi_n$ gives a bijection from the based homotopy classes of maps $(S^n, s_0) \to (X, x_0)$ onto $\pi_n(X, x_0)$.
:::

::: proof
1. The map $u \mapsto v$ is continuous for $u \ne 0$, and $|v| = \| u \|_\infty$ tends to $0$ as $u \to 0$, so it is continuous at $0$. It is a bijection from $[-1, 1]^n$ onto the disc $D^n$, with the inverse $v \mapsto (|v| / \| v \|_\infty) \, v$, and $|v| = 1$ exactly when $s \in \partial I^n$. The map $\psi(v) = (- \cos \pi |v|, - \sin(\pi |v|) \, v / |v|)$ is continuous on $D^n$, also at $0$, since $\sin(\pi |v|) \to 0$. It sends the unit sphere $S^{n-1}$ to $s_0$. It is injective on the open disc, since $|v| \in [0, 1)$ is fixed by the first coordinate and $v / |v|$ by the others. It is onto: for $x \in S^n$ with $x \ne s_0$ choose $r \in [0, 1)$ with $- \cos \pi r = y_0$, and the direction from the other coordinates. So $\varphi_n$ induces a continuous bijection $\bar{\varphi}_n \colon I^n / \partial I^n \to S^n$ by @thm:spq-quotient-universal. The quotient is compact as the image of $I^n$, and $S^n$ is Hausdorff, so $\bar{\varphi}_n$ is a homeomorphism by @thm:tcpt-homeomorphism.
2. Let $q \colon I^n \to I^n / \partial I^n$ be the quotient map. By @thm:spq-quotient-universal a map $f \colon (I^n, \partial I^n) \to (X, x_0)$ is the same as a based map $I^n / \partial I^n \to X$, and by part 1 the same as a based map of $S^n$. A homotopy $F \colon I^n \times I \to X$ that is constant on $\partial I^n \times I$ factors through $(I^n / \partial I^n) \times I$, by @cor:htpy-quotient-homotopy. Conversely a based homotopy of maps of $S^n$, composed with $\varphi_n \times \mathrm{id}$, is a homotopy of maps of cubes. So the classes agree.
:::

So $\pi_n(X, x_0)$ is also the set $[S^n, X]_*$ of based homotopy classes of based maps $S^n \to X$. We write $\iota_n \in \pi_n(S^n, s_0)$ for the class of $\varphi_n$, which is the class of the identity of $S^n$.

## The group laws

A path in the first coordinate can be reparametrized, as for loops in G5. Let $\rho \colon I \to I$ be a map with $\rho(0) = 0$ and $\rho(1) = 1$. Then
$$ F_t(s_1, s') = f\bigl( (1 - t) \rho(s_1) + t s_1 , \, s' \bigr) $$ {#eq:hhgp-reparam}
is a homotopy from $f \circ (\rho \times \mathrm{id})$ to $f$. It sends $\partial I^n$ to $x_0$ at each time: if some $s_j$ with $j \ge 2$ is $0$ or $1$, the point stays in $\partial I^n$, and if $s_1 \in \{ 0, 1 \}$, then $(1 - t) \rho(s_1) + t s_1 = s_1$.

For $2 \le i \le n$ let $f +_i g$ be the sum @eq:hhgp-sum with the coordinate $s_i$ in place of $s_1$, so that $+ = +_1$. The five panels of @fig:hhgp-commute show the next proof for $n = 2$.

::: proposition prop:hhgp-abelian (The group laws) {lean="none: Mathlib proves both parts as HomotopyGroup.group and HomotopyGroup.commGroup, but math3-lean has no tie to this label yet"}
Let $n \ge 1$.

1. $\pi_n(X, x_0)$ is a group. Its identity is $[c]$, and the inverse of $[f]$ is the class of $\bar{f}(s_1, s') = f(1 - s_1, s')$.
2. Let $n \ge 2$. For each $i$ the sum $+_i$ gives the same group law on $\pi_n(X, x_0)$, and this group is abelian.
:::

::: proof
1. *Associativity.* Let $\rho$ be the map that is linear on $[0, \frac14]$, $[\frac14, \frac12]$ and $[\frac12, 1]$, with $\rho(\frac14) = \frac12$ and $\rho(\frac12) = \frac34$. On these three pieces $(f + g) + h$ is $f(4 s_1, s')$, $g(4 s_1 - 1, s')$ and $h(2 s_1 - 1, s')$. With $r = \rho(s_1)$ the map $f + (g + h)$ gives $f(2 r, s')$, $g(4 r - 2, s')$ and $h(4 r - 3, s')$, which are the same three maps. So $(f + g) + h = (f + (g + h)) \circ (\rho \times \mathrm{id})$, which is homotopic to $f + (g + h)$ by @eq:hhgp-reparam.

    *Identity.* $f + c = f \circ (\rho \times \mathrm{id})$ with $\rho(s_1) = \min(2 s_1, 1)$, since $f(1, s') = x_0$. Also $c + f = f \circ (\rho \times \mathrm{id})$ with $\rho(s_1) = \max(0, 2 s_1 - 1)$. Both are homotopic to $f$.

    *Inverse.* The map $f + \bar{f}$ is $f(2 s_1, s')$ for $s_1 \le \frac12$ and $f(2 - 2 s_1, s')$ for $s_1 \ge \frac12$. Let $H_t$ be $f(2 s_1 (1 - t), s')$ for $s_1 \le \frac12$ and $f((2 - 2 s_1)(1 - t), s')$ for $s_1 \ge \frac12$. The two lines agree at $s_1 = \frac12$. At $s_1 = 0$ and $s_1 = 1$ the value is $f(0, s') = x_0$, and for $s' \in \partial I^{n-1}$ it is $x_0$. So $H$ is a homotopy of maps of cubes from $f + \bar{f}$ to $H_1 = c$. Since $\bar{\bar{f}} = f$, the same homotopy for $\bar{f}$ gives $\bar{f} + f \simeq c$.

2. The proofs of part 1 work for $+_i$ with the coordinate $s_i$, so each $+_i$ is a group law with the identity $[c]$. For four maps $a, b, d, e$ we have the interchange law
$$ (a +_2 b) +_1 (d +_2 e) = (a +_1 d) +_2 (b +_1 e) . $$ {#eq:hhgp-interchange}
Both sides are $a(2 s_1, 2 s_2, \ldots)$ where $s_1, s_2 \le \frac12$, $b(2 s_1, 2 s_2 - 1, \ldots)$ where $s_1 \le \frac12 \le s_2$, $d(2 s_1 - 1, 2 s_2, \ldots)$ where $s_2 \le \frac12 \le s_1$, and $e(2 s_1 - 1, 2 s_2 - 1, \ldots)$ where $s_1, s_2 \ge \frac12$. Now
$$ f +_1 g \simeq (f +_2 c) +_1 (c +_2 g) = (f +_1 c) +_2 (c +_1 g) \simeq f +_2 g , $$
so $+_1$ and $+_2$ give the same sum on classes. Also
$$ \begin{aligned} f +_1 g & \simeq (f +_2 c) +_1 (c +_2 g) = (f +_1 c) +_2 (c +_1 g) \\ & \simeq (c +_1 f) +_2 (g +_1 c) = (c +_2 g) +_1 (f +_2 c) \simeq g +_1 f , \end{aligned} $$
by @eq:hhgp-interchange twice and the unit laws of part 1. So the group is abelian. For $i \ge 3$ the same two chains with the coordinates $s_1$ and $s_i$ show that $+_i$ and $+_1$ agree.
:::

::: figure fig:hhgp-commute {fig=g10-hhgp-commute width=0.95}
Why $f + g \simeq g + f$ for $n = 2$. (a) The sum $f + g$. (b) Shrink $f$ and $g$ into two smaller squares, with $x_0$ on the rest. (c) Slide $f$ down and $g$ up. (d) Move them past each other. (e) Move them back to the middle and grow them into $g + f$. Each step is a homotopy of maps of the square that keeps the boundary at $x_0$.
:::

For $n = 1$ the second coordinate is missing, and $\pi_1$ need not be abelian: the figure eight has a free group on two letters. For $n \ge 2$ we write the group law of $\pi_n$ as a sum.

## Induced homomorphisms

A based map $\varphi \colon (X, x_0) \to (Y, y_0)$ sends a map $f$ of the cube to $\varphi \circ f$.

::: proposition prop:hhgp-induced (Induced homomorphisms) {lean="none: math3-lean has no tie to this label yet"}
Let $n \ge 1$ and let $\varphi, \psi \colon (X, x_0) \to (Y, y_0)$ be based maps.

1. The rule $\varphi_*[f] = [\varphi \circ f]$ gives a homomorphism $\varphi_* \colon \pi_n(X, x_0) \to \pi_n(Y, y_0)$.
2. If $\varphi$ and $\psi$ are homotopic rel $x_0$, then $\varphi_* = \psi_*$.
3. $\mathrm{id}_* = \mathrm{id}$, and $(\chi \circ \varphi)_* = \chi_* \circ \varphi_*$ for a based map $\chi \colon (Y, y_0) \to (Z, z_0)$.
:::

::: proof
1. A homotopy $F$ from $f$ to $f'$ gives the homotopy $\varphi \circ F$ from $\varphi \circ f$ to $\varphi \circ f'$, so $\varphi_*$ is well defined. By @eq:hhgp-sum, $\varphi \circ (f + g) = (\varphi \circ f) + (\varphi \circ g)$ as maps.
2. Let $H$ be a homotopy rel $x_0$ from $\varphi$ to $\psi$. Then $(s, t) \mapsto H(f(s), t)$ sends $\partial I^n \times I$ to $H(x_0, t) = y_0$, so it is a homotopy from $\varphi \circ f$ to $\psi \circ f$.
3. Both hold for the maps of cubes, before taking classes.
:::

For $n = 0$ the same rule gives a map of pointed sets $\pi_0(X, x_0) \to \pi_0(Y, y_0)$, with the same three properties.

## Maps of spheres into spheres

A map from a sphere is nullhomotopic in the based sense exactly when it is nullhomotopic in the free sense. This lets us use results on free homotopies.

::: lemma lem:hhgp-based-null (Based and free null homotopies) {lean="none: math3-lean has no tie to this label yet"}
Let $i \ge 0$ and let $g \colon (S^i, s_0) \to (X, x_0)$ be a based map. If $g$ is homotopic to a constant map, then $g$ is homotopic rel $s_0$ to the constant map with the value $x_0$.
:::

::: proof
By @prop:htpy-nullhomotopic-extends, $g$ extends to a map $G \colon D^{i+1} \to X$. Let $H(x, t) = G((1 - t) x + t s_0)$ for $x \in S^i$. The segment from $x$ to $s_0$ lies in the convex set $D^{i+1}$, so $H$ is defined and continuous. It has $H_0 = g$, $H_1$ is constant with the value $G(s_0) = x_0$, and $H(s_0, t) = x_0$ for all $t$.
:::

For a based map $f \colon (I^n, \partial I^n) \to (S^n, s_0)$ let $\hat{f} \colon S^n \to S^n$ be the map with $\hat{f} \circ \varphi_n = f$, from @lem:hhgp-cube-sphere. Its degree (@def:cell-degree) depends only on the class of $f$, by part 2 of @thm:cell-degree-properties. We write $\deg [f] = \deg \hat{f}$. So $\deg \iota_n = 1$.

::: proposition prop:hhgp-spheres (Homotopy groups of spheres in low degrees) {lean="none: the statement uses the degree of a map of spheres, which Mathlib does not have"}
Let $n \ge 1$.

1. For $0 \le i < n$ the set $\pi_i(S^n, s_0)$ has one element.
2. The degree is a homomorphism $\deg \colon \pi_n(S^n, s_0) \to \mathbb{Z}$, and it is onto.
:::

::: proof
1. For $i = 0$ this holds since $S^n$ is path-connected. Let $1 \le i < n$ and let $a \in \pi_i(S^n, s_0)$. By @lem:hhgp-cube-sphere, $a$ is the class of a based map $g \colon S^i \to S^n$. By @cor:cell-spheres-homotopy, $g$ is homotopic to a constant map, so it is homotopic rel $s_0$ to the constant map by @lem:hhgp-based-null. So $a = 0$.

2. Let $W = I^n / \partial I^n$, with the base point $*$, which we identify with $S^n$ by $\bar{\varphi}_n$. Let $p \colon W \to W \vee W$ send the class of $s$ to the class of $(2 s_1, s')$ in the first copy if $s_1 \le \frac12$, and to the class of $(2 s_1 - 1, s')$ in the second copy if $s_1 \ge \frac12$. At $s_1 = \frac12$ both give the base point, so $p$ is continuous. By @eq:hhgp-sum, $\widehat{f + g} = (\hat{f} \vee \hat{g}) \circ p$.

    Let $i_1, i_2 \colon W \to W \vee W$ be the inclusions and $r_1, r_2 \colon W \vee W \to W$ the maps that collapse the other copy. Let $q \colon I^n \to W$ be the quotient map. Then $r_1 \circ p \circ q = q + c$ and $r_2 \circ p \circ q = c + q$ as maps $(I^n, \partial I^n) \to (W, *)$. By the proof of part 1 of @prop:hhgp-abelian, both are homotopic to $q$ as such maps, and by @cor:htpy-quotient-homotopy these homotopies pass to $W$. So $r_1 \circ p$ and $r_2 \circ p$ are homotopic to the identity of $W$. By @eq:exc-wedge, $i_{1*} + i_{2*} \colon H_n(W) \oplus H_n(W) \to H_n(W \vee W)$ is an isomorphism, and $(r_{1*}, r_{2*})$ is its inverse, since $r_j i_j = \mathrm{id}$ and $r_j i_k$ is constant for $j \ne k$. So for $x \in H_n(W)$,
$$ p_* x = i_{1*} r_{1*} p_* x + i_{2*} r_{2*} p_* x = i_{1*} x + i_{2*} x . $$
Since $(\hat{f} \vee \hat{g}) \circ i_1 = \hat{f}$ and $(\hat{f} \vee \hat{g}) \circ i_2 = \hat{g}$, we get $\widehat{f + g}_* x = \hat{f}_* x + \hat{g}_* x = (\deg \hat{f} + \deg \hat{g}) \, x$. So $\deg$ is a homomorphism. It sends $\iota_n$ to $1$, so it sends $k \iota_n$ to $k$ for each integer $k$, and it is onto.
:::

Section 3.5 proves that $\deg$ is an isomorphism, so that $\pi_n(S^n) \cong \mathbb{Z}$. Part 1 is the first sign that $\pi_i(X)$ sees the dimension of $X$ in a way that $\pi_1$ does not.

::: check chk:hhgp-groups
1. Write $f + g + h$ for three maps of the interval with the brackets $(f + g) + h$, and find the three intervals on which it uses $f$, $g$ and $h$.
2. Why does the proof of part 2 of @prop:hhgp-abelian fail for $n = 1$?
3. Let $f \colon (I^2, \partial I^2) \to (X, x_0)$. Show that $f(1 - s_1, s_2)$ and $f(s_1, 1 - s_2)$ give the same class in $\pi_2(X, x_0)$.
:::
