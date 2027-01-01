---
title: The classes
---

A bundle $E$ gives a new space $P(E)$, the space of the lines in the fibres. Over $P(E)$ each point is a line, so $P(E)$ carries a line bundle $\ell_E$ and a class $x$ of degree $1$. The powers of $x$ restrict to a basis on each fibre, and the theorem of Leray and Hirsch then writes $x^k$ in terms of the powers below it. The coefficients are the Stiefel-Whitney classes. This is the route of Hatcher [@hatcher2017, Section 3.1, p. 79]. Here we define the classes first on the Grassmannian, so that the definition works over each paracompact Hausdorff space.

## The cohomology of the infinite projective space

By @thm:clsp-schubert, $\mathbb{R}P^\infty = \operatorname{Gr}_1$ is a CW complex with one cell in each dimension, and its $n$-skeleton is $\mathbb{R}P^n$. By part 3 of @lem:cell-skeleta and @thm:coh-uct, the restriction $H^i(\mathbb{R}P^\infty) \to H^i(\mathbb{R}P^n)$ is an isomorphism for $i < n$. By @thm:cup-projective, $H^*(\mathbb{R}P^n) = \mathbb{Z}/2[\alpha] / (\alpha^{n+1})$, and the inclusions send $\alpha$ to $\alpha$. So
$$ H^*(\mathbb{R}P^\infty) = \mathbb{Z}/2[a] , $$ {#eq:swhc-rp-infinity}
where $a$ is the nonzero class of degree $1$, and $a$ restricts to $\alpha$ on each $\mathbb{R}P^n$.

## The space of lines

Let $E$ be a bundle of rank $k \geq 1$ over $B$, and let $E_0 \subseteq E$ be the complement of the zero section. Let $P(E) = E_0 / \sim$, where $v \sim \lambda v$ for real $\lambda \neq 0$, with the quotient topology and the map $\pi \colon P(E) \to B$. A point of $P(E)$ over $b$ is a line $L$ in $E_b$. Let
$$ \ell_E = \{ (L, v) \in P(E) \times E : v \in L \} . $$ {#eq:swhc-line-bundle}
@fig:swhc-lines shows one line of one fibre.

::: figure fig:swhc-lines {fig=g11-swhc-lines width=0.9}
A bundle $E$ of rank $2$ over an interval $B$, with the plane $E_b$ over one point $b$. The fibre of $P(E)$ over $b$ is the circle $P(E_b) = \mathbb{R}P^1$ of the lines in $E_b$. One line $L$ is marked. The fibre of $\ell_E$ at the point $L$ is the line $L$ itself.
:::

::: proposition prop:swhc-projective-bundle (The projective bundle) {lean="none: Mathlib has Projectivization of one vector space, but not of a vector bundle"}
Let $E$ be a bundle of rank $k \geq 1$ over $B$.

1. $\pi \colon P(E) \to B$ is a fibre bundle with fibre $\mathbb{R}P^{k-1}$, and $\ell_E$ is a line bundle over $P(E)$.
2. If $B$ is paracompact and Hausdorff, then so is $P(E)$.
3. For a map $g \colon X \to B$ the map $[x, v] \mapsto (x, [v])$ is a homeomorphism $P(g^* E) \to g^* P(E)$ over $X$. Under it $\ell_{g^* E}$ is the pullback of $\ell_E$ by the map $\tilde{g} \colon P(g^* E) \to P(E)$, $[x, v] \mapsto [v]$.
:::

::: proof
*Part 1.* Let $q \colon E_0 \to P(E)$ be the quotient map. For an open $O \subseteq E_0$ the set $q^{-1}(q(O))$ is the union of the sets $\lambda O$, which are open. So $q$ is an open map. Let $h \colon E_U \to U \times \mathbb{R}^k$ be a local trivialization. It maps $E_{0, U}$ onto $U \times (\mathbb{R}^k \setminus 0)$ and respects $\sim$. So it gives a bijection $\bar h \colon P(E)_U \to U \times \mathbb{R}P^{k-1}$ over $U$. The maps $q$ on $E_{0, U}$ and $\mathrm{id}_U \times q_0$ on $U \times (\mathbb{R}^k \setminus 0)$ are continuous, open and onto, so they are quotient maps. Hence $\bar h$ and its inverse are continuous. Under $\bar h$ the set $\ell_E$ over $P(E)_U$ goes to the pullback of the tautological bundle of $\mathbb{R}P^{k-1}$ by the projection, by the map $(L, v) \mapsto (\bar h(L), \mathrm{pr} \, h(v))$. So $\ell_E$ is a line bundle by @prop:clsp-tautological.

*Part 2.* Two points in different fibres have disjoint neighbourhoods $\pi^{-1}(U_1)$ and $\pi^{-1}(U_2)$. Two points in one fibre are separated in a trivialization, since $\mathbb{R}P^{k-1}$ is Hausdorff. Let $(O_\lambda)$ be an open cover of $P(E)$. For each $b \in B$ finitely many $O_\lambda$ cover the compact fibre over $b$. Their union is open and contains $\{ b \} \times \mathbb{R}P^{k-1}$ in a trivialization. By the tube lemma it contains $\pi^{-1}(U_b)$ for an open $U_b \ni b$. Take a locally finite open refinement $(V_\mu)$ of the cover $(U_b)$ of $B$, with $V_\mu \subseteq U_{b(\mu)}$. The sets $\pi^{-1}(V_\mu) \cap O_\lambda$, for the finitely many $\lambda$ chosen for $b(\mu)$, form an open refinement of $(O_\lambda)$. It is locally finite, since a point has a neighbourhood $\pi^{-1}(N)$ such that $N$ meets only finitely many $V_\mu$.

*Part 3.* The map is a bijection, since the fibre of $g^* E$ at $x$ is $E_{g(x)}$. It is continuous, and in trivializations over $g^{-1}(U)$ and $U$ both sides are $g^{-1}(U) \times \mathbb{R}P^{k-1}$, where it is the identity. The fibre of $\ell_{g^* E}$ at $[x, v]$ is the line $\mathbb{R} v$, which is the fibre of $\ell_E$ at $[v]$.
:::

Let $B$ be paracompact and Hausdorff. By @thm:clsp-classification the line bundle $\ell_E$ has a classifying map $f \colon P(E) \to \mathbb{R}P^\infty$, unique up to homotopy. Put
$$ x_E = f^* a \in H^1(P(E)) . $$ {#eq:swhc-x}
It does not depend on $f$, by part 1 of @thm:coh-cohomology-axioms. Over a point $b$ the fibre is $P(E_b)$, and a linear isomorphism $E_b \cong \mathbb{R}^k$ turns it into $\mathbb{R}P^{k-1}$ and $\ell_E$ into the tautological bundle. That bundle is also classified by the inclusion $\mathbb{R}P^{k-1} \to \mathbb{R}P^\infty$. So $x_E$ restricts to $\alpha$, and by @thm:cup-projective the classes
$$ 1, \ x_E, \ x_E^2, \ \dots, \ x_E^{k-1} $$
restrict to a basis of $H^*(P(E_b))$ for each $b$. For $k = 1$ the fibre is a point and the basis is $1$. By part 3 of @prop:swhc-projective-bundle, $x_{g^* E} = \tilde{g}^* x_E$, since $f \tilde{g}$ classifies $\ell_{g^* E}$.

## The definition

The space $\operatorname{Gr}_k$ is a CW complex by @thm:clsp-schubert, so it is a base. Apply @thm:swhc-leray-hirsch to $P(\gamma_k) \to \operatorname{Gr}_k$ with $R = \mathbb{Z}/2$ and the classes $1, x, \dots, x^{k-1}$, where $x = x_{\gamma_k}$. The class $x^k$ has degree $k$. So there are unique classes $w_i(\gamma_k) \in H^i(\operatorname{Gr}_k)$ with
$$ x^k + \pi^* w_1(\gamma_k) \, x^{k-1} + \cdots + \pi^* w_{k-1}(\gamma_k) \, x + \pi^* w_k(\gamma_k) = 0 . $$ {#eq:swhc-relation}
In $\mathbb{Z}/2$ a sign does not matter, so the sum is $0$ exactly when $x^k$ is the sum of the other terms.

::: definition def:swhc-classes (Stiefel-Whitney classes) {lean="none: Mathlib has no singular cohomology and no Grassmannian with its tautological bundle"}
Let $E$ be a bundle of rank $k$ over a paracompact Hausdorff space $X$, and let $f \colon X \to \operatorname{Gr}_k$ be a classifying map. The $i$-th **Stiefel-Whitney class** of $E$ is $w_i(E) = f^* w_i(\gamma_k) \in H^i(X)$ for $1 \leq i \leq k$. Put $w_0(E) = 1$ and $w_i(E) = 0$ for $i > k$. The *total class* is $w(E) = 1 + w_1(E) + \cdots + w_k(E)$. For $k = 0$ it is $w(E) = 1$.
:::

The classes are well defined, since two classifying maps are homotopic by @thm:clsp-classification. Isomorphic bundles have the same classifying maps, so they have the same classes. If $X$ is a disjoint union of open sets $X_\lambda$ and $E$ has rank $k_\lambda$ over $X_\lambda$, we take the classes on each $X_\lambda$, in $H^*(X) = \prod_\lambda H^*(X_\lambda)$. A **characteristic class** of degree $n$ with coefficients in $\Lambda$, as in Section 1.5, assigns a class $c(E) \in H^n(X; \Lambda)$ to each bundle $E$ of rank $k$ over a base $X$. Isomorphic bundles must have the same class, and $c(g^* E) = g^* c(E)$ must hold for each map $g$ of bases. By part 2 of @thm:swhc-axioms each $w_i$ is a characteristic class with coefficients in $\mathbb{Z}/2$.

::: proposition prop:swhc-relation (The defining relation) {lean="none: Mathlib has no singular cohomology or cup product"}
Let $E$ be a bundle of rank $k \geq 1$ over a paracompact Hausdorff space $X$. Then
$$ x_E^k + \pi^* w_1(E) \, x_E^{k-1} + \cdots + \pi^* w_k(E) = 0 \quad \text{in } H^k(P(E)) . $$
If $X$ is a base, the classes $w_1(E), \dots, w_k(E)$ are the only classes with this property.
:::

::: proof
Let $f$ classify $E$. An isomorphism $E \cong f^* \gamma_k$ gives a homeomorphism $P(E) \cong P(f^* \gamma_k)$ over $X$, and it matches the line bundles $\ell$. So we may take $E = f^* \gamma_k$. By part 3 of @prop:swhc-projective-bundle, $x_E = \tilde{f}^* x$, and $\pi \tilde{f} = f \pi$. Apply $\tilde{f}^*$ to @eq:swhc-relation. Since $\tilde{f}^* \pi^* = \pi^* f^*$, this gives the relation. If $X$ is a base, then $P(E) \to X$ is a fibre bundle over a base, and the classes $x_E^j$ for $j < k$ restrict to bases of the fibres. By @thm:swhc-leray-hirsch the coefficients of $x_E^k$ in this basis are unique.
:::

The class $x_E$ is the first class of $\ell_E$, since $x_E = f^* a = f^* w_1(\gamma) = w_1(f^* \gamma) = w_1(\ell_E)$ by part 4 of @thm:swhc-axioms. Chapter 4 uses the same letters $\ell_E$ and $x_E$ for complex bundles.

## The four properties

::: theorem thm:swhc-axioms (Properties of the Stiefel-Whitney classes) {lean="none: Mathlib has no singular cohomology and no Stiefel-Whitney classes"}
Let $E$ and $F$ be bundles over a paracompact Hausdorff space $X$.

1. *Rank.* $w_0(E) = 1$, and $w_i(E) = 0$ for $i > \operatorname{rank} E$.
2. *Naturality.* $w_i(g^* E) = g^* w_i(E)$ for each map $g \colon Y \to X$ of paracompact Hausdorff spaces, and isomorphic bundles have the same classes.
3. *Whitney formula.* $w(E \oplus F) = w(E) \, w(F)$, that is, $w_m(E \oplus F) = \sum_{i + j = m} w_i(E) \, w_j(F)$.
4. *Normalization.* $w_1(\gamma) = a$ for the tautological line bundle $\gamma$ over $\mathbb{R}P^\infty$.
:::

::: proof
*Part 1* is the definition. *Part 2.* If $f$ classifies $E$, then $f g$ classifies $g^* E$, so $w_i(g^* E) = g^* f^* w_i(\gamma_k)$.

*Part 4.* For a line bundle the map $\pi \colon P(\gamma) \to \mathbb{R}P^\infty$ is a homeomorphism, and under it $\ell_\gamma$ is $\gamma$. So $x_\gamma = \pi^* a$, and @eq:swhc-relation with $k = 1$ reads $x_\gamma + \pi^* w_1(\gamma) = 0$. Hence $w_1(\gamma) = a$.

*Part 3, the plan.* We reduce to a product of Grassmannians, which is a base. There we split $P(E \oplus F)$ into two open sets, one near $P(E)$ and one near $P(F)$. The relation of $E$ lives on the first set and that of $F$ on the second, so their product is $0$. Uniqueness in Leray-Hirsch then gives the formula.

*The reduction.* Let $k$ and $l$ be the ranks. If $l = 0$, then $w(F) = 1$ and $E \oplus F \cong E$, so the formula holds, and the case $k = 0$ is the same. So let $k, l \geq 1$. Let $f$ and $g$ classify $E$ and $F$. Over $W = \operatorname{Gr}_k \times \operatorname{Gr}_l$ let $E_u = \mathrm{pr}_1^* \gamma_k$ and $F_u = \mathrm{pr}_2^* \gamma_l$. Then $E \oplus F \cong (f, g)^* (E_u \oplus F_u)$ by @prop:clsp-functors. By part 2 it suffices to prove the formula for $E_u$ and $F_u$ over $W$. The Grassmannians have countably many cells, so $W$ is a CW complex [@hatcher2002, Theorem A.6, p. 524], and it is a base.

*The proof over a base.* Let $E$ and $F$ lie over a base $W$, let $G = E \oplus F$ and $P = P(G)$, with $x = x_G$. The sets $P(E)$ and $P(F)$ of the lines in $E$ and in $F$ are closed in $P$. Let $U_1 = P \setminus P(F)$ and $U_2 = P \setminus P(E)$. No line lies both in $E$ and in $F$, since $E_b \cap F_b = 0$ for each $b$. So $U_1 \cup U_2 = P$. The map $([e, f], t) \mapsto [e, (1 - t) f]$ is defined on $U_1 \times I$, since $e \neq 0$ there. It is continuous by @lem:htpy-quotient-product, and it deforms $U_1$ onto $P(E)$ inside $U_1$. In the same way $U_2$ deforms onto $P(F)$.

Let $\omega_E = x^k + \sum_{i \geq 1} \pi^* w_i(E) \, x^{k-i}$ and $\omega_F = x^l + \sum_{j \geq 1} \pi^* w_j(F) \, x^{l-j}$. On $P(E)$ the bundle $\ell_G$ restricts to $\ell_E$, so $x$ restricts to $x_E$, and $\omega_E$ restricts to $0$ by @prop:swhc-relation. Since $P(E) \to U_1$ is a homotopy equivalence, $\omega_E$ restricts to $0$ on $U_1$. By the exact sequence of the pair $(P, U_1)$ it comes from a class $\bar\omega_1 \in H^k(P, U_1)$. In the same way $\omega_F$ comes from $\bar\omega_2 \in H^l(P, U_2)$. The relative product $\bar\omega_1 \cup \bar\omega_2$ of @eq:cup-relative lies in $H^{k+l}(P, U_1 \cup U_2) = H^{k+l}(P, P) = 0$, and it maps to $\omega_E \cup \omega_F$. So
$$ 0 = \omega_E \, \omega_F = x^{k+l} + \sum_{m \geq 1} \pi^* \Big( \sum_{i + j = m} w_i(E) \, w_j(F) \Big) \, x^{k+l-m} . $$
This is a relation of the form of @prop:swhc-relation for $G$, which has rank $k + l$. By uniqueness its coefficients are the classes $w_m(G)$.
:::

The trivial bundle $\varepsilon^n$ is pulled back from a point, and $H^i(\text{point}) = 0$ for $i > 0$. So $w(\varepsilon^n) = 1$, and $w(E \oplus \varepsilon^n) = w(E)$. Bundles $E$ and $E'$ are *stably isomorphic* if $E \oplus \varepsilon^n \cong E' \oplus \varepsilon^m$ for some $n$ and $m$. Stably isomorphic bundles have the same total class.

::: corollary cor:swhc-sections (Sections) {lean="none: Mathlib has no singular cohomology and no Stiefel-Whitney classes"}
Let $E$ be a bundle of rank $k$ over a paracompact Hausdorff space $X$ with $m$ sections that are independent at each point. Then $w_i(E) = 0$ for $i > k - m$.
:::

::: proof
Near a point $x_0$ the $m$ sections and $k - m$ local sections that are constant in a trivialization form a frame at $x_0$, and so near $x_0$. In this frame the span of the $m$ sections is a coordinate subspace. So the sections span a subbundle $F \cong \varepsilon^m$. With a metric (@prop:clsp-metric), $E \cong F^\perp \oplus \varepsilon^m$. So $w(E) = w(F^\perp)$, and $F^\perp$ has rank $k - m$.
:::

::: example ex:swhc-mobius (The Möbius band) {lean="none: Mathlib has no Stiefel-Whitney classes"}
The Möbius band is the tautological bundle $\gamma^1_1$ over $\mathbb{R}P^1 = S^1$ by @prop:vbd-tautological-mobius. It is the pullback of $\gamma$ by the inclusion $\mathbb{R}P^1 \to \mathbb{R}P^\infty$. So $w(\gamma^1_1) = 1 + \alpha$, where $\alpha$ is the nonzero class of $H^1(S^1)$. In the same way $w(\gamma^1_n) = 1 + \alpha$ over $\mathbb{R}P^n$. The band is not trivial, since a trivial bundle has $w = 1$. The sum $\gamma^1_n \oplus \gamma^1_n$ has $w = (1 + \alpha)^2 = 1 + \alpha^2$, which is not $1$ for $n \geq 2$. So this sum is not trivial over $\mathbb{R}P^2$, although it is trivial over $\mathbb{R}P^1$.
:::

::: check chk:swhc-classes

1. Let $E = \varepsilon^k$ over $X$. What is $P(E)$, and what is the relation of @prop:swhc-relation?
2. Over $\mathbb{R}P^2$, compute $w(\gamma^1_2 \oplus \gamma^1_2 \oplus \gamma^1_2)$.
3. Why does the proof of the Whitney formula need the open sets $U_1$ and $U_2$, and not the closed sets $P(E)$ and $P(F)$?
:::
