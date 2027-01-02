---
title: Homotopy groups and fibrations
---

Section 1.6 turned bundles over spheres into classes of maps from spheres into groups. To compute such classes we need the higher homotopy groups and the exact sequence of a fibration. This section builds both from the lifting of homotopies, and it ends with the stable range.

## Homotopy groups

Let $I^n$ be the cube $[0, 1]^n$ and $\partial I^n$ its boundary, with $I^0$ a point and $\partial I^0 = \emptyset$.

::: definition def:clsp-homotopy-groups (Homotopy groups) {lean="none: Mathlib has HomotopyGroup, defined by maps of the cube that are constant on the boundary; the chapter uses no Lean form"}
Let $X$ be a space with a point $x_0$, and let $n \geq 0$. The set $\pi_n(X, x_0)$ is the set of the homotopy classes of the maps $f \colon I^n \to X$ with $f(\partial I^n) = x_0$, where the homotopies are through such maps. For $n = 0$ it is the set of the path components of $X$, with the component of $x_0$ as its base point. For $n \geq 1$ the sum $f + g$ is $f(2 s_1, s_2, \dots, s_n)$ for $s_1 \leq \tfrac12$ and $g(2 s_1 - 1, s_2, \dots, s_n)$ for $s_1 \geq \tfrac12$.
:::

A map $h \colon X \to Y$ with $h(x_0) = y_0$ gives $h_*[f] = [h f]$. If two such maps are homotopic through maps that send $x_0$ to $y_0$, they give the same $h_*$. A sequence of maps of pointed sets is *exact* at a place if two sets agree there. These are the image of the incoming map and the set of the elements that the outgoing map sends to the base point.

::: proposition prop:clsp-group-laws (The homotopy groups are groups) {lean="none: Mathlib has the group structure on HomotopyGroup and its commutativity for n at least 2; the chapter uses no Lean form"}
For $n \geq 1$ the sum makes $\pi_n(X, x_0)$ a group, with the constant map as its unit, and each $h_*$ is a homomorphism. For $n = 1$ this is the group of @def:fgrp-fundamental-group. For $n \geq 2$ the group is abelian.
:::

::: proof
The proof of @thm:fgrp-group gives each homotopy as a composite of the paths with a map of the parameters. Use its formulas in the first coordinate, with $s_2, \dots, s_n$ as further parameters. They give the group laws, and the homotopies keep $\partial I^n$ at $x_0$. The map $h_*$ is a homomorphism since $h(f + g) = h f + h g$.

Let $n \geq 2$, and let $f +_2 g$ be the sum in the second coordinate. It also gives the group laws, with the same unit $0$. Both sides of $(f + g) +_2 (h + k) = (f +_2 h) + (g +_2 k)$ are the same map, which is $f, g, h, k$ on the four quarters of the square of the first two coordinates. With $f \simeq f +_2 0$ and $g \simeq 0 +_2 g$ this gives $f + g \simeq (f + 0) +_2 (0 + g) \simeq f +_2 g$. With $f \simeq 0 +_2 f$ and $g \simeq g +_2 0$ it gives $f + g \simeq (0 + g) +_2 (f + 0) \simeq g +_2 f \simeq g + f$.
:::

## Fibrations and the exact sequence

::: definition def:clsp-fibration (Fibration) {lean="none: Mathlib has homotopy lifting for IsCoveringMap; the chapter uses no Lean form of fibrations"}
Let $p \colon E \to B$ be a map, $Z$ a space and $A \subseteq Z$. The map $p$ has the *homotopy lifting property* for the pair $(Z, A)$ if the following holds. For each map $G \colon Z \times I \to B$ and each map $\tilde{G}$ on $Z \times \{ 0 \} \cup A \times I$ with $p \tilde{G} = G$ there, $\tilde{G}$ extends to a map on $Z \times I$ with $p \tilde{G} = G$. For $A = \emptyset$ we say for $Z$. A *Hurewicz fibration* has this property for each space $Z$. A *Serre fibration* has it for each cube $I^m$, $m \geq 0$.
:::

A *fibre bundle* with fibre $F$ is a map $p \colon E \to B$ such that each point of $B$ has an open neighbourhood $U$ and a homeomorphism $p^{-1}(U) \to U \times F$ over $U$. A vector bundle is an example, and so is a covering map with a discrete fibre.

::: lemma lem:clsp-lifting-cubes (Lifting over cubes) {lean="none: Mathlib has homotopy lifting for IsCoveringMap, but not this lemma"}

1. There is a homeomorphism $\varphi$ of $I^m \times I$ onto itself with $\varphi(I^m \times \{ 0 \}) = I^m \times \{ 0 \} \cup \partial I^m \times I$.
2. If $p$ has the homotopy lifting property for $Z \times I^m$, then it has it for the pair $(Z \times I^m, Z \times \partial I^m)$. So a Serre fibration has it for $(I^m, \partial I^m)$, and a Hurewicz fibration for $(Z \times I, Z \times \partial I)$.
3. Each fibre bundle is a Serre fibration.
:::

::: proof
*Part 1.* For $m = 0$ take $\varphi = \mathrm{id}$. Let $m \geq 1$, let $Q = I^m \times I$, and let $c$ be its centre. A point $y$ of $\partial Q$ with $y - c = (a, b)$ and $a \neq 0$ is $c + (\omega, \tau) / (2 \max(1, |\tau|))$, with $\omega = a / \lVert a \rVert_\infty$ and $\tau = b / \lVert a \rVert_\infty$. The two points with $a = 0$ are the poles, and $\tau \to \pm \infty$ near them. Let $h$ change $\tau$ to $\tau + 2$ and fix the poles. Then $h$ is a continuous bijection of the compact Hausdorff space $\partial Q$. With the lower pole, the bottom face is the set $\tau \leq -1$, and $I^m \times \{ 0 \} \cup \partial I^m \times I$ is the set $\tau \leq 1$. Put $\varphi(c + \lambda (y - c)) = c + \lambda (h(y) - c)$ for $y \in \partial Q$ and $\lambda \in I$. The map $(y, \lambda) \mapsto c + \lambda (y - c)$ from $\partial Q \times I$ onto $Q$ is closed, so it is a quotient map, and $\varphi$ is continuous by @thm:spq-quotient-universal. It is a bijection of the compact Hausdorff space $Q$, so it is a homeomorphism.

*Part 2.* Let $G$ be a map on $Z \times Q$, with a lift $\tilde{G}$ given on $Z \times \varphi(I^m \times \{ 0 \})$. The map $G (\mathrm{id} \times \varphi)$ has the lift $\tilde{G} (\mathrm{id} \times \varphi)$ on $Z \times I^m \times \{ 0 \}$. Extend it to a lift $H$ on $Z \times Q$. Then $H (\mathrm{id} \times \varphi^{-1})$ is the lift that we need.

*Part 3.* Let $G \colon I^m \times I \to B$ be a map with a lift at time $0$. The space $I^m \times I$ is a compact metric space. So there is an $N$ such that $G$ maps each cube of side $1/N$ of the grid into an open set $U$ over which $E$ is a product $U \times F$. We lift over $I^m \times [j/N, (j+1)/N]$ by induction on $j$. For fixed $j$ we lift over $C \times [j/N, (j+1)/N]$ for the faces $C$ of the grid in $I^m$, by induction on their dimension $d$. The lift is already given on $C \times \{ j/N \} \cup \partial C \times [j/N, (j+1)/N]$. Over $U \times F$ a lift is a pair $(G, g)$. By part 1 with $m = d$, after an affine change of coordinates, the map $r = \varphi \circ \mathrm{pr} \circ \varphi^{-1}$ is a retraction onto this set, where $\mathrm{pr}(x, t) = (x, 0)$. So $(G, g \circ r)$ extends the lift. Two faces of dimension $d$ meet in faces of smaller dimension, so the lifts agree there.
:::

@fig:clsp-lifting shows the order of these steps.

::: figure fig:clsp-lifting {fig=g11-clsp-lifting width=0.97}
Lifting over a square $I^1 \times I$. The grid has small squares that each map into a set where the bundle is a product. The lift is built strip by strip in time. In each strip it is built first over the vertices of the grid and then over the edges, each time from the parts already done.
:::

Let $p \colon E \to B$ be a Serre fibration, $b_0 \in B$, $F = p^{-1}(b_0)$ and $e_0 \in F$. In $I^n$ let $T = I^{n-1} \times \{ 1 \}$ be the top face and $J = I^{n-1} \times \{ 0 \} \cup \partial I^{n-1} \times I$ the other faces. For $[f] \in \pi_n(B, b_0)$ with $n \geq 1$, part 2 of @lem:clsp-lifting-cubes gives a lift $\tilde{f} \colon I^n \to E$ of $f$ with $\tilde{f}(J) = e_0$. It maps $T$ into $F$ and $\partial T$ to $e_0$. Put $\partial [f] = [\tilde{f}|_T] \in \pi_{n-1}(F, e_0)$.

::: theorem thm:clsp-homotopy-sequence (The exact sequence of a fibration) {lean="none: Mathlib has HomotopyGroup; the chapter uses no Lean form of this sequence"}
The map $\partial$ is well defined, and it is a homomorphism for $n \geq 2$. With the inclusion $i \colon F \to E$ the sequence
$$ \cdots \to \pi_n(F) \xrightarrow{i_*} \pi_n(E) \xrightarrow{p_*} \pi_n(B) \xrightarrow{\partial} \pi_{n-1}(F) \to \cdots \to \pi_0(F) \xrightarrow{i_*} \pi_0(E) \xrightarrow{p_*} \pi_0(B) $$
is exact at each place from $\pi_0(E)$ on to the left. If $B$ is path connected, then $i_* \colon \pi_0(F) \to \pi_0(E)$ is onto.
:::

::: proof
*Well defined.* Let $f_u$ be a homotopy of maps of $(I^n, \partial I^n)$ to $(B, b_0)$, and let $\tilde{f}_0, \tilde{f}_1$ be two lifts as above. Take $s_n$ as the time and $(s_1, \dots, s_{n-1}, u)$ as the point of a cube. The lift is then given at time $0$ and on the boundary of this cube, by $e_0$ and by $\tilde{f}_0, \tilde{f}_1$. Part 2 of @lem:clsp-lifting-cubes extends it. At time $1$ it is a homotopy in $F$ from $\tilde{f}_0|_T$ to $\tilde{f}_1|_T$. For $n \geq 2$ the first coordinate is not the time, so $\tilde{f} + \tilde{g}$ is a lift of $f + g$.

*At $\pi_n(E)$.* The map $p i$ is constant. Conversely, let $g$ represent an element of $\pi_n(E)$, and let $G$ be a homotopy from $p g$ to $b_0$ that keeps $\partial I^n$ at $b_0$. Lift $G$ with the lift $g$ at time $0$ and $e_0$ on $\partial I^n \times I$. At time $1$ the lift lies in $F$, and it is homotopic to $g$. For $n = 0$ lift a path from $p(g)$ to $b_0$.

*At $\pi_n(B)$, $n \geq 1$.* If $f = p g$, then $g$ is a lift with $g(J) = e_0$, so $\partial [f] = [g|_T] = 0$. Conversely, let $H$ be a homotopy in $F$ from $\tilde{f}|_T$ to $e_0$ that keeps $\partial T$ at $e_0$. Put $\tilde{f}$ on $I^{n-1} \times [0, \tfrac12]$ and $H$ on $I^{n-1} \times [\tfrac12, 1]$, each in its own time. This map sends $\partial I^n$ to $e_0$, and its image under $p$ is $f$ followed by the constant $b_0$, which is homotopic to $f$.

*At $\pi_{n-1}(F)$, $n \geq 1$.* The lift $\tilde{f}$ itself is a homotopy in $E$ from $e_0$ to $\tilde{f}|_T$ that keeps $\partial T$ at $e_0$, so $i_* \partial = 0$. Conversely, let $H \colon I^n \to E$ be such a homotopy from $e_0$ to a map $g$ into $F$. Then $p H$ represents an element of $\pi_n(B)$, and $H$ is a lift of it with $H(J) = e_0$, so $\partial [p H] = [g]$.

If $B$ is path connected and $e \in E$, a lift of a path from $p(e)$ to $b_0$ joins $e$ to a point of $F$.
:::

At the end the sets need not be groups. Exactness at $\pi_0(E)$ says that a path component of $E$ lies over the component of $b_0$ exactly when it meets $F$. Exactness at $\pi_0(F)$ says that $\partial \colon \pi_1(B) \to \pi_0(F)$ hits exactly the components of $F$ that lie in the component of $e_0$ in $E$.

Let $Y^I$ be the space of the paths in $Y$, with the compact-open topology of @def:fsp-compact-open. By @thm:fsp-exponential-law, since $I$ is compact Hausdorff, a map $Z \to Y^I$ is continuous exactly when the map $(z, t) \mapsto w_z(t)$ on $Z \times I$ is continuous.

::: proposition prop:clsp-path-fibration (Each map is a fibration up to homotopy) {lean="none: Mathlib has ContinuousMap.compactOpen and Path, but not this statement"}
Let $f \colon X \to Y$ be a map, let $P_f = \{ (x, w) \in X \times Y^I : w(0) = f(x) \}$, and let $p(x, w) = w(1)$.

1. The map $p \colon P_f \to Y$ is a Hurewicz fibration.
2. Let $j(x) = (x, c_{f(x)})$, with $c_y$ the constant path, and let $r(x, w) = x$. Then $r j = \mathrm{id}$, $p j = f$, and $j r \simeq \mathrm{id}$ by a homotopy that fixes each point $(x, c_{f(x)})$.
3. The fibre over $y_0$ is the *homotopy fibre* $F_f = \{ (x, w) : w(0) = f(x), \ w(1) = y_0 \}$. For a point $X$ with $f(X) = y_0$ the space $P_f$ is the space $PY$ of the paths from $y_0$. It is contractible, and the fibre is the space $\Omega Y$ of the loops at $y_0$.
:::

::: proof
*Part 1.* Let $G \colon Z \times I \to Y$ be a map and $z \mapsto (x(z), w_z)$ a lift of $G_0$. Let $\tilde{G}(z, s) = (x(z), w_{z, s})$, where $w_{z, s}(t) = w_z((1 + s) t)$ for $(1 + s) t \leq 1$ and $w_{z, s}(t) = G(z, (1 + s) t - 1)$ for $(1 + s) t \geq 1$. The two formulas agree where $(1 + s) t = 1$, since $w_z(1) = G(z, 0)$. They are continuous in $(z, s, t)$, so $\tilde{G}$ is continuous. Also $w_{z, 0} = w_z$ and $w_{z, s}(1) = G(z, s)$.

*Part 2.* The homotopy $((x, w), u) \mapsto (x, w_u)$ with $w_u(t) = w(u t)$ joins $j r$ to the identity, and it fixes each $(x, c_{f(x)})$. *Part 3* follows from part 2.
:::

For $A \subseteq X$ with $x_0 \in A$, let $i \colon A \to X$ be the inclusion, and give its homotopy fibre $F_i$ over $x_0$ the point $(x_0, c_{x_0})$.

::: definition def:clsp-relative-groups (Relative homotopy groups) {lean="none: Mathlib has HomotopyGroup; the chapter uses no Lean form of the relative groups"}
For $n \geq 1$ let $\pi_n(X, A, x_0) = \pi_{n-1}(F_i, (x_0, c_{x_0}))$.
:::

By @prop:clsp-group-laws it is a group for $n \geq 2$ and abelian for $n \geq 3$. By @thm:fsp-exponential-law an element is the class of a map $g \colon I^n \to X$ with $g(I^{n-1} \times \{ 0 \}) \subseteq A$ and $g(J') = x_0$, where $J'$ is the union of the other faces. The homotopies are through such maps.

::: corollary cor:clsp-pair-sequence (The exact sequence of a pair) {lean="none: Mathlib has HomotopyGroup; the chapter uses no Lean form of this sequence"}
The sequence
$$ \cdots \to \pi_n(A) \xrightarrow{i_*} \pi_n(X) \to \pi_n(X, A) \to \pi_{n-1}(A) \to \cdots \to \pi_0(A) \xrightarrow{i_*} \pi_0(X) $$
is exact at each place but the last. Here $\pi_n(X) \to \pi_n(X, A)$ views a map of $(I^n, \partial I^n)$ as a map of this new kind, and $\pi_n(X, A) \to \pi_{n-1}(A)$ restricts $g$ to the face $s_n = 0$.
:::

::: proof
Apply @thm:clsp-homotopy-sequence to the Hurewicz fibration $p \colon P_i \to X$ of @prop:clsp-path-fibration, with the fibre $F_i$. By part 2 of that proposition, $j_*$ and $r_*$ are inverse bijections between $\pi_n(A)$ and $\pi_n(P_i)$, since the homotopy fixes the base point. Since $p j = i$, the map $p_*$ becomes $i_*$. The inclusion of $F_i$ followed by $r$ sends $(a, w)$ to $a = w(0)$, which is the restriction to the face $s_n = 0$. For $f$ in $\pi_n(X)$ the lift $\tilde{f}(s', u) = (x_0, t \mapsto f(s', u t))$ is $(x_0, c_{x_0})$ on $J$. So $\partial [f]$ is the class of $s' \mapsto (x_0, t \mapsto f(s', t))$, which is $f$ itself as a map of the new kind.
:::

::: lemma lem:clsp-fibre-disc (Fibrations over homotopic maps) {lean="none: Mathlib has ContinuousMap.Homotopic, but not this lemma"}
Let $p \colon E \to B$ be a Hurewicz fibration.

1. If $f_0 \simeq f_1 \colon Z \to B$, then $f_0^* E$ and $f_1^* E$ are fibre homotopy equivalent: there are maps over $Z$ both ways whose composites are homotopic to the identities through maps over $Z$.
2. If $B$ is contractible and $F = p^{-1}(b_0)$, then $E$ is fibre homotopy equivalent to $B \times F$.
3. Let $A \subseteq U \subseteq B$, and let $D \colon U \times I \to U$ be a homotopy with $D_0 = \mathrm{id}$, $D_1(U) \subseteq A$ and $D_t(A) \subseteq A$ for all $t$. Then the inclusion $p^{-1}(A) \to p^{-1}(U)$ is a homotopy equivalence.
:::

::: proof
*Part 1.* Lifting $f \circ G$ in $E$ shows that a pullback of $p$ is a Hurewicz fibration. So let $p \colon E \to Z \times I$ be one, with $q = \mathrm{pr}_Z \circ p$ and $E_s = p^{-1}(Z \times \{ s \})$. Lift $(e, t) \mapsto (q(e), t)$ on $E_0 \times I$, starting with the inclusion, to $\Lambda$, and put $L = \Lambda_1 \colon E_0 \to E_1$. Lift $(e, t) \mapsto (q(e), 1 - t)$ on $E_1 \times I$ to $\Lambda'$, and put $M = \Lambda'_1$. Now lift $K(e, u, t) = (q(e), (1 - u)(1 - |2t - 1|))$ on $E_0 \times I \times I$, with the time $t$. At $t = 0$ and $u = 1$ the lift is $e$. At $u = 0$ it is $\Lambda(e, 2t)$ and then $\Lambda'(L(e), 2t - 1)$. Part 2 of @lem:clsp-lifting-cubes gives the lift, and at $t = 1$ it is a homotopy over $Z$ from $M L$ to the identity. In the same way $L M \simeq \mathrm{id}$ over $Z$.

*Part 2.* Apply part 1 to the identity of $B$ and the constant map $b_0$, whose pullbacks are $E$ and $B \times F$.

*Part 3.* The map $p^{-1}(U) \to U$ is a Hurewicz fibration. Lift $D \circ (p \times \mathrm{id})$ to $\tilde{D}$ on $p^{-1}(U) \times I$ with $\tilde{D}_0 = \mathrm{id}$. Then $\tilde{D}_1$ maps into $p^{-1}(A)$, and $\tilde{D}$ is a homotopy from the identity to $\tilde{D}_1$. Since $D_t(A) \subseteq A$, the maps $\tilde{D}_t$ keep $p^{-1}(A)$ in itself. So $\tilde{D}_1$ is a homotopy inverse of the inclusion.
:::

## The stable range

We use $\pi_i(S^m) = 0$ for $1 \leq i < m$. A map of $(I^i, \partial I^i)$ to $(S^m, x_0)$ is a map of the quotient $I^i / \partial I^i \cong S^i$ that sends the point $\partial I^i$ to $x_0$. Give $S^i$ and $S^m$ the cells of a point and one more cell. By @thm:cell-approximation, a map that sends the point to the point is homotopic, by a homotopy that fixes the point, to a cellular map. A cellular map sends $S^i$ into the $i$-skeleton of $S^m$, which is a point. Let $G(k)$ be $\mathrm{O}(k)$ or $\mathrm{U}(k)$, embedded in $G(k + 1)$ by $A \mapsto A \oplus 1$.

::: proposition prop:clsp-stable-groups (Stable homotopy of the classical groups) {lean="none: Mathlib has Matrix.unitaryGroup and HomotopyGroup, but not this statement"}
Let $i \geq 1$. The map $\pi_i(\mathrm{O}(k)) \to \pi_i(\mathrm{O}(k + 1))$ is an isomorphism for $i < k - 1$ and onto for $i = k - 1$. The map $\pi_i(\mathrm{U}(k)) \to \pi_i(\mathrm{U}(k + 1))$ is an isomorphism for $i < 2k$ and onto for $i = 2k$.
:::

::: proof
Let $S$ be the unit sphere of $\mathbb{F}^{k+1}$, and let $q(A) = A \mathbf{e}_{k+1}$. For $w \in S$ choose $A_w \in G(k + 1)$ with $A_w \mathbf{e}_{k+1} = w$. On $U_w = \{ v \in S : \operatorname{Re} \langle w, v \rangle > 0 \}$ the map $\sigma(v) = T(w, v) A_w$ of Section 1.6 satisfies $q \sigma(v) = v$. A matrix that fixes $\mathbf{e}_{k+1}$ is $B \oplus 1$ with $B \in G(k)$. So $A \mapsto (q(A), \sigma(q(A))^{-1} A)$ is a homeomorphism from $q^{-1}(U_w)$ onto $U_w \times G(k)$, with the inverse $(v, B) \mapsto \sigma(v) B$. So $q$ is a fibre bundle with the fibre $G(k)$ over $\mathbf{e}_{k+1}$. By @lem:clsp-lifting-cubes and @thm:clsp-homotopy-sequence the sequence
$$ \pi_{i+1}(S) \to \pi_i(G(k)) \to \pi_i(G(k + 1)) \to \pi_i(S) $$
is exact, and it consists of groups. The sphere $S$ is $S^k$ or $S^{2k+1}$. The middle map is onto if $\pi_i(S) = 0$, and injective if $\pi_{i+1}(S) = 0$.
:::

For $i = 0$, $\mathrm{U}(k)$ is path connected and $\mathrm{O}(k)$ has the two components $\det = \pm 1$, by @lem:clsp-groups. Since $I^i$ is path connected, $\pi_i(\mathrm{O}(k), I) = \pi_i(SO(k), I)$ for $i \geq 1$.

::: example ex:clsp-s3-bundles (Bundles over the sphere $S^3$)
By @thm:clsp-clutching they are classes of maps $S^2 \to \mathrm{U}(k)$ or $S^2 \to SO(k)$. The remark after @lem:clsp-groups, with $S^2$ in place of $S^1$, makes these the elements of $\pi_2$. A covering is a fibre bundle with a discrete fibre. So @thm:clsp-homotopy-sequence for $\mathbb{R} \to S^1$ gives $\pi_2(\mathrm{U}(1)) = \pi_2(SO(2)) = 0$, and for the covering $S^3 \to SO(3)$ of @prop:covr-so3 it gives $\pi_2(SO(3)) \cong \pi_2(S^3) = 0$. By @prop:clsp-stable-groups, $\pi_2(\mathrm{U}(k)) = 0$ and $\pi_2(SO(k)) = 0$ for all $k$. So each complex bundle and each oriented real bundle over $S^3$ is trivial.
:::

::: proposition prop:clsp-stable-range (Bundles in the stable range) {lean="none: Mathlib has Topology.CWComplex and VectorBundle, but not this statement"}
Let $X$ be a CW complex of dimension $d$, and let $E$ and $E'$ have rank $k$ over $X$.

1. If $d < k$ for real bundles, or $d < 2k$ for complex ones, then $E \cong E_1 \oplus \varepsilon^1$ for a bundle $E_1$.
2. If $d < k$ for real bundles, or $d \leq 2k$ for complex ones, then $E \oplus \varepsilon^1 \cong E' \oplus \varepsilon^1$ gives $E \cong E'$.
:::

::: proof
*Plan.* We build a section of unit vectors cell by cell. The obstruction on each cell is a map of a sphere into a larger sphere.

*Extension over a cell.* Let $C$ be $D^n$ or $D^n \times I$, a compact convex set with centre $c$. Let $G$ be a bundle of rank $r$ over $C$ with a metric. It has an orthonormal frame by @cor:clsp-homotopy-equivalence and Gram and Schmidt. So a section $s$ of unit vectors on $\partial C$ is a map from $\partial C$ to the unit sphere $S$ of $\mathbb{F}^r$. Its domain is a sphere of dimension $n - 1$ or $n$. If this is less than $\dim S$, then @cor:cell-spheres-homotopy gives a homotopy $H$ from $s$ to a constant. Then $c + \lambda (y - c) \mapsto H(y, 1 - \lambda)$ extends $s$ to $C$, and it is continuous as in the proof of @lem:clsp-lifting-cubes. For $C = D^0$ take any unit vector.

*Part 1.* Choose a metric on $E$ (@prop:clsp-metric). Build a section $s$ of unit vectors over the skeleta $X^n$, $n \leq d$, through the characteristic maps $\Phi_\alpha \colon D^n \to X$. Here $\dim S - (n - 1)$ is $k - n > 0$ or $2k - n > 0$. The section on $X^n$ is continuous by part 3 of @lem:cw-topology. The map $(x, t) \mapsto t s(x)$ is an isomorphism from $\varepsilon^1$ onto its image. As in the proof of @prop:clsp-complement this image is a subbundle. Then part 3 of @prop:clsp-metric gives $E \cong \varepsilon^1 \oplus E_1$.

*Part 2.* Let $u \colon E \oplus \varepsilon^1 \to E' \oplus \varepsilon^1$ be an isomorphism, and give $E' \oplus \varepsilon^1$ the sum of a metric on $E'$ and the standard one. The sections $s_1 = (0, 1)$ and $s_0 = u(0, 1) / |u(0, 1)|$ give a section over $X \times \{ 0, 1 \}$ of the pullback to $X \times I$. Extend it over the sets $\Phi_\alpha(D^n) \times I$, with $C = D^n \times I$. Here $\dim S - n$ is $k - n > 0$ or $2k + 1 - n > 0$. By @thm:fsp-exponential-law and part 3 of @lem:cw-topology, a map on $X \times I$ is continuous if it is continuous on each $D^n \times I$. As in part 1 the orthogonal complement $s^\perp$ is a bundle over $X \times I$. The space $X$ is paracompact Hausdorff by @prop:clsp-cw-paracompact, so part 2 of @thm:clsp-homotopy gives $s_0^\perp \cong s_1^\perp = E'$. The bundle $u^{-1}(s_0^\perp)$ meets $0 \oplus \varepsilon^1 = u^{-1}(\operatorname{span} s_0)$ only in $0$. So the projection to $E$ is injective on each of its fibres, and it is an isomorphism onto $E$ by @lem:vbd-fibrewise-iso. Thus $E \cong s_0^\perp \cong E'$.
:::

::: check chk:clsp-homotopy-groups

1. For the covering $\mathbb{R} \to S^1$ with the fibre $\mathbb{Z}$ over $1$, which elements of $\pi_0(\mathbb{Z})$ does $\partial \colon \pi_1(S^1) \to \pi_0(\mathbb{Z})$ hit?
2. In the proof of @prop:clsp-stable-groups, where does $\operatorname{Re} \langle w, v \rangle > 0$ come in?
3. Why does part 2 of @prop:clsp-stable-range allow $d = 2k$ for complex bundles, while part 1 does not?
:::
