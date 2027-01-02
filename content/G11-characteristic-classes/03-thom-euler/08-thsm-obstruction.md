---
title: When a section exists
---

Part 5 of @prop:thsm-euler says that a section without zeros forces $e(E) = 0$. This section proves the converse when the dimension of the base is at most the rank. The proof is the first case of *obstruction theory*. We build a section one skeleton at a time, and the Euler class measures what stops the last step.

In this section $X$ is a CW complex of dimension at most $n$, with the skeleta $X^m$, and $E$ is an oriented bundle of rank $n \geq 2$ over $X$. The space $X$ is a base, since it is a CW complex, and it is paracompact and Hausdorff by @prop:clsp-cw-paracompact. So $E$ has a metric by @prop:clsp-metric, and it has a Thom class $u_E$ by @thm:thsm-thom. We write $Q = X^{n-1}$ and $R = X^{n-2}$. A *unit section* over a set is a section with $|s(x)| = 1$ at each point.

::: theorem thm:thsm-obstruction (Sections without zeros) {lean="none: Mathlib has no CW complexes with singular cohomology and no Euler class"}
Let $X$ be a CW complex of dimension at most $n$, and let $E$ be an oriented bundle of rank $n \geq 2$ over $X$. Then $E$ has a section without zeros exactly if $e(E) = 0$.
:::

Over a base of larger dimension, the theorem applies to the restriction of $E$ to $X^n$. So $e(E) = 0$ still gives a section without zeros over $X^n$. Whether it extends over the cells of higher dimension depends on further obstructions. They lie in groups made from the homotopy groups $\pi_i(S^{n-1})$ with $i \geq n$, and the volume G10 on homotopy theory treats them.

## Sections over cells

For each cell $\alpha$ of dimension $m$, let $\Phi_\alpha \colon D^m \to X$ be its characteristic map, and let $\tilde\Phi_\alpha \colon \Phi_\alpha^* E \to E$ be the map of the pullback. A point of $\Phi_\alpha^* E$ over $x \in D^m$ is a pair $(x, v)$ with $v \in E_{\Phi_\alpha(x)}$, and $\tilde\Phi_\alpha(x, v) = v$. The disc is compact and contractible, so part 2 of @cor:clsp-homotopy-equivalence gives a trivialization $h_\alpha \colon \Phi_\alpha^* E \to D^m \times \mathbb{R}^n$. As in step 1 of the proof of @thm:thsm-thom, we can make $h_\alpha$ preserve the orientations. Then we apply the Gram-Schmidt process to the sections $x \mapsto h_\alpha^{-1}(x, \mathbf{e}_i)$, with the metric from $E$. The change of frame has a triangular matrix with a positive diagonal, so the orientations stay. So we fix, for each cell, an oriented trivialization $h_\alpha$ that maps each fibre isometrically onto $\mathbb{R}^n$.

Let $s$ be a section of $E$ over a set that contains $\Phi_\alpha(S^{m-1})$. Its *coordinate map* on the boundary of $\alpha$ is
$$ f_\alpha \colon S^{m-1} \to \mathbb{R}^n , \qquad f_\alpha(x) = \mathrm{pr}_2 \, h_\alpha \big( x, s(\Phi_\alpha(x)) \big) . $$ {#eq:thsm-coordinate}
If $s$ has no zeros, then $f_\alpha$ has values in $\mathbb{R}^n \setminus 0$. If $s$ is a unit section, then $f_\alpha$ has values in $S^{n-1}$.

::: lemma lem:thsm-cells (Extension over cells) {lean="none: Mathlib has CW complexes but no sections of vector bundles over them"}
Let $A \subseteq X$ be a subcomplex that contains $X^{m-1}$, let $Y = A \cup X^m$, and let $s$ be a section of $E$ over $A$. For each cell $\alpha$ of $Y$ that is not in $A$, let $g_\alpha \colon D^m \to \mathbb{R}^n$ be a map with $g_\alpha = f_\alpha$ on $S^{m-1}$. Then there is exactly one section $s'$ of $E$ over $Y$ with $s' = s$ on $A$ and
$$ \mathrm{pr}_2 \, h_\alpha \big( x, s'(\Phi_\alpha(x)) \big) = g_\alpha(x) \quad \text{for all such } \alpha \text{ and all } x \in D^m . $$
If $s$ and all maps $g_\alpha$ have no zeros, then $s'$ has no zeros. If $s$ is a unit section and all $g_\alpha$ have values in $S^{n-1}$, then $s'$ is a unit section.
:::

::: proof
The cells of $Y$ that are not in $A$ have dimension $m$, and their boundaries lie in $X^{m-1} \subseteq A$. By part 2 of @lem:cw-topology, each point of $Y \setminus A$ lies in exactly one open cell $\Phi_\alpha(\operatorname{int} D^m)$, and $\Phi_\alpha$ is injective on $\operatorname{int} D^m$. So the formula $s'(\Phi_\alpha(x)) = \tilde\Phi_\alpha h_\alpha^{-1}(x, g_\alpha(x))$ for $x \in \operatorname{int} D^m$, together with $s' = s$ on $A$, defines $s'$ on $Y$ in exactly one way. For $x \in S^{m-1}$ the same formula gives $s(\Phi_\alpha(x))$, since $g_\alpha = f_\alpha$ there. So $s' \Phi_\alpha = \tilde\Phi_\alpha h_\alpha^{-1} (\mathrm{id}, g_\alpha)$ on all of $D^m$, and this map is continuous. For a cell $\beta$ of $A$ the map $s' \Phi_\beta = s \Phi_\beta$ is continuous. The subcomplex $Y$ is a CW complex with these cells, so $s'$ is continuous by part 3 of @lem:cw-topology. The last two claims hold because $\tilde\Phi_\alpha h_\alpha^{-1}$ is a linear isometry on each fibre.
:::

The lemma gives two constructions at once.

*Sections over $Q$.* Let $1 \leq m \leq n - 1$, and let $s$ be a unit section over $X^{m-1}$. For an $m$-cell $\alpha$, the map $f_\alpha \colon S^{m-1} \to S^{n-1}$ is homotopic to a constant map $c$ by @cor:cell-spheres-homotopy, since $m - 1 < n - 1$. Let $H$ be such a homotopy, with $H(x, 0) = f_\alpha(x)$ and $H(x, 1) = c$. Then $g_\alpha(x) = H(x / |x|, 2 - 2|x|)$ for $|x| \geq \tfrac12$, and $g_\alpha(x) = c$ for $|x| \leq \tfrac12$, extends $f_\alpha$ over $D^m$. So $s$ extends to a unit section over $X^m$. Over $X^0$ we take $g_\alpha = \mathbf{e}_1$ for each point. Induction over $m$ gives a unit section over $Q$. This step does not use the orientation of $E$.

*Extensions with zeros.* Each unit section $s$ over $Q$ extends to a section $\bar{s}$ over $X$, with possible zeros. On an $n$-cell $\alpha$ take the cone $g_\alpha(x) = |x| \, f_\alpha(x / |x|)$ for $x \neq 0$ and $g_\alpha(0) = 0$.

## The obstruction class

Let $s$ be a unit section over $Q$, and let $\bar{s}$ be a section over $X$ that extends $s$. It maps $Q$ into $E_0$, so it is a map of pairs $(X, Q) \to (E, E_0)$. The *obstruction class* of $s$ is
$$ o(s) = \bar{s}^* u_E \in H^n(X, Q) . $$ {#eq:thsm-obstruction}
It does not depend on $\bar{s}$. For two extensions $\bar{s}$ and $\bar{s}_1$, the maps $(1 - t) \bar{s} + t \bar{s}_1$ with $t \in I$ are equal to $s$ on $Q$. So they form a homotopy of maps of pairs, and they pull $u_E$ back to one class.

Write $j$ for both maps of pairs $(X, \emptyset) \to (X, Q)$ and $(E, \emptyset) \to (E, E_0)$. The maps $t \bar{s}$ with $t \in I$ form a homotopy from the zero section $s_0$ to $\bar{s}$, as maps $X \to E$. So @def:thsm-euler gives
$$ j^* o(s) = \bar{s}^* j^* u_E = s_0^* j^* u_E = e(E) . $$ {#eq:thsm-obstruction-euler}
The class $o(s)$ depends on $s$, but its image in $H^n(X)$ is always the Euler class. The next two lemmas compute $o(s)$ cell by cell.

Let $\iota_n \in H_n(D^n, S^{n-1})$ be the generator of @lem:cell-skeleta, and let $[S^{n-1}] = \partial \iota_n \in H_{n-1}(S^{n-1})$. It is a generator, since $D^n$ is contractible and $n \geq 2$. We take degrees of maps $S^{n-1} \to S^{n-1}$ as in @def:cell-degree. Let $I \colon (D^n, S^{n-1}) \to (\mathbb{R}^n, \mathbb{R}^n \setminus 0)$ be the inclusion, and let $r(v) = v / |v|$ on $\mathbb{R}^n \setminus 0$.

::: lemma lem:thsm-local-degree (Classes from degrees) {lean="none: Mathlib has no relative singular homology"}
Let $n \geq 2$, let $(V, A)$ be a pair of spaces, let $F \colon (V, A) \to (\mathbb{R}^n, \mathbb{R}^n \setminus 0)$ be a map of pairs, and let $w \in H_n(V, A)$. Let $m$ be the integer with $(r F|_A)_* (\partial w) = m \, [S^{n-1}]$. Then $F_* w = m \, I_* \iota_n$, and
$$ \langle F^* a_n, w \rangle = \epsilon_n \, m , \qquad \epsilon_n = \langle a_n, I_* \iota_n \rangle \in \{ 1, -1 \} . $$ {#eq:thsm-local-degree}
:::

::: proof
The space $\mathbb{R}^n$ is contractible and $n \geq 2$, so the boundary map $\partial'$ of the pair $(\mathbb{R}^n, \mathbb{R}^n \setminus 0)$ is injective in degree $n$. Let $i \colon S^{n-1} \to \mathbb{R}^n \setminus 0$ be the inclusion. The maps $(1 - t) v + t v / |v|$ form a homotopy from the identity of $\mathbb{R}^n \setminus 0$ to $i r$. So
$$ \partial' F_* w = (F|_A)_* \partial w = i_* (r F|_A)_* \partial w = m \, i_* \partial \iota_n = m \, \partial' I_* \iota_n , $$
and $F_* w = m \, I_* \iota_n$. Both $D^n$ and $\mathbb{R}^n$ are contractible, so the boundary maps of the two pairs are isomorphisms in degree $n$. The map $i_*$ is an isomorphism, since $i$ is a homotopy equivalence. So $I_* \iota_n$ generates $H_n(\mathbb{R}^n, \mathbb{R}^n \setminus 0) \cong \mathbb{Z}$. The class $g_n$ of @lem:thsm-standard generates this group too, since $\langle a_n, g_n \rangle = 1$. So $I_* \iota_n = \pm g_n$ and $\epsilon_n = \pm 1$.
:::

::: lemma lem:thsm-obstruction-cells (The obstruction class on cells) {lean="none: Mathlib has no CW complexes with singular cohomology and no Thom class"}
Let $s$ be a unit section over $Q$. For each $n$-cell $\alpha$ let $e_\alpha = \Phi_{\alpha *} \iota_n \in H_n(X, Q)$. Then
$$ \langle o(s), e_\alpha \rangle = \epsilon_n \deg f_\alpha . $$ {#eq:thsm-obstruction-cells}
A class $y \in H^n(X, Q)$ is $0$ exactly if $\langle y, e_\alpha \rangle = 0$ for every $n$-cell $\alpha$. So $o(s) = 0$ exactly if every map $f_\alpha \colon S^{n-1} \to S^{n-1}$ has the degree $0$.
:::

::: proof
Let $\bar{s}$ be the extension with the cones $g_\alpha$. By naturality, $\langle o(s), e_\alpha \rangle = \langle \Phi_\alpha^* \bar{s}^* u_E, \iota_n \rangle$. The proof of @lem:thsm-cells gives $\bar{s} \Phi_\alpha = \tilde\Phi_\alpha h_\alpha^{-1} (\mathrm{id}, g_\alpha)$. The class $\tilde\Phi_\alpha^* u_E$ is the Thom class of $\Phi_\alpha^* E$ by @prop:thsm-thom-natural. The class $h_\alpha^* \mathrm{pr}_2^* a_n$ restricts to the orientation class on each fibre by @lem:thsm-linear, since $h_\alpha$ preserves the orientations. So it is the same Thom class, by the uniqueness in @thm:thsm-thom. This uniqueness applies, since the disc is a CW complex and so a base. Hence
$$ \Phi_\alpha^* \bar{s}^* u_E = (\mathrm{id}, g_\alpha)^* \mathrm{pr}_2^* a_n = g_\alpha^* a_n , $$
where $g_\alpha$ is a map of pairs $(D^n, S^{n-1}) \to (\mathbb{R}^n, \mathbb{R}^n \setminus 0)$. On $S^{n-1}$ we have $r g_\alpha = f_\alpha$, and $f_{\alpha *} [S^{n-1}] = \deg f_\alpha \, [S^{n-1}]$ by @def:cell-degree. So @lem:thsm-local-degree with $w = \iota_n$ gives @eq:thsm-obstruction-cells.

For the second claim, $(X, Q) = (X^n, X^{n-1})$, since $X$ has dimension at most $n$. By part 1 of @lem:cell-skeleta, $H_n(X, Q)$ is free with the basis $e_\alpha$, and $H_{n-1}(X, Q) = 0$. The chain complex $C(X) / C(Q)$ is free, so @thm:coh-uct makes the evaluation $H^n(X, Q) \to \operatorname{Hom}(H_n(X, Q), \mathbb{Z})$ an isomorphism. A homomorphism on a free group is $0$ exactly if it is $0$ on a basis. The last claim follows, since $\epsilon_n = \pm 1$.
:::

So $o(s)$ records, for each $n$-cell, how many times the section turns around the boundary of the cell. In classical obstruction theory this is the *obstruction cocycle*. The identity @eq:thsm-obstruction-euler says that its class in $H^n(X)$ is $e(E)$ for every choice of $s$. @fig:thsm-cell shows the case $n = 2$.

::: figure fig:thsm-cell {fig=g11-thsm-cell width=0.9}
A cell $\alpha$ of dimension $2$ for a bundle of rank $2$, drawn in the trivialization $h_\alpha$. (a) The section on the boundary circle turns once, so $f_\alpha$ has the degree $1$. Each extension over the disc has a zero. (b) The section on the boundary has the degree $0$, and it extends over the disc without zeros.
:::

## Changing the section

We cannot change the class of $o(s)$ in $H^n(X)$. But we can change $o(s)$ inside this class, if we change $s$ on the cells of dimension $n - 1$. Let $\delta \colon H^{n-1}(Q) \to H^n(X, Q)$ be the connecting map of the pair $(X, Q)$, and let $k \colon (Q, \emptyset) \to (Q, R)$ be the map of pairs.

::: lemma lem:thsm-difference (Changing a section on the cells of dimension $n - 1$) {lean="none: Mathlib has no CW complexes with singular cohomology and no Thom class"}
Let $s$ be a unit section over $Q$, and let $c \in H^{n-1}(Q, R)$. Then there is a unit section $s'$ over $Q$ with $s' = s$ on $R$ and
$$ o(s') = o(s) + \delta k^* c . $$ {#eq:thsm-difference}
:::

::: proof
*The connecting map.* Let $y \in H^{n-1}(Q)$ be the class of a cocycle $\eta$ on $Q$. The simplices of $Q$ are part of a basis of $C_{n-1}(X)$, so $\eta$ extends to a cochain $\tilde\eta$ on $X$. The cochain $\delta \tilde\eta = \tilde\eta \circ \partial$ of @eq:coh-coboundary is $0$ on the chains of $Q$, and it represents $\delta y$. So for a relative cycle $\zeta$ of $(X, Q)$ we get $\langle \delta y, [\zeta] \rangle = \tilde\eta(\partial \zeta) = \langle y, \partial [\zeta] \rangle$. With $y = k^* c$ this reads
$$ \langle \delta k^* c, z \rangle = \langle c, k_* \partial z \rangle \quad \text{for } z \in H_n(X, Q) . $$
By the second claim of @lem:thsm-obstruction-cells it is enough to find $s'$ with $\langle o(s') - o(s), z \rangle = \langle c, k_* \partial z \rangle$ for all $z$.

*A difference homomorphism.* Let $s'$ be a unit section over $Q$ with $s' = s$ on $R$. Let $\bar{s}$ and $\bar{s}'$ extend $s$ and $s'$ over $X$. The map $T \colon X \times I \to E$, $T(x, t) = (1 - t) \bar{s}(x) + t \bar{s}'(x)$, is a homotopy from $\bar{s}$ to $\bar{s}'$. Let $P$ be its prism operator from @prop:shom-prism, so that $\partial P + P \partial = \bar{s}'_\sharp - \bar{s}_\sharp$. Choose a cocycle $\omega$ that represents $u_E$ and is $0$ on the chains of $E_0$. Then $\omega$ is $0$ on each boundary $\partial x$, since $\omega(\partial x) = (\delta \omega)(x) = 0$.

Let $b$ be a relative cycle of $(Q, R)$, that is, a chain of $Q$ with $\partial b$ in $R$. Then $\partial P b = s'_\sharp b - s_\sharp b - P \partial b$. The first two chains lie in $E_0$, since $s$ and $s'$ have no zeros. For $x \in R$ we have $T(x, t) = s(x)$, so $P \partial b$ lies in $E_0$ too, by @eq:shom-prism. So $P b$ is a relative cycle of $(E, E_0)$. Put $d([b]) = \omega(P b)$. If $b = \partial b_1 + b_2$ with a chain $b_1$ of $Q$ and a chain $b_2$ of $R$, then $P b = s'_\sharp b_1 - s_\sharp b_1 - \partial P b_1 + P b_2$, and $\omega$ is $0$ on each of these four chains. So $d$ is a well defined homomorphism $H_{n-1}(Q, R) \to \mathbb{Z}$.

*The identity.* Let $\zeta$ be a relative cycle of $(X, Q)$. The cocycles $\bar{s}^* \omega$ and $\bar{s}'^* \omega$ represent $o(s)$ and $o(s')$, and $\omega(\partial P \zeta) = 0$. So
$$ \langle o(s') - o(s), [\zeta] \rangle = \omega(\bar{s}'_\sharp \zeta - \bar{s}_\sharp \zeta) = \omega(\partial P \zeta) + \omega(P \partial \zeta) = d(k_* \partial [\zeta]) . $$
Here $\partial \zeta$ is a cycle of $Q$, and as a relative cycle of $(Q, R)$ it represents $k_* \partial [\zeta]$. By part 1 of @lem:cell-skeleta, $H_{n-1}(Q, R)$ is free with the basis $e_\beta = \Phi_{\beta *} \iota_{n-1}$, where $\beta$ runs over the $(n-1)$-cells. So it is enough to choose $s'$ with $d(e_\beta) = \langle c, e_\beta \rangle$ for each $\beta$.

*The value on one cell.* Fix an $(n-1)$-cell $\beta$, and write $\Phi = \Phi_\beta$, $h = h_\beta$, $D = D^{n-1}$ and $S = S^{n-2}$. Let $W = D \times I$, with $\partial W = D \times \partial I \cup S \times I$. Let $g, g' \colon D \to S^{n-1}$ be the maps $g(x) = \mathrm{pr}_2 h(x, s(\Phi(x)))$ and $g'(x) = \mathrm{pr}_2 h(x, s'(\Phi(x)))$. They agree on $S$. Put $F(x, t) = (1 - t) g(x) + t g'(x)$. Then $T(\Phi(x), t) = \tilde\Phi h^{-1}(x, F(x, t))$, and $F$ has values in $S^{n-1}$ on $\partial W$.

Let $P_0$ be the prism operator of the identity homotopy of $W$. By @eq:shom-prism, $P \Phi_\sharp b = K_\sharp P_0 b$ for each chain $b$ of $D$, where $K = T \circ (\Phi \times \mathrm{id})$. Let $\gamma$ be a relative cycle that represents $\iota_{n-1}$. As in the proof of @lem:thsm-obstruction-cells, $K^* u_E = F^* a_n$. So
$$ d(e_\beta) = \omega(K_\sharp P_0 \gamma) = \langle F^* a_n, [P_0 \gamma] \rangle , $$
with $[P_0 \gamma] \in H_n(W, \partial W)$. Let $\mu = \partial [P_0 \gamma] \in H_{n-1}(\partial W)$. Then @lem:thsm-local-degree gives $d(e_\beta) = \epsilon_n m$, where $(F|_{\partial W})_* \mu = m \, [S^{n-1}]$.

*The class $\mu$ is a generator.* Apply the proof of @lem:swhc-suspension to $(Y, Y') = (D, S)$, with the factors of $W$ in the other order. Its exact sequence shows that the boundary map of the triple $(W, \partial W, S \times I)$ is injective on $H_n(W, \partial W)$. It also gives $H_{n-1}(\partial W, S \times I) \cong H_{n-1}(D, S) \oplus H_{n-1}(D, S)$, with the two summands from the inclusions at $t = 0$ and at $t = 1$. The image of the boundary map is the set of pairs $(u, -u)$. We have $\partial P_0 \gamma = i_1 \gamma - i_0 \gamma - P_0 \partial \gamma$, and $P_0 \partial \gamma$ lies in $S \times I$. So $[P_0 \gamma]$ goes to $(-\iota_{n-1}, \iota_{n-1})$, a generator of the image. Thus $[P_0 \gamma]$ generates $H_n(W, \partial W) \cong \mathbb{Z}$. The set $W$ is convex and $n \geq 2$, so the boundary map $H_n(W, \partial W) \to H_{n-1}(\partial W)$ is an isomorphism, and $\mu$ generates $H_{n-1}(\partial W) \cong \mathbb{Z}$.

*The choice of $s'$.* The set $W$ is compact and convex in $\mathbb{R}^n$, with interior points. So the radial projection from an interior point is a homeomorphism $\psi \colon \partial W \to S^{n-1}$, and $\psi_* \mu = \pm [S^{n-1}]$. Fix an integer $m$. Part 3 of @thm:oint-hopf-degree and @lem:oint-degree-homology give a map $q \colon S^{n-1} \to S^{n-1}$ of degree $\pm m$, so that $G_1 = q \psi$ has $G_{1 *} \mu = m \, [S^{n-1}]$.

Let $L = D \times \{ 0 \} \cup S \times I$. It is contractible, and $S^{n-1}$ is path connected. So $G_1|_L$ is homotopic to the map $(x, t) \mapsto g(x)$. Restrict this homotopy to $S \times \{ 1 \}$. By @thm:cw-hep for the CW pair $(D, S)$, it extends to a homotopy on $D \times \{ 1 \}$ that starts at $G_1$. The sets $L$ and $D \times \{ 1 \}$ are closed, and the two homotopies agree on their intersection $S \times \{ 1 \}$. Together they form a homotopy on $\partial W$ from $G_1$ to a map $G$ with $G(x, t) = g(x)$ on $L$. Then $G_* \mu = G_{1 *} \mu = m \, [S^{n-1}]$.

Put $g'_\beta(x) = G(x, 1)$. It agrees with $g$ on $S$. If $s'$ has the coordinate map $g'_\beta$ on $\beta$, then $F = G$ on $\partial W$, and so $d(e_\beta) = \epsilon_n m$. Now take $m = \epsilon_n \langle c, e_\beta \rangle$ for each $\beta$. @lem:thsm-cells, with $A = R$ and $Y = Q$, gives a unit section $s'$ over $Q$ with $s' = s$ on $R$ and these coordinate maps. Then $d(e_\beta) = \epsilon_n^2 \langle c, e_\beta \rangle = \langle c, e_\beta \rangle$ for each $\beta$.
:::

## The proof of the theorem

The plan of the proof is as follows.

1. The bundle has a unit section $s$ over $Q$, by @lem:thsm-cells.
2. The class $o(s)$ goes to $e(E)$, and it records the degrees of the maps $f_\alpha$.
3. If $e(E) = 0$, a change of $s$ on the cells of dimension $n - 1$ makes $o(s) = 0$.
4. Then the Hopf degree theorem extends the section over each $n$-cell.

::: proof
If $E$ has a section without zeros, then $e(E) = 0$ by part 5 of @prop:thsm-euler.

Conversely, let $e(E) = 0$. *Step 1.* The first construction after @lem:thsm-cells gives a unit section $s$ over $Q$.

*Step 2.* By @eq:thsm-obstruction-euler, $j^* o(s) = e(E) = 0$. The exact sequence $H^{n-1}(Q) \to H^n(X, Q) \to H^n(X)$ of the pair $(X, Q)$, from @thm:coh-cohomology-axioms, gives $o(s) = \delta y$ for some $y \in H^{n-1}(Q)$. The sequence $H^{n-1}(Q, R) \to H^{n-1}(Q) \to H^{n-1}(R)$ of the pair $(Q, R)$ is exact too. Here $H^{n-1}(R) = 0$ by part 2 of @prop:coh-cellular, since $R$ has no cells of dimension $n - 1$. So $y = k^* c$ for some $c \in H^{n-1}(Q, R)$.

*Step 3.* @lem:thsm-difference with $-c$ in place of $c$ gives a unit section $s'$ over $Q$ with $o(s') = o(s) - \delta k^* c = 0$.

*Step 4.* By @lem:thsm-obstruction-cells, each coordinate map $f_\alpha \colon S^{n-1} \to S^{n-1}$ of $s'$ has the degree $0$. This degree is the degree of G9, up to sign, by @lem:oint-degree-homology. Part 1 of @thm:oint-hopf-degree, with $W = D^n$ and $n - 1 \geq 1$, extends $f_\alpha$ to a map $g_\alpha \colon D^n \to S^{n-1}$. @lem:thsm-cells with $A = Q$ and $Y = X$ gives a unit section over $X$. It has no zeros.
:::

Milnor and Stasheff prove the same result in the language of obstruction theory with local coefficients: for an oriented bundle over a CW complex, the top obstruction class is the Euler class [@milnorstasheff1974, Theorem 12.5, p. 147]. Their proof uses the Gysin sequence of the universal bundle, and it refers to Steenrod for the obstruction theory. Here the orientation of $E$ fixes the generator $u_b$ in each fibre, so no local coefficients occur. Classical obstruction theory takes its coefficients in $\pi_{n-1}(S^{n-1})$. For $n = 2$ this is $\pi_1(S^1)$, which is abelian, and here the degree takes its place.

## Examples

*Plane bundles over surfaces.* Let $\Sigma$ be a closed connected oriented surface with a CW structure, as in @prop:cell-surfaces. The group $H_1(\Sigma)$ is free, so @thm:coh-uct gives $H^2(\Sigma) \cong \operatorname{Hom}(H_2(\Sigma), \mathbb{Z})$, and evaluation on $[\Sigma]$ is an isomorphism $H^2(\Sigma) \to \mathbb{Z}$. So an oriented plane bundle $E$ over $\Sigma$ has a section without zeros exactly if $\langle e(E), [\Sigma] \rangle = 0$. For the tangent bundle this number is $\chi(\Sigma) = 2 - 2g$ by @thm:thsm-tangent. So only the torus has a tangent vector field without zeros. For the tangent bundle, @thm:oint-poincare-hopf gives the same answer. The theorem gives the answer for every oriented plane bundle.

*Plane bundles that are trivial.* Let $E$ be an oriented plane bundle with a metric and a unit section $s$. Let $s^\perp(x)$ be the unit vector orthogonal to $s(x)$ such that $s(x), s^\perp(x)$ is a positive basis of $E_x$. In an oriented isometric trivialization, $s^\perp$ is $s$ turned by a right angle, so $s^\perp$ is continuous. So $s, s^\perp$ is a frame, and $E$ is trivial. Thus an oriented plane bundle over a CW complex of dimension at most $2$ is trivial exactly if its Euler class is $0$.

*Spheres.* The sphere $S^{2m}$ has a CW structure with one cell in dimension $0$ and one in dimension $2m$. Its tangent bundle has $\langle e, [S^{2m}] \rangle = 2$, so it has no section without zeros. On $S^{2m+1} \subseteq \mathbb{C}^{m+1}$ the field $x \mapsto i x$ has no zeros. This agrees with part 3 of @prop:thsm-euler. The rank $2m + 1$ is odd, so $2e = 0$, and $H^{2m+1}(S^{2m+1}) \cong \mathbb{Z}$ has no element of order $2$.

::: remark
Let $M$ be a closed connected oriented smooth manifold of dimension $3$. Then $2 e(TM) = 0$ by part 3 of @prop:thsm-euler, and $H^3(M) \cong \mathbb{Z}$, so $e(TM) = 0$ and $\chi(M) = 0$ by @thm:thsm-tangent. If $M$ has a CW structure, the theorem gives a tangent field without zeros. Much more is true. Stiefel proved in 1936 that $TM$ is trivial, so that $M$ has three tangent fields that are independent at each point. Milnor and Stasheff outline a proof in an exercise [@milnorstasheff1974, Problem 12-B]. It uses the formula of Wu from Section 3.7 and the fact $\pi_2(\mathrm{SO}(3)) = 0$.
:::

## The tangent bundle of an even sphere

A section without zeros of $TS^{2m}$ would split off a trivial line bundle, by part 3 of @prop:clsp-metric. The Euler class forbids more: it forbids every splitting.

::: corollary cor:thsm-indecomposable (The tangent bundle of an even sphere does not split) {lean="none: Mathlib has no Euler class"}
Let $m \geq 1$. Then $TS^{2m}$ is not isomorphic to a sum $E \oplus F$ of two bundles of positive ranks. So $TS^{2m}$ has no subbundle of a rank between $1$ and $2m - 1$.
:::

::: proof
Let $E \oplus F \cong TS^{2m}$, with ranks $k, l \geq 1$ and $k + l = 2m$. The group $H^1(S^{2m}; \mathbb{Z}/2)$ is $0$, since $2m \geq 2$. So $w_1(E) = w_1(F) = 0$, and both bundles are orientable by @prop:swhc-orientable. Orient them, and give $E \oplus F$ the orientation of @eq:thsm-sum-orientation. Orient $TS^{2m}$ by an orientation of the sphere. By parts 1 and 2 of @prop:thsm-euler, $e(E \oplus F) = \pm e(TS^{2m})$. By part 4, $e(E \oplus F) = e(E) \cup e(F)$, and $e(E) \in H^k(S^{2m}) = 0$, since $0 < k < 2m$. So $e(TS^{2m}) = 0$. But $\langle e(TS^{2m}), [S^{2m}] \rangle = \chi(S^{2m}) = 2$ by @thm:thsm-tangent, a contradiction. A subbundle $F'$ of rank between $1$ and $2m - 1$ would give such a sum $F' \oplus F'^\perp$, by part 3 of @prop:clsp-metric.
:::

For $m = 1$ the summands would be two line bundles. The proof needs no special case, since the Euler class of an oriented line bundle lies in $H^1(S^2) = 0$. The sum $TS^{2m} \oplus \varepsilon^1$ is trivial: the outward normal field $x \mapsto x$ spans the added line, and $T_x S^{2m} \oplus \mathbb{R} x = \mathbb{R}^{2m+1}$. So the trivial bundle of rank $2m + 1$ splits into lines, but the summand $TS^{2m}$ does not split at all.

::: check chk:thsm-obstruction

1. Find each place in this section where the proof uses $n \geq 2$. Why is the theorem true for $n = 1$ too?
2. Let $X$ be a CW complex of dimension at most $n - 1$. Show that every bundle of rank $n$ over $X$ has a section without zeros, with or without an orientation.
3. Let $E$ be an oriented plane bundle over $S^2$ with $\langle e(E), [S^2] \rangle = 0$. Show that $E$ is trivial.
:::
