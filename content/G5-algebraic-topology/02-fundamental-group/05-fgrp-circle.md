---
title: The circle
---

This section proves that $\pi_1(S^1) \cong \mathbb{Z}$. A loop in the circle is followed by a point that moves on the real line, and the loop has gone round as many times as that point has moved. The tool is the lifting of paths and homotopies to the line. With the circle done, the product rule gives the torus. The section ends with two programs that compute the degree of a polygon loop.

## Lifts to the real line

Let
$$ p \colon \mathbb{R} \to S^1 , \qquad p(x) = (\cos 2\pi x, \sin 2\pi x) . $$ {#eq:fgrp-p}
On $I$ it is the loop $\omega_1$ of @sec:fgrp-examples. We have $p(x) = p(y)$ exactly when $x - y$ is an integer. @fig:fgrp-helix draws $\mathbb{R}$ as the helix $x \mapsto (\cos 2\pi x, \sin 2\pi x, x)$ in $\mathbb{R}^3$, and $p$ as the projection to the plane of the circle. A lift of a map $f \colon Z \to S^1$ is a map $\tilde{f} \colon Z \to \mathbb{R}$ with $p \circ \tilde{f} = f$.

::: figure fig:fgrp-helix {fig=g5-fgrp-helix width=0.85}
The real line drawn as a helix over the circle, with $p$ the projection straight down. A loop $f$ in $S^1$ at $(1, 0)$ that goes twice round, and its lift $\tilde{f}$ from the point $0$ of the helix. The lift ends at the point $2$, two turns higher, so the degree of $f$ is $2$.
:::

::: lemma lem:fgrp-unique-lift (Uniqueness of lifts)
Let $Z$ be a connected space and let $u, v \colon Z \to \mathbb{R}$ be two lifts of the same map $f \colon Z \to S^1$. Then $u - v$ is a constant integer. If $u$ and $v$ agree at one point, then $u = v$.
:::

::: proof
For each $z$, $p(u(z)) = p(v(z))$, so $u(z) - v(z)$ is an integer. Let $n$ be its value at a point $z_0$. The set where $u - v = n$ is the preimage of the open interval $(n - \frac12, n + \frac12)$ under the continuous map $u - v$, so it is open. It is also the preimage of the closed interval $[n - \frac12, n + \frac12]$, so it is closed. It is not empty, so it is $Z$ by @prop:tcon-clopen.
:::

::: lean lem:fgrp-unique-lift
:::

We lift maps of the square first, on a grid of small squares. Paths are then a special case.

::: proposition prop:fgrp-homotopy-lifting (Homotopy lifting)
Let $F \colon I \times I \to S^1$ be a map and let $\tilde{x}_0 \in \mathbb{R}$ with $p(\tilde{x}_0) = F(0, 0)$. There is exactly one lift $\tilde{F} \colon I \times I \to \mathbb{R}$ of $F$ with $\tilde{F}(0, 0) = \tilde{x}_0$.
:::

::: proof
Uniqueness follows from @lem:fgrp-unique-lift, since $I \times I$ is connected. For existence, the two open arcs $U_+ = S^1 \setminus \{ (-1, 0) \}$ and $U_- = S^1 \setminus \{ (1, 0) \}$ cover the circle. The preimage $p^{-1}(U_+)$ is the union of the disjoint open intervals $(k - \frac12, k + \frac12)$, $k \in \mathbb{Z}$. On each of them $p$ is a bijection onto $U_+$, with the continuous inverse $(x, y) \mapsto k + \operatorname{atan2}(y, x) / 2\pi$. The same holds for $U_-$ with the intervals $(k, k + 1)$ and the inverse $(x, y) \mapsto k + \frac12 + \operatorname{atan2}(-y, -x) / 2\pi$.

The sets $F^{-1}(U_+)$ and $F^{-1}(U_-)$ form an open cover of the compact square. By @thm:cpt-lebesgue-number there is an $N$ such that $F$ maps each small square $S_{ij} = [\frac{i}{N}, \frac{i+1}{N}] \times [\frac{j}{N}, \frac{j+1}{N}]$ into $U_+$ or into $U_-$. We lift the small squares one at a time, row by row: first $j = 0$ with $i = 0, 1, \dots, N - 1$, then $j = 1$, and so on (@fig:fgrp-lifting-square).

Let $A$ be the union of the squares already done, with a lift $\tilde{F}$ on $A$ that is continuous and has $\tilde{F}(0, 0) = \tilde{x}_0$. Let $S = S_{ij}$ be the next square, with $F(S) \subseteq U$, where $U$ is $U_+$ or $U_-$. The set $S \cap A$ is the lower side of $S$, the left side, or their union, so it is connected. Its image under $\tilde{F}$ is connected and lies in $p^{-1}(U)$, so it lies in one of the disjoint open intervals, say $J$. For the first square, $A$ is empty, and $J$ is the interval that contains $\tilde{x}_0$. Let $\ell_J \colon U \to J$ be the inverse of $p$ on $J$, and put $\tilde{F} = \ell_J \circ F$ on $S$. On $S \cap A$ the old and the new values are lifts of the same point in $J$, and $p$ is injective on $J$, so they agree. Both $A$ and $S$ are closed, so $\tilde{F}$ is continuous on $A \cup S$ by @thm:tmap-pasting. After $N^2$ steps $\tilde{F}$ is defined on the whole square.
:::

::: lean prop:fgrp-homotopy-lifting
:::

::: figure fig:fgrp-lifting-square {fig=g5-fgrp-lifting-square width=0.9}
Homotopy lifting on a grid. (a) The square $I \times I$ cut into $4 \times 4$ small squares, numbered in the order of lifting. The shaded squares are done. The square $7$, which is $S_{21}$, is next, and its lower and left sides are already lifted. (b) $F$ maps $S_{21}$ into the arc $U_+$. Over $U_+$ the line falls into disjoint intervals, and the lift of the square goes into the interval that contains the lift of its lower and left sides.
:::

::: proposition prop:fgrp-path-lifting (Path lifting)
Let $f \colon I \to S^1$ be a path and let $\tilde{x}_0 \in \mathbb{R}$ with $p(\tilde{x}_0) = f(0)$. There is exactly one lift $\tilde{f} \colon I \to \mathbb{R}$ of $f$ with $\tilde{f}(0) = \tilde{x}_0$.
:::

::: proof
Put $F(s, t) = f(s)$, a map $I \times I \to S^1$ with $F(0, 0) = p(\tilde{x}_0)$. By @prop:fgrp-homotopy-lifting it has a lift $\tilde{F}$ with $\tilde{F}(0, 0) = \tilde{x}_0$. Then $\tilde{f}(s) = \tilde{F}(s, 0)$ is a lift of $f$ with $\tilde{f}(0) = \tilde{x}_0$. It is the only one, by @lem:fgrp-unique-lift, since $I$ is connected.
:::

::: lean prop:fgrp-path-lifting
:::

## The degree

::: definition def:fgrp-loop-degree (Degree of a loop in the circle)
Let $f$ be a loop in $S^1$ and $\tilde{f}$ a lift of $f$. The **degree of a loop** $f$ in the circle is $\deg f = \tilde{f}(1) - \tilde{f}(0)$.
:::

::: lean def:fgrp-loop-degree
:::

The number $\deg f$ is an integer, since $p(\tilde{f}(1)) = f(1) = f(0) = p(\tilde{f}(0))$. It does not depend on the lift, since two lifts differ by a constant (@lem:fgrp-unique-lift). For the loops of @eq:fgrp-omega, $s \mapsto n s$ is a lift of $\omega_n$, so $\deg \omega_n = n$. The loop of @fig:fgrp-helix has degree $2$.

::: lemma lem:fgrp-degree-homotopy (Homotopy through loops) {lean="none: this library has not stated it yet"}
Let $F \colon I \times I \to S^1$ be a map with $F(0, t) = F(1, t)$ for all $t$. Then the loops $F(\cdot, 0)$ and $F(\cdot, 1)$ have the same degree.
:::

::: proof
Let $\tilde{F}$ be a lift of $F$, by @prop:fgrp-homotopy-lifting. For each $t$ the path $s \mapsto \tilde{F}(s, t)$ lifts the loop $F(\cdot, t)$, so its degree is $\tilde{F}(1, t) - \tilde{F}(0, t)$. It is an integer that depends continuously on $t$, so it is constant on the connected space $I$, by the argument in the proof of @lem:fgrp-unique-lift.
:::

The basepoint may move in the lemma. So two maps $S^1 \to S^1$ that are homotopic give loops of the same degree, and we speak of the degree of a map $g \colon S^1 \to S^1$: it is the degree of the loop $g \circ \omega_1$.

::: theorem thm:fgrp-circle (The fundamental group of the circle)
The rule $[f] \mapsto \deg f$ is an isomorphism $\deg \colon \pi_1(S^1, (1, 0)) \to \mathbb{Z}$. It sends $[\omega_n]$ to $n$.
:::

::: proof
A path homotopy between loops at $(1, 0)$ satisfies the condition of @lem:fgrp-degree-homotopy. So $\deg$ is well defined on classes. Let $f$ and $g$ be loops at $(1, 0)$, with lifts $\tilde{f}$ and $\tilde{g}$ that start at $0$. Then $\tilde{f}(1) = \deg f$ is an integer, and the path equal to $\tilde{f}(2s)$ for $s \le \frac12$ and to $\deg f + \tilde{g}(2s - 1)$ for $s \ge \frac12$ is continuous and lifts $f \cdot g$, since $p(\deg f + x) = p(x)$. It ends at $\deg f + \deg g$, so $\deg$ is a homomorphism. It is surjective, since $\deg \omega_n = n$. Let $\deg f = 0$. Then $\tilde{f}$ is a loop at $0$ in $\mathbb{R}$, and $H(s, t) = (1 - t) \tilde{f}(s)$ is a path homotopy from $\tilde{f}$ to the constant loop. So $p \circ H$ is a path homotopy from $f$ to $c_{(1, 0)}$, and the kernel is trivial.
:::

::: lean thm:fgrp-circle
:::

By @thm:fgrp-basepoint the group at each point of the circle is $\mathbb{Z}$, so $S^1$ is not simply connected. By @cor:fgrp-contractible it is not contractible, which settles a claim of Chapter 1. So the circle letters of @ex:htpy-letters, as O, are not contractible, and the identity of $S^1$ is not nullhomotopic. The radial retraction $x \mapsto x / |x|$ is a homotopy equivalence from $\mathbb{R}^2 \setminus \{ 0 \}$ to $S^1$ (@prop:htpy-punctured-space), so $\pi_1(\mathbb{R}^2 \setminus \{ 0 \}) \cong \mathbb{Z}$. For a loop $\gamma$ in $\mathbb{R}^2 \setminus \{ 0 \}$ we call $\deg(\gamma / |\gamma|)$ the degree of $\gamma$ around $0$, written $\deg \gamma$.

## Maps of the circle

::: example ex:fgrp-semicircles (Two half circles)
Let $u(s) = (\cos \pi s, \sin \pi s)$ and $l(s) = (\cos \pi s, -\sin \pi s)$, the upper and the lower half of $S^1$, both from $(1, 0)$ to $(-1, 0)$. In $\mathbb{R}^2$ they are path homotopic, by the straight line homotopy. In $S^1$ they are not. If $u \simeq_p l$, then $u \cdot \bar{l} \simeq_p l \cdot \bar{l} \simeq_p c_{(1, 0)}$ by @lem:fgrp-product-classes and @prop:fgrp-path-laws. But $u \cdot \bar{l}$ is a loop at $(1, 0)$ with the lift $s \mapsto s$: on $[0, \frac12]$ it is $p(s)$, and on $[\frac12, 1]$ it is $\bar{l}(2s - 1) = l(2 - 2s) = (\cos 2\pi s, \sin 2\pi s) = p(s)$. So $\deg(u \cdot \bar{l}) = 1 \ne 0$. The same holds in $\mathbb{R}^2 \setminus \{ 0 \}$, since the radial retraction maps it onto $S^1$ and fixes $u$ and $l$. The straight line homotopy passes through $0$ at $s = \frac12$, $t = \frac12$, and no path homotopy from $u$ to $l$ avoids $0$.
:::

::: example ex:fgrp-circle-maps (Rotations and the reflection)
Let $\tau(x, y) = (x, -y)$ be the reflection of $S^1$ in the $x$-axis. It fixes $(1, 0)$, and $\tau \circ \omega_n = \omega_{-n}$, so $\tau_*$ is multiplication by $-1$ on $\pi_1(S^1, (1, 0)) \cong \mathbb{Z}$. The rotation $\mathrm{rot}_\alpha$ by the angle $\alpha$ is homotopic to $\mathrm{id}_{S^1}$ by the homotopy $(z, t) \mapsto \mathrm{rot}_{t\alpha}(z)$. The track of $(1, 0)$ is an arc $h$, and part 1 of @thm:fgrp-homotopy-invariance gives $(\mathrm{rot}_\alpha)_* = \beta_h$. Let $d$ be the change of a lift of the path $h$. A lift of $\bar{h} \cdot f \cdot h$ moves by $-d$, then by $\deg f$, then by $d$, so $\beta_h[f]$ has the degree of $[f]$. So each rotation has degree $1$, and $\tau$ has degree $-1$. Thus $\tau$ is not homotopic to a rotation. The antipodal map $z \mapsto -z$ is the rotation by $\pi$, so on $S^1$ it is homotopic to the identity.
:::

::: proposition prop:fgrp-circle-classes (Maps of the circle up to homotopy) {lean="none: Mathlib has the winding number of a loop, but not the degree of a map of the circle"}
Two maps $S^1 \to S^1$ are homotopic exactly when they have the same degree. So the degree is a bijection from the set $[S^1, S^1]$ of homotopy classes onto $\mathbb{Z}$, and the class of degree $n$ contains the map $z \mapsto z^n$.
:::

::: proof
Homotopic maps have the same degree, by @lem:fgrp-degree-homotopy and the remark after it. Conversely, let $g$ have degree $n$, and let $\tilde{f}$ be a lift of $g \circ \omega_1$, with $\tilde{f}(0) = x_0$ and so $\tilde{f}(1) = x_0 + n$. Put
$$ H(s, t) = p \bigl( (1 - t) \tilde{f}(s) + t (x_0 + n s) \bigr) . $$
Then $H(0, t) = p(x_0)$ and $H(1, t) = p(x_0 + n) = p(x_0)$, so each $H(\cdot, t)$ is a loop. The map $\omega_1 \times \mathrm{id}_I \colon I \times I \to S^1 \times I$ is continuous and onto, from a compact space to a Hausdorff one, so it is closed (@thm:tcpt-homeomorphism) and a quotient map (@prop:spq-closed-surjection). It glues only $(0, t)$ to $(1, t)$, where $H$ agrees, so $H$ gives a homotopy on $S^1 \times I$ by @thm:spq-quotient-universal. It goes from $g$ to the map $z \mapsto \mathrm{rot}_{2\pi x_0}(z^n)$, which is homotopic to $z \mapsto z^n$ by turning back the rotation. So each map of degree $n$ is homotopic to $z \mapsto z^n$, which has degree $n$ (@exr:fgrp-power-degree).
:::

This computes the set $[S^1, S^1]$ of Chapter 1. Each map $S^1 \to S^1$ is homotopic to exactly one of the maps $z \mapsto z^n$. The degree turns composition into multiplication. Let $f$ have degree $m$ and $g$ degree $n$. Then $f$ is homotopic to $z \mapsto z^m$ and $g$ to $z \mapsto z^n$, so $g \circ f$ is homotopic to $z \mapsto (z^m)^n = z^{mn}$ by @prop:htpy-composition, and $\deg(g \circ f) = m n$. For a homeomorphism $f$ this gives $\deg f \cdot \deg f^{-1} = \deg \mathrm{id} = 1$, so $f$ has degree $1$ or $-1$.

## The torus

::: corollary cor:fgrp-torus (The fundamental group of the torus) {lean="none: the proof needs the fundamental group of a product, which this library has not stated yet"}
Let $x_0 = ((1, 0), (1, 0))$. Then $\pi_1(T^2, x_0) \cong \mathbb{Z}^2$, and the class of the loop $(\omega_m, \omega_n)$ corresponds to $(m, n)$. The loops $a$ and $b$ of @ex:fgrp-torus-loops give the generators $(1, 0)$ and $(0, 1)$.
:::

::: proof
By G1, $T^2 \cong S^1 \times S^1$. Apply @prop:fgrp-product and @thm:fgrp-circle in each factor.
:::

This answers the question of @fig:fgrp-opening. The meridian $a$ does not shrink to a point, since $[a] \ne 1$, and it does not deform into the longitude $b$ with the basepoint fixed, since $[a] \ne [b]$. A loop at $x_0$ is path homotopic to $a$ exactly when its two coordinates have the degrees $1$ and $0$.

The group is abelian, so $a \cdot b \simeq_p b \cdot a$. @fig:fgrp-torus-loops shows a path homotopy. Let $q \colon I^2 \to T^2$, $q(s, t) = (p(s), p(t))$, be the quotient map of the square. It maps the bottom and the top sides to $a$, and the left and the right sides to $b$. So $a \cdot b$ is $q$ applied to the path along the bottom and up the right side, and $b \cdot a$ is $q$ applied to the path up the left side and along the top. Both paths go from $(0, 0)$ to $(1, 1)$ in the convex square, so they are path homotopic there, and $q$ carries the homotopy to $T^2$.

::: figure fig:fgrp-torus-loops {fig=g5-fgrp-torus-loops width=0.85}
The relation $a b = b a$ in the torus. (a) The square of the torus with the word $a b a^{-1} b^{-1}$, and the path along the bottom and up the right side, which is $a \cdot b$. (b) The path up the left side and along the top, which is $b \cdot a$. (c) Paths of the straight line homotopy between them, which sweep across the square through the diagonal.
:::

::: example ex:fgrp-solid-torus (The solid torus)
The solid torus is $D^2 \times S^1$, the doughnut of @fig:fgrp-opening with its inside. By @prop:fgrp-product, @ex:fgrp-convex and @thm:fgrp-circle, its group at $x_0 = ((1, 0), (1, 0))$ is isomorphic to $\{ 0 \} \times \mathbb{Z} \cong \mathbb{Z}$. The torus $S^1 \times S^1$ is its boundary, with the inclusion $i = j \times \mathrm{id}$, where $j \colon S^1 \to D^2$ is the inclusion. Since $j_*$ is trivial, the isomorphisms of @prop:fgrp-product turn $i_*$ into the homomorphism $(m, n) \mapsto n$ from $\mathbb{Z}^2$ to $\mathbb{Z}$. So the meridian $a$ shrinks to a point in the solid torus, as it bounds the disc $D^2 \times \{ (1, 0) \}$, but the longitude $b$ does not. A loop of the torus shrinks in the solid torus exactly when its second coordinate has degree $0$. Since $i_*$ is not injective, the boundary torus is not a retract of the solid torus, by the remark on retracts in @sec:fgrp-functor.
:::

::: example ex:fgrp-figure-eight (The figure eight is not simply connected)
Let $X = S^1 \vee S^1$ be the figure eight of @def:spq-wedge, with the wedge point $x_0$, and let $a$ and $b$ be loops at $x_0$ that run once round the first and the second circle. Let $r_1 \colon X \to S^1$ be the identity on the first circle, read as $S^1$ with $x_0 = (1, 0)$, and the constant map $x_0$ on the second. The two circles are closed in $X$ and $r_1$ is continuous on each, so $r_1$ is continuous by @thm:tmap-pasting. Define $r_2$ in the same way. The homomorphism $\gamma \mapsto ((r_1)_* \gamma, (r_2)_* \gamma)$ from $\pi_1(X, x_0)$ to $\mathbb{Z}^2$ sends $[a]$ to $(1, 0)$ and $[b]$ to $(0, 1)$, so it is onto. Thus $\pi_1(X, x_0)$ is not trivial. It is also not isomorphic to $\mathbb{Z}$, since an image of a cyclic group is cyclic and $\mathbb{Z}^2$ is not cyclic. By @thm:fgrp-homotopy-invariance, the figure eight and the circle, both not contractible, have different homotopy types. So the point, the circle and the figure eight lie in three different classes, and the letters of @ex:htpy-letters fall into exactly three homotopy types. Chapter 3 shows that $[a][b] \ne [b][a]$, so this homomorphism is not injective.
:::

## Polygon loops

A polygon loop is given by its vertices $v_0, v_1, \dots, v_{m-1}$ in $\mathbb{R}^2$. It runs along the edges from $v_k$ to $v_{k+1}$, with $v_m = v_0$, each edge in an equal time. We assume that no edge passes through $0$. For points $u = (u_1, u_2)$ and $v = (v_1, v_2)$ put
$$ \sigma(u, v) = \operatorname{atan2}(u_1 v_2 - u_2 v_1, \ u_1 v_1 + u_2 v_2) \in (-\pi, \pi) , $$ {#eq:fgrp-step}
the signed angle from the direction of $u$ to the direction of $v$. Here $\operatorname{atan2}(y, x)$ is the angle of the point $(x, y)$ in $(-\pi, \pi]$. The value $\pi$ does not occur, since that would put $0$ on the edge.

Along an edge from $u$ to $v$, the angle of the moving point changes by exactly $\sigma(u, v)$. If the line through $u$ and $v$ misses $0$, the edge lies in an open half plane bounded by a line through $0$. Its directions then lie in an open half circle, and a lift moves by the signed angle from $u$ to $v$, which is less than $\pi$ in size. If the line passes through $0$, then $u$ and $v$ point the same way, and the change and $\sigma(u, v)$ are both $0$. Adding over the edges gives
$$ \deg = \frac{1}{2\pi} \sum_{k=0}^{m-1} \sigma(v_k, v_{k+1}) . $$ {#eq:fgrp-angle-sum}

::: algorithm alg:fgrp-winding (Degree by angle steps)
1. input: the vertices $v_0, \dots, v_{m-1}$ of a polygon loop with no edge through $0$
2. $S \leftarrow 0$
3. for $k = 0, 1, \dots, m - 1$: $S \leftarrow S + \sigma(v_k, v_{k+1})$, with $v_m = v_0$
4. return the integer nearest to $S / 2\pi$
:::

The function `Steps` in `examples/G5/winding/winding.go` follows the algorithm. In floating point the sum $S$ is close to a multiple of $2\pi$, and step 4 rounds. The tests check that $S$ is within $10^{-9}$ of $2\pi \deg$.

A second method counts the crossings of a ray. A lift of the loop goes from a number $\tilde{x}_0$ to $\tilde{x}_0 + \deg$, so it passes the integers upward $\deg$ more times than downward. It passes an integer exactly when the moving point crosses the positive $x$ axis, upward when the point crosses it counterclockwise. A vertex on the axis is counted as above it, so that each passage is counted once.

::: algorithm alg:fgrp-crossing (Degree by signed crossings)
1. input: the vertices $v_0, \dots, v_{m-1}$ of a polygon loop with no edge through $0$
2. $D \leftarrow 0$
3. for each edge from $u$ to $v$: if $u_2 < 0 \le v_2$ or $v_2 < 0 \le u_2$, let $x = u_1 - u_2 (v_1 - u_1) / (v_2 - u_2)$, the point where the edge meets the $x$ axis
4. if $x > 0$, add $+1$ to $D$ when $u_2 < 0 \le v_2$ and $-1$ when $v_2 < 0 \le u_2$
5. return $D$
:::

The function `Crossings` in the same file follows it, and `Signs` returns the two counts. Both methods take time proportional to $m$. The second uses no angles and no rounding, only comparisons, a product and a quotient for each edge.

::: example ex:fgrp-pentagram (The pentagram)
Take the five points $(\cos \phi_k, \sin \phi_k)$ with $\phi_k = \frac{\pi}{2} + \frac{4\pi}{5} k$ for $k = 0, \dots, 4$, and join them in this order (@fig:fgrp-winding). Each step turns by $\sigma = \frac{4\pi}{5}$, so the sum is $4\pi$ and the degree is $2$. The positive $x$ axis is crossed twice upward and never downward, so the count is $2$ again. The tests of the package check these numbers. They also check a square round $0$ (degree $1$), the same square run twice (degree $2$) and a square that does not contain $0$ (degree $0$). The polygons of the loops $\omega_3$ and $\omega_{-2}$ give the degrees $3$ and $-2$. On $1000$ random polygons the two methods agree. A vertex at $0$ is reported as an error, and a vertex where the loop touches the positive axis and turns back gives one upward and one downward crossing, or none.
:::

::: figure fig:fgrp-winding {fig=g5-fgrp-winding width=0.6}
The pentagram as a polygon loop round the origin. The grey arcs mark the five angle steps of $\frac{4\pi}{5}$ each, which add up to $4\pi$. The dashed ray along the positive $x$ axis is crossed twice, both times upward. The degree is $2$.
:::

The count does not depend on the ray. A rotation of the plane adds a constant to the angle of the moving point, so it does not change the degree, and it turns any ray from $0$ into the positive $x$ axis.

::: example ex:fgrp-convex-polygon (Convex polygons)
Let $v_0, \dots, v_{m-1}$ be the vertices of a convex polygon $Q$, listed counterclockwise. First let $0$ lie in the interior of $Q$. Then $0$ lies on the left of each edge, so $u_1 v_2 - u_2 v_1 > 0$ for each edge from $u$ to $v$, and each step $\sigma(u, v)$ lies in $(0, \pi)$. A ray from $0$ meets the boundary of $Q$ at exactly one point. If it met the boundary at $b$ and at a farther point $b'$, then the convex hull of $b'$ and a small disc about $0$ would contain a disc about $b$. So the ray crosses the loop once, upward since the steps are positive, and the degree is $1$. Now let $0$ lie outside $Q$, and let $y$ be a point of $Q$ nearest to $0$, which exists since $Q$ is compact. For $k \in Q$ and $t \in (0, 1]$ the point $y + t (k - y)$ lies in $Q$, so $|y + t (k - y)|^2 \ge |y|^2$. This gives $2 y \cdot (k - y) + t |k - y|^2 \ge 0$, and as $t \to 0$, $y \cdot (k - y) \ge 0$. So $Q$ lies in the half plane $y \cdot x \ge |y|^2 > 0$, the ray from $0$ in the direction $-y$ misses $Q$, and the degree is $0$.
:::

::: check chk:fgrp-circle
1. Find a lift of the loop $f(s) = (\cos 2\pi s^2, \sin 2\pi s^2)$ that starts at $3$, and compute $\deg f$.
2. Let $f$ be a loop in $S^1$ that misses the point $(-1, 0)$. Why is $\deg f = 0$?
3. Which element of $\mathbb{Z}^2$ is the class of $a \cdot b \cdot \bar{a}$ in $\pi_1(T^2, x_0)$?
4. What does @eq:fgrp-angle-sum give for the triangle with the vertices $(1, 0)$, $(0, 1)$ and $(-1, -1)$?
5. Why does @alg:fgrp-crossing need the rule that a vertex on the axis counts as above it? Try the square with the vertices $(1, 0)$, $(0, 1)$, $(-1, 0)$ and $(0, -1)$.
:::
