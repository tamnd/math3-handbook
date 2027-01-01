---
title: The fibre sequence
---

The Puppe sequence of Section 2.7 goes to the right and gives exact sequences of maps out of its terms. This section builds the dual sequence. It goes to the left, with loop spaces in place of suspensions and homotopy fibres in place of mapping cones, and it gives exact sequences of maps into its terms. With maps from $S^0$ it gives back the long exact sequence of Section 2.3. The comparison fixes the sign of the connecting map.

All spaces have base points, and maps and homotopies keep them. Let $f \colon E \to B$ be a based map, with $f(e_0) = b_0$. By @def:fibr-homotopy-fibre the homotopy fibre of $f$ over $b_0$ is
$$ F_f = \{ (e, \gamma) \in E \times B^I : \gamma(0) = f(e) , \; \gamma(1) = b_0 \} , $$
with the base point $(e_0, c_{b_0})$. We use facts 1 and 2 of Section 2.5, on evaluation and on the exponential law, without further mention.

## The homotopy fibre as a fibration

Let $\pi \colon F_f \to E$ be the projection $\pi(e, \gamma) = e$, and let
$$ \iota \colon \Omega B \to F_f , \qquad \iota(\gamma) = (e_0, \gamma) . $$ {#eq:fibr-iota}
A loop $\gamma$ at $b_0$ starts at $f(e_0)$ and ends at $b_0$, so $\iota$ maps into $F_f$. Its image is the fibre $\pi^{-1}(e_0)$. The map $\pi$ is a Hurewicz fibration, of a kind that has its own name.

::: definition def:fibr-principal (Principal fibration) {lean="none: Mathlib has no Hurewicz fibrations"}
Let $\varphi \colon X \to Y$ be a based map, and let $P Y \to Y$ be the path fibration of @prop:fibr-path-fibration. The **principal fibration** induced by $\varphi$ is the pullback of $P Y \to Y$ along $\varphi$,
$$ E_\varphi = \{ (x, \delta) \in X \times P Y : \delta(1) = \varphi(x) \} \to X , \qquad (x, \delta) \mapsto x . $$
:::

It is a Hurewicz fibration by @prop:fibr-path-fibration and @prop:fibr-pullback, and its fibre over $x_0$ is $\Omega Y$. The rule $(e, \gamma) \mapsto (e, \bar{\gamma})$ is a homeomorphism over $E$ from $F_f$ onto the space $E_\varphi$ of the definition for $\varphi = f$, where $\bar{\gamma}(s) = \gamma(1 - s)$. So $\pi \colon F_f \to E$ is the principal fibration induced by $f$, and $\Omega B \xrightarrow{\iota} F_f \xrightarrow{\pi} E$ is the inclusion of its fibre followed by the fibration.

::: remark
Let $p \colon E \to B$ be a Hurewicz fibration with the fibre $F$ over $b_0$, and $x_0 = e_0 \in F$. Lift the homotopy $G(\gamma, t) = \gamma(t)$ on $\Omega B \times I$ to $\tilde{G}$ with $\tilde{G}(\gamma, 0) = x_0$, and let $\lambda(\gamma) = \tilde{G}(\gamma, 1)$. So $\lambda \colon \Omega B \to F$ lifts each loop and takes the end point. Let $i \colon F \to F_p$ be the map $x \mapsto (x, c_{b_0})$ of @prop:fibr-fibre-homotopy-fibre. The homotopy $(\gamma, u) \mapsto (\tilde{G}(\gamma, u), \gamma^{[u]})$, with $\gamma^{[u]}(s) = \gamma(u + s(1 - u))$, runs from $\iota$ to $i \circ \lambda$. So $\iota$ is the map that lifts a loop and takes its end point, read in the homotopy fibre. For a map $p$ that is not a fibration, loops need not lift, and only $\iota$ makes sense.
:::

The next lemma is the dual of @lem:fibr-cone-exact.

::: lemma lem:fibr-fibre-exact (Maps into a homotopy fibre) {lean="none: Mathlib has no homotopy fibre"}
Let $f \colon E \to B$ be a based map and $Z$ a based space. Then the sequence of pointed sets
$$ [Z, F_f]_* \xrightarrow{\pi_*} [Z, E]_* \xrightarrow{f_*} [Z, B]_* $$
is exact. That is, a class $[g] \in [Z, E]_*$ lies in the image of $\pi_*$ if and only if $f \circ g$ is null-homotopic by a based homotopy.
:::

::: proof
The map $f \circ \pi$ is null-homotopic by the based homotopy $((e, \gamma), u) \mapsto \gamma(u)$. It starts at $\gamma(0) = f(e)$ and ends at $b_0$. So $f_* \pi_*$ sends each class to the base point. Conversely, let $H \colon Z \times I \to B$ be a based homotopy from $f \circ g$ to the constant map. Then $k(z) = (g(z), H(z, \cdot))$ is a based map $Z \to F_f$ by fact 2, and $\pi \circ k = g$.
:::

## The homotopy fibre of the projection

Let $F_\pi$ be the homotopy fibre of $\pi$ over $(e_0, c_{b_0})$. Its points are $((e, \gamma), \eta)$ with $(e, \gamma) \in F_f$ and $\eta$ a path in $E$ from $e$ to $e_0$. Let $\pi' \colon F_\pi \to F_f$ be the projection and $\iota_\pi \colon \Omega E \to F_\pi$ the map of @eq:fibr-iota for $\pi$, so $\iota_\pi(\eta) = ((e_0, c_{b_0}), \eta)$. For a based map $g \colon X \to Y$ we write
$$ - \Omega g \colon \Omega X \to \Omega Y , \qquad (- \Omega g)(\eta)(t) = g(\eta(1 - t)) . $$ {#eq:fibr-minus-loop}
So $- \Omega g = \Omega g \circ \nu$, where $\nu(\eta) = \bar{\eta}$ reverses loops.

::: lemma lem:fibr-fibre-projection (The homotopy fibre of the projection) {lean="none: Mathlib has no homotopy fibre"}
Let $f \colon E \to B$ be a based map. The map $j \colon \Omega B \to F_\pi$, $j(\gamma) = ((e_0, \gamma), c_{e_0})$, is a based homotopy equivalence. Moreover $\pi' \circ j = \iota$ and $\iota_\pi \simeq j \circ (- \Omega f)$.
:::

::: proof
The equation $\pi' \circ j = \iota$ holds by the definitions. Define $k \colon F_\pi \to \Omega B$ by
$$ k((e, \gamma), \eta) = \overline{f \circ \eta} \cdot \gamma . $$
Here $\overline{f \circ \eta}$ runs from $f(e_0) = b_0$ to $f(e)$, and $\gamma$ runs from $f(e)$ to $b_0$, so the product is a loop at $b_0$. The map $k$ is continuous and based.

First, $k j(\gamma) = c_{b_0} \cdot \gamma$. The homotopy of part 2 of @prop:fgrp-path-laws is a formula in the path, so it gives a based homotopy $k j \simeq \mathrm{id}$ on $\Omega B$. Next, for $u \in I$ let $\eta_{\le u}$ be the path $s \mapsto \eta(u s)$ from $e$ to $\eta(u)$, and $\eta^{[u]}(s) = \eta(u + s(1 - u))$, from $\eta(u)$ to $e_0$. Put
$$ K_u((e, \gamma), \eta) = \bigl( (\eta(u), \; \overline{f \circ \eta_{\le u}} \cdot \gamma), \; \eta^{[u]} \bigr) . $$
The path $\overline{f \circ \eta_{\le u}} \cdot \gamma$ runs from $f(\eta(u))$ to $b_0$, so $K_u$ maps into $F_\pi$. It is continuous in all variables and keeps the base point. At $u = 1$ it is $j k$. At $u = 0$ it is $((e, c_{f(e)} \cdot \gamma), \eta)$, and the homotopy of part 2 of @prop:fgrp-path-laws joins this to the identity. So $j k \simeq \mathrm{id}$.

Last, $k \iota_\pi(\eta) = \overline{f \circ \eta} \cdot c_{b_0}$, which is homotopic to $\overline{f \circ \eta} = (- \Omega f)(\eta)$ by the same part of @prop:fgrp-path-laws. So $\iota_\pi \simeq j k \iota_\pi \simeq j \circ (- \Omega f)$.
:::

## The fibre sequence

Let $X_0 = B$, $X_1 = E$, $X_2 = F_f$ and $X_{k + 3} = \Omega X_k$. Let $g_1 = f$, $g_2 = \pi$, $g_3 = \iota$ and $g_{k + 3} = - \Omega g_k$. Then $g_k \colon X_k \to X_{k - 1}$. The sequence
$$ \cdots \to \Omega^2 B \xrightarrow{- \Omega \iota} \Omega F_f \xrightarrow{- \Omega \pi} \Omega E \xrightarrow{- \Omega f} \Omega B \xrightarrow{\iota} F_f \xrightarrow{\pi} E \xrightarrow{f} B $$ {#eq:fibr-fibre-sequence}
is the fibre sequence of $f$. The map $\Omega B \to F_f$ is $\iota$ of @eq:fibr-iota, and the map $\Omega E \to \Omega B$ is $- \Omega f$.

The group structure on maps into a loop space comes from Section 2.7. By @thm:hhgp-suspension-loop, $[Z, \Omega X]_*$ is in bijection with $[\Sigma Z, X]_*$, and the sum @eq:fibr-suspension-sum goes to the product of loops at each point of $Z$. So $[Z, \Omega X]_*$ is a group by @prop:fibr-suspension-group, and $[Z, \Omega^2 X]_*$ is abelian. The inverse of $[h]$ is $[\nu \circ h]$.

::: theorem thm:fibr-fibre-sequence-exact (Maps into the fibre sequence) {lean="none: Mathlib has no homotopy fibre"}
Let $f \colon E \to B$ be a based map and $Z$ a based space.

1. The sequence of pointed sets
$$ \cdots \to [Z, \Omega F_f]_* \to [Z, \Omega E]_* \to [Z, \Omega B]_* \xrightarrow{\iota_*} [Z, F_f]_* \xrightarrow{\pi_*} [Z, E]_* \xrightarrow{f_*} [Z, B]_* , $$
with the maps $(g_k)_*$ of @eq:fibr-fibre-sequence, is exact at each term except the last.
2. The terms $[Z, X_k]_*$ are groups for $k \ge 3$ and abelian for $k \ge 6$.
3. The sequence stays exact when each $g_k$ with $k \ge 4$ is replaced by $\Omega^m g_r$, where $k = 3m + r$ with $r \in \{ 1, 2, 3 \}$. After this change, each map between two groups is a homomorphism.
:::

::: proof
The proof is the proof of @thm:fibr-puppe and @thm:fibr-cofibre-exact with all arrows turned around. Let $Y_0 = B$, $Y_1 = E$ and $e_1 = f$. For $k \ge 1$ let $Y_{k + 1} = F_{e_k}$, and let $e_{k + 1} \colon Y_{k + 1} \to Y_k$ be the projection. For $k \ge 0$, @lem:fibr-fibre-projection for $e_{k + 1}$ gives a based homotopy equivalence $j_k \colon \Omega Y_k \to Y_{k + 3}$ with
$$ e_{k + 3} \circ j_k = \iota_{e_{k + 1}} , \qquad \iota_{e_{k + 2}} \simeq j_k \circ (- \Omega e_{k + 1}) . $$
Let $w_0$, $w_1$, $w_2$ be identity maps and $w_{k + 3} = j_k \circ \Omega w_k$. Then each $w_k \colon X_k \to Y_k$ is a based homotopy equivalence. The squares satisfy $e_k \circ w_k \simeq w_{k - 1} \circ g_k$: with equality for $k \le 3$, and for $k = m + 4$ by the chain
$$ e_{m + 4} w_{m + 4} = \iota_{e_{m + 2}} \Omega w_{m + 1} \simeq j_m \circ (- \Omega (e_{m + 1} w_{m + 1})) \simeq j_m \circ (- \Omega (w_m g_{m + 1})) = w_{m + 3} \, g_{m + 4} . $$
The middle step uses the square for $k = m + 1$. By @lem:fibr-fibre-exact, applied to each $e_k$, the sequence of the $[Z, Y_k]_*$ is exact. The bijections $(w_k)_*$ carry it to the sequence of part 1, so part 1 holds.

Part 2 is the remark before the theorem. For part 3, the bijection of @thm:hhgp-suspension-loop carries the reversal of a loop coordinate to the reflection of a suspension coordinate. So each reversal acts on $[Z, \Omega^m X]_*$ as the inverse map of the group, by the proof of part 3 of @thm:fibr-cofibre-exact. As there, $g_k$ and $\Omega^m g_r$ give maps with the same image and the same preimage of the base point. The maps $(\Omega^m g_r)_*$ are homomorphisms by part 2 of @prop:fibr-suspension-group and the naturality of @thm:hhgp-suspension-loop.
:::

May [@may1999b, Chapter 8, Section 6] states the theorem with the same maps $\iota$ and $- \Omega f$. In the proof, each map $e_{k + 1}$ is the principal fibration induced by $e_k$. So the fibre sequence is, up to homotopy equivalence, a tower of principal fibrations, each with the loop space of the previous base as its fibre.

## Maps from the zero sphere and the sign

Take $Z = S^0 = \{ 1, -1 \}$, with the base point $1$. A based map $S^0 \to Y$ is a point of $Y$, and a based homotopy is a path. So $[S^0, Y]_* = \pi_0(Y)$. By @cor:hhgp-loop-shift, used $n$ times, $[S^0, \Omega^n Y]_* = \pi_0(\Omega^n Y)$ is in bijection with $\pi_n(Y)$. Part 1 of @thm:fibr-fibre-sequence-exact then reads
$$ \cdots \to \pi_n(F_f) \to \pi_n(E) \xrightarrow{f_*} \pi_n(B) \to \pi_{n - 1}(F_f) \to \cdots \to \pi_0(E) \to \pi_0(B) . $$
For a Serre fibration $p$, @prop:fibr-fibre-homotopy-fibre replaces $F_p$ by the fibre $F$. This gives a long exact sequence with the terms of @thm:fibr-long-exact. The next proposition compares its maps $\pi_n(B) \to \pi_{n-1}$ with the connecting map $\partial$. It needs the way the classes change when the coordinates of the cube are permuted.

::: lemma lem:fibr-cube-symmetry (Symmetries of the cube) {lean="none: math3-lean has no tie to this label yet"}
Let $n \ge 2$ and $f \colon (I^n, \partial I^n) \to (X, x_0)$. Let $T \colon I^n \to I^n$ either reverse one coordinate, $s_i \mapsto 1 - s_i$, or exchange two coordinates. Then $[f \circ T] = - [f]$ in $\pi_n(X, x_0)$.
:::

::: proof
For the reversal of $s_1$ this is part 1 of @prop:hhgp-abelian. For the reversal of $s_i$, the same proof with the sum $+_i$ in the coordinate $s_i$ shows that $[f \circ T]$ is the inverse of $[f]$ for $+_i$. By part 2 of @prop:hhgp-abelian the sum $+_i$ is the sum of $\pi_n$. Now let $T$ exchange $s_i$ and $s_j$, and let $T_i$ reverse $s_i$. The map $T \circ T_i$ acts on the square of the coordinates $s_i, s_j$ as a rotation by a quarter turn about its centre. As in the proof of @lem:fibr-two-flips, with the angle $\frac{\pi}{2} u$ in place of $\pi u$, it is homotopic to the identity through maps that send $\partial I^n$ into itself. So $g = f \circ T \circ T_i$ satisfies $[g] = [f]$, and $f \circ T = g \circ T_i$ has the class $- [g] = - [f]$.
:::

::: proposition prop:fibr-connecting-sign (The sign of the connecting map) {lean="none: Mathlib has no Serre fibrations"}
Let $p \colon E \to B$ be a Serre fibration, $F = p^{-1}(b_0)$, $x_0 = e_0 \in F$, and $i \colon F \to F_p$, $i(x) = (x, c_{b_0})$. For $n \ge 1$ let $\sigma \colon \pi_n(B, b_0) \to \pi_{n - 1}(\Omega B, c)$ be the inverse of the bijection of @cor:hhgp-loop-shift, and let $\partial$ be the map of @eq:fibr-boundary.

1. For $n \ge 2$, $i_* \circ \partial = (-1)^n \, \iota_* \circ \sigma$ as homomorphisms $\pi_n(B, b_0) \to \pi_{n - 1}(F_p)$.
2. For $n = 1$, $i_* \partial [\gamma] = \iota_* \sigma [\bar{\gamma}]$, the path component of $(x_0, \bar{\gamma})$ in $F_p$.
:::

::: proof
Let $f \colon (I^n, \partial I^n) \to (B, b_0)$, and let $\tilde{f}$ be a lift with $\tilde{f}(J^{n-1}) = x_0$. Write the points of $I^n$ as $(s', s_n)$ with $s' \in I^{n-1}$. For $u \in I$ put
$$ K_u(s') = \bigl( \tilde{f}(s', u), \; \tau \mapsto f(s', u (1 - \tau)) \bigr) . $$
The path runs from $f(s', u) = p \tilde{f}(s', u)$ to $f(s', 0) = b_0$, so $K_u(s') \in F_p$. For $s' \in \partial I^{n-1}$, the point $(s', u)$ lies in $J^{n-1}$ and $f(s', \cdot) = b_0$, so $K_u(s')$ is the base point. At $u = 0$, $K_0(s') = i(\tilde{f}(s', 0))$, which represents $i_* \partial [f]$. At $u = 1$, $K_1(s') = (x_0, \tau \mapsto f(s', 1 - \tau)) = \iota(G(s'))$, with $G(s')(\tau) = f(s', 1 - \tau)$. So $i_* \partial [f] = \iota_* [G]$.

The rule of @cor:hhgp-loop-shift sends $[G]$ to the class of $(t, s') \mapsto G(s')(t) = f(s', 1 - t)$. This is $f \circ P$, where $P(t, s_1, \ldots, s_{n-1}) = (s_1, \ldots, s_{n-1}, 1 - t)$. So $[G] = \sigma [f \circ P]$. For $n = 1$, $f \circ P = \bar{f}$, and this is part 2. For $n \ge 2$, $P$ is the reversal of the first coordinate followed by $n - 1$ exchanges of neighbouring coordinates. By @lem:fibr-cube-symmetry, $[f \circ P] = (-1)^n [f]$. Since $\sigma$ and $\iota_*$ are homomorphisms for $n \ge 2$, part 1 follows.
:::

Since $i_*$ is a bijection by @prop:fibr-fibre-homotopy-fibre, the proposition gives $\partial$ in terms of $\iota$. The sign $(-1)^n$ has two sources: the connecting map of @eq:fibr-boundary uses the last coordinate, and the lift ends at $x_0$. The loop coordinate of @cor:hhgp-loop-shift is the first, and $\iota$ puts the loop in the forward direction.

::: example ex:fibr-sign-test (The test with the real line)
Let $p \colon \mathbb{R} \to S^1$, $p(t) = e^{2 \pi i t}$, with $b_0 = 1$ and $x_0 = 0$, and let $\omega(t) = e^{2 \pi i t}$. By @ex:fibr-les-covering, $\partial [\omega] = -1$. On the other side, a point $(x, \gamma)$ of $F_p$ determines the end of the lift of $\gamma$ that starts at $x$, an integer. This integer is constant on path components, by @thm:covr-homotopy-lifting. For $i(-1) = (-1, c_1)$ it is $-1$. For $(0, \bar{\omega})$ it is also $-1$, since the lift of $\bar{\omega}$ from $0$ is $t \mapsto -t$. So $i_* \partial [\omega] = [(0, \bar{\omega})] = \iota_* \sigma [\bar{\omega}]$, as part 2 says. With $[\omega]$ in place of $[\bar{\omega}]$ the integer would be $+1$, the wrong component.
:::

The sign row of the table of Section 1.4 records this result: $i_* \circ \partial = (-1)^n \iota_* \circ \sigma$ for $n \ge 2$, and $i_* \partial [\gamma] = \iota_* \sigma [\bar{\gamma}]$ for $n = 1$. For exactness the sign does not matter, since a homomorphism and its negative have the same image and kernel.

::: check chk:fibr-fibre-sequence
1. Let $f \colon E \to \mathrm{pt}$ be the map to a point. What are $F_f$, $\pi$ and $\iota$, and what does part 1 of @thm:fibr-fibre-sequence-exact say?
2. In @lem:fibr-fibre-projection, check that $K_u$ keeps the base point $((e_0, c_{b_0}), c_{e_0})$.
3. For $n = 2$, what is the sign in part 1 of @prop:fibr-connecting-sign, and which two coordinate changes make it up?
:::
