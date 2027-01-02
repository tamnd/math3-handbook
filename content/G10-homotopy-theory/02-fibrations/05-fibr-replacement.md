---
title: Making a map a fibration
---

Most maps are not fibrations. The inclusion of a point into a circle is not one, since a path that leaves the point has no lift. But each map is a fibration after a change of its source within its homotopy type. The new source keeps a point of $A$ together with a path in $B$ that starts at its image. This section builds it, defines the homotopy fibre of a map, and compares it with the fibre when the map is a fibration already.

## Spaces of paths

For a space $B$ let $B^I = C(I, B)$ be the space of paths in $B$, with the compact-open topology of @def:fsp-compact-open. Since $I$ is compact Hausdorff, two facts of G1 apply.

1. The evaluation $B^I \times I \to B$, $(\gamma, s) \mapsto \gamma(s)$, is continuous (@thm:fsp-evaluation).
2. A map $\Gamma \colon Z \times I \to B$ is continuous exactly when $z \mapsto \Gamma(z, \cdot)$ is a continuous map $Z \to B^I$ (@thm:fsp-exponential-law). We call these two maps adjoint.

We use them in the following way. A rule that builds a path $\delta_z$ from data that depend continuously on $z$ gives a continuous map $z \mapsto \delta_z$, provided that $(z, s) \mapsto \delta_z(s)$ is continuous. By fact 1 this holds when the formula for $\delta_z(s)$ evaluates given paths at points that depend continuously on $(z, s)$.

Let $f \colon A \to B$ be a map. We define
$$ E_f = \{ (a, \gamma) \in A \times B^I : \gamma(0) = f(a) \} , \qquad p(a, \gamma) = \gamma(1) . $$
Let $\iota \colon A \to E_f$ be $\iota(a) = (a, c_{f(a)})$, where $c_b$ is the constant path at $b$. Then $p \circ \iota = f$. For a based space $(X, x_0)$ and the inclusion of the point, $f \colon \{ x_0 \} \to X$, the space $E_f$ is the space
$$ P X = \{ \gamma \in X^I : \gamma(0) = x_0 \} $$
of paths that start at $x_0$, with the end point map $p(\gamma) = \gamma(1)$. The fibre of $p \colon P X \to X$ over $x_0$ is the loop space $\Omega X$ of @def:hhgp-loop-space.

@fig:fibr-path-space shows a point of $E_f$.

::: figure fig:fibr-path-space {fig=g10-fibr-path-space width=0.9}
A point of $E_f$. On the left, the space $A$ with a point $a$. On the right, the space $B$ with the point $f(a)$ and a path $\gamma$ that starts there. The pair $(a, \gamma)$ is a point of $E_f$, and $p$ sends it to the end $\gamma(1)$. A lift of a homotopy in $B$ extends the path $\gamma$ by the track of the homotopy, drawn dashed.
:::

::: proposition prop:fibr-path-fibration (The path fibration) {lean="none: Mathlib has path spaces but no Hurewicz fibrations"}
1. For each map $f \colon A \to B$ the map $p \colon E_f \to B$ is a Hurewicz fibration.
2. For each based space $(X, x_0)$ the end point map $p \colon P X \to X$ is a Hurewicz fibration with the fibre $\Omega X$ over $x_0$, and $P X$ is contractible.
:::

::: proof
1. Let $G \colon Y \times I \to B$ be a homotopy, and let $y \mapsto (a(y), \gamma_y)$ be a lift of $g_0$, so $\gamma_y(1) = G(y, 0)$. Follow $\gamma_y$ by the path $G(y, \cdot)$ on $[0, t]$, at the speed that fits both into $I$:
$$ \delta_{y, t}(s) = \begin{cases} \gamma_y(s (1 + t)) & \text{for } s (1 + t) \le 1 , \\ G(y, \, s (1 + t) - 1) & \text{for } s (1 + t) \ge 1 . \end{cases} $$ {#eq:fibr-path-lift}
The two lines agree where $s (1 + t) = 1$, since $\gamma_y(1) = G(y, 0)$. Each line is continuous in $(y, t, s)$ on a closed set, by fact 1, so $(y, t, s) \mapsto \delta_{y, t}(s)$ is continuous by @thm:tmap-pasting. By fact 2 the map $(y, t) \mapsto \delta_{y, t}$ into $B^I$ is continuous. Put $\tilde{G}(y, t) = (a(y), \delta_{y, t})$. Then $\delta_{y, t}(0) = \gamma_y(0) = f(a(y))$, so $\tilde{G}$ maps into $E_f$. Also $p \tilde{G}(y, t) = \delta_{y, t}(1) = G(y, t)$, and $\delta_{y, 0} = \gamma_y$. So $\tilde{G}$ is a lift of $G$ that starts at the given lift.
2. This is part 1 for $f \colon \{ x_0 \} \to X$. The map $H(\gamma, u) = (s \mapsto \gamma(u s))$ is continuous by facts 1 and 2. It starts at the constant map with the value $c_{x_0}$ and ends at the identity of $P X$, so $P X$ is contractible.
:::

## Replacing a map by a fibration

::: theorem thm:fibr-replacement (Each map is a fibration up to homotopy) {lean="none: Mathlib has no Hurewicz fibrations"}
Let $f \colon A \to B$ be a map. Then $f = p \circ \iota$, where $p \colon E_f \to B$ is a Hurewicz fibration and $\iota \colon A \to E_f$ is a homotopy equivalence. The map $r(a, \gamma) = a$ is a homotopy inverse of $\iota$, with $r \circ \iota = \mathrm{id}_A$.
:::

*Plan of the proof.* The map $p$ is a Hurewicz fibration by @prop:fibr-path-fibration. The equation $f = p \circ \iota$ holds by the definition. For the homotopy equivalence, shrink each path $\gamma$ to its start $f(a)$ along $\gamma$ itself. This shrinking is a homotopy from $\iota \circ r$ to the identity, and it is continuous by the exponential law.

::: proof
The first two claims are in the plan. The map $r$ is continuous, as a restriction of a projection, and $r \iota(a) = a$. Define $H \colon E_f \times I \to E_f$ by
$$ H((a, \gamma), u) = (a, \gamma_u) , \qquad \gamma_u(s) = \gamma(u s) . $$
Then $\gamma_u(0) = \gamma(0) = f(a)$, so $H$ maps into $E_f$. The map $((a, \gamma), u, s) \mapsto \gamma(u s)$ is continuous by fact 1, so $H$ is continuous by fact 2. At $u = 1$, $H$ is the identity, and at $u = 0$ it sends $(a, \gamma)$ to $(a, c_{f(a)}) = \iota r(a, \gamma)$. So $\iota \circ r \simeq \mathrm{id}$, and $\iota$ is a homotopy equivalence with the inverse $r$.
:::

::: definition def:fibr-homotopy-fibre (Homotopy fibre) {lean="none: Mathlib has no homotopy fibre of a map of spaces"}
Let $f \colon A \to B$ be a map and $b_0 \in B$. The **homotopy fibre** of $f$ over $b_0$ is the fibre of $p \colon E_f \to B$ over $b_0$,
$$ F_f = \{ (a, \gamma) \in A \times B^I : \gamma(0) = f(a), \; \gamma(1) = b_0 \} . $$
:::

A point of $F_f$ is a point of $A$ together with a path from its image to $b_0$. For $f \colon \{ x_0 \} \to X$ the homotopy fibre over $x_0$ is $\Omega X$. For the inclusion of $x_0$ into $X$ and another point $b_0$, it is the space of paths from $x_0$ to $b_0$.

By @thm:fibr-replacement and the long exact sequence of $p \colon E_f \to B$, each map $f$ has an exact sequence
$$ \cdots \to \pi_n(F_f) \to \pi_n(A) \xrightarrow{f_*} \pi_n(B) \to \pi_{n-1}(F_f) \to \cdots , $$
where $\pi_n(A) \cong \pi_n(E_f)$ by $\iota_*$ and @prop:hhgp-homotopy-invariance. The base point of $F_f$ is a point $(a_0, c_{b_0})$ with $f(a_0) = b_0$. So the homotopy fibre measures how far $f_*$ is from an isomorphism, for any map $f$.

::: example ex:fibr-loops-circle (The loops of the circle)
Let $X$ be a based space. The sequence of the path fibration $\Omega X \to P X \to X$ has the contractible space $P X$ in the middle. So $\partial \colon \pi_n(X, x_0) \to \pi_{n-1}(\Omega X, c)$ is an isomorphism for $n \ge 2$, where $c$ is the constant loop. For $n = 1$ the sequence says only that $\partial$ is onto. Here we can see more by fact 2: a path in $\Omega X$ is a homotopy of loops that keeps the ends at $x_0$. So the path components of $\Omega X$ are the elements of $\pi_1(X, x_0)$. Section 2.8 compares $\partial$ with the isomorphism $\pi_n(X) \cong \pi_{n-1}(\Omega X)$ of @cor:hhgp-loop-shift.

For $X = S^1$ we can say more: $\Omega S^1$ is homotopy equivalent to the discrete space $\mathbb{Z}$. Let $e(t) = e^{2 \pi i t}$, a covering $\mathbb{R} \to S^1$. The homotopy $G(\gamma, s) = \gamma(s)$ on $\Omega S^1 \times I$ starts at the constant map with the value $1$. By @thm:covr-homotopy-lifting it has a lift $\tilde{G}$ with $\tilde{G}(\gamma, 0) = 0$. For each $\gamma$, $\tilde{G}(\gamma, \cdot)$ is the lift $\hat{\gamma}$ of $\gamma$ that starts at $0$, by the uniqueness of lifted paths. So $\gamma \mapsto \hat{\gamma}$ is continuous by fact 2, and $\deg \gamma = \hat{\gamma}(1)$ is a continuous map $\Omega S^1 \to \mathbb{Z}$. Let $\omega_n(t) = e(n t)$. Then $\deg \omega_n = n$, and
$$ K(\gamma, u)(t) = e\bigl( (1 - u) \, \hat{\gamma}(t) + u \deg(\gamma) \, t \bigr) $$
is a homotopy in $\Omega S^1$ from the identity to $\gamma \mapsto \omega_{\deg \gamma}$, since the path inside $e$ runs from $0$ to $\deg \gamma$ for each $u$. So $\deg$ and $n \mapsto \omega_n$ are inverse homotopy equivalences.
:::

## Fibres and homotopy fibres

Let $p \colon E \to B$ be a map, $b_0 \in B$ and $F = p^{-1}(b_0)$. Each point $e \in F$ gives the point $(e, c_{b_0})$ of the homotopy fibre $F_p$. This defines the inclusion
$$ i \colon F \to F_p , \qquad i(e) = (e, c_{b_0}) . $$

::: proposition prop:fibr-fibre-homotopy-fibre (Fibre and homotopy fibre) {lean="none: Mathlib has no Serre fibrations"}
1. If $p$ is a Hurewicz fibration, then $i \colon F \to F_p$ is a homotopy equivalence.
2. If $p$ is a Serre fibration, then $i_* \colon \pi_n(F, x_0) \to \pi_n(F_p, i(x_0))$ is an isomorphism for each $x_0 \in F$ and each $n \ge 1$, and $i_* \colon \pi_0(F) \to \pi_0(F_p)$ is a bijection.
:::

::: proof
1. This follows Hatcher [@hatcher2002, Proposition 4.65]. The homotopy $G((e, \gamma), t) = \gamma(t)$ on $F_p \times I$ is continuous by fact 1, and $(e, \gamma) \mapsto e$ lifts $g_0$. Let $\tilde{G}$ be a lift of $G$ that starts there, and let $k(e, \gamma) = \tilde{G}((e, \gamma), 1)$. It lies over $\gamma(1) = b_0$, so $k$ is a map $F_p \to F$.

For $e \in F$ the path $t \mapsto \tilde{G}(i(e), t)$ lies over the constant path $c_{b_0}$, so it stays in $F$. It runs from $e$ to $k i(e)$, and it is continuous in $(e, t)$. So $k \circ i \simeq \mathrm{id}_F$.

For the other composite let $\gamma^{[t]}(s) = \gamma(t + s (1 - t))$, the rest of $\gamma$ after the time $t$. Put
$$ H((e, \gamma), t) = \bigl( \tilde{G}((e, \gamma), t), \; \gamma^{[t]} \bigr) . $$
The point $\tilde{G}((e, \gamma), t)$ lies over $\gamma(t) = \gamma^{[t]}(0)$, and $\gamma^{[t]}(1) = b_0$. So $H$ maps into $F_p$, and it is continuous by facts 1 and 2. At $t = 0$ it is the identity. At $t = 1$ it is $(k(e, \gamma), c_{b_0}) = i k(e, \gamma)$. So $i \circ k \simeq \mathrm{id}$.

2. Let $p' \colon E_p \to B$ be the fibration of @thm:fibr-replacement for $f = p$, with the fibre $F_p$ over $b_0$. The map $\iota \colon E \to E_p$ satisfies $p' \circ \iota = p$, and it restricts to $i$ on $F$. So @prop:fibr-les-natural, with $\varphi = \iota$ and $\beta = \mathrm{id}_B$, gives a commutative ladder between the two sequences. Part of it is
$$ \begin{array}{ccccccccc} \pi_{n+1}(E) & \to & \pi_{n+1}(B) & \to & \pi_n(F) & \to & \pi_n(E) & \to & \pi_n(B) \\ \downarrow \iota_* & & \| & & \downarrow i_* & & \downarrow \iota_* & & \| \\ \pi_{n+1}(E_p) & \to & \pi_{n+1}(B) & \to & \pi_n(F_p) & \to & \pi_n(E_p) & \to & \pi_n(B) \end{array} $$
with the base points $x_0$, $b_0$, $i(x_0)$ and $\iota(x_0)$. The maps $\iota_*$ are isomorphisms by @thm:fibr-replacement and @prop:hhgp-homotopy-invariance. For $n \ge 1$ all terms are groups and all maps are homomorphisms. The proof of @prop:exc-five-lemma uses only the laws of a group, and it holds for groups that need not be abelian, with each difference $u - v$ read as $v^{-1} u$. So $i_*$ is an isomorphism for $n \ge 1$.

For $\pi_0$ we lift by hand. *Onto:* let $(e, \gamma) \in F_p$. Lift $\gamma$ to a path $\tilde{\gamma}$ in $E$ with $\tilde{\gamma}(0) = e$. Then $t \mapsto (\tilde{\gamma}(t), \gamma^{[t]})$ is a path in $F_p$ from $(e, \gamma)$ to $i(\tilde{\gamma}(1))$, and $\tilde{\gamma}(1) \in F$. *One to one:* let $t \mapsto (e_t, \gamma_t)$ be a path in $F_p$ from $i(e_0)$ to $i(e_1)$, with $e_0, e_1 \in F$. The map $\Gamma(t, s) = \gamma_t(s)$ on $I \times I$ is continuous by fact 2. Lift it on $I \times 0 \cup \partial I \times I$ by $e_t$ on the bottom, the constant $e_0$ on the left side and the constant $e_1$ on the right side. These lifts fit, since $\gamma_t(0) = p(e_t)$ and $\gamma_0$, $\gamma_1$ are constant. By @prop:fibr-cw-lifting for the CW pair $(I, \partial I)$ there is a lift $\tilde{\Gamma}$ on $I \times I$. Its top edge $t \mapsto \tilde{\Gamma}(t, 1)$ lies over $\gamma_t(1) = b_0$, so it is a path in $F$ from $e_0$ to $e_1$.
:::

In the proof of part 2 we have used that the long exact sequence holds at each base point $x_0 \in F$. So the fibre of a Serre fibration and its homotopy fibre have the same homotopy groups at all base points. For this reason the rest of the volume often passes from a fibration to its homotopy fibre and back.

::: check chk:fibr-replacement
1. Let $f \colon A \to B$ be a homotopy equivalence. Use the exact sequence of $f$ to show that $\pi_n(F_f)$ is trivial for $n \ge 1$, at the base point $(a_0, c_{b_0})$.
2. Let $f$ be the inclusion of the point $1$ into $S^1$. Show that $F_f$ over $1$ is $\Omega S^1$, and find its path components.
3. In the proof of part 1 of @prop:fibr-fibre-homotopy-fibre, why does $\gamma^{[t]}$ end at $b_0$ for each $t$?
:::
