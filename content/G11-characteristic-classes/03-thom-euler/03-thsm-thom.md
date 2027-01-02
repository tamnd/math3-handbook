---
title: The Thom class
---

In this section $E$ is a real bundle of rank $k \geq 0$ over a base $B$, as in @def:clsp-base, with the projection $\pi \colon E \to B$ and the zero section $s_0 \colon B \to E$. We write $E_0$ for the complement of the zero section. For $S \subseteq B$ we write $E_S = \pi^{-1}(S)$ and $E^0_S = E_0 \cap E_S$, and $E_b$ and $E^0_b = E_b \setminus 0$ for a point $b$. The set $E_0$ is open, and a local trivialization over $U$ maps $E^0_U$ onto $U \times (\mathbb{R}^k \setminus 0)$. So $(E, E_0)$ is a fibre bundle pair with the fibre $(\mathbb{R}^k, \mathbb{R}^k \setminus 0)$, in the sense of @def:swhc-pair. We look for a class of the pair that restricts to the orientation class on each fibre.

## Discs and spheres

Many books use the disc bundle instead of $E$. Give $E$ a metric, by part 1 of @prop:clsp-metric. The *disc bundle* $D(E)$ is the set of the vectors $v$ with $|v| \leq 1$, and the *sphere bundle* $S(E)$ is the set of the $v$ with $|v| = 1$.

::: lemma lem:thsm-disc (Discs and complements) {lean="none: Mathlib has no relative singular cohomology"}
The inclusion $(D(E), S(E)) \to (E, E_0)$ induces isomorphisms on homology and on cohomology, with all coefficients. So each statement below about $(E, E_0)$ also holds for $(D(E), S(E))$, by restriction. The pair $(E, E_0)$ does not depend on the metric.
:::

::: proof
Let $D_0 = D(E) \cap E_0$. The map $r(v) = v / \max(1, |v|)$ sends $E$ into $D(E)$ and $E_0$ into $D_0$. The maps $v \mapsto ((1 - t) + t / \max(1, |v|)) \, v$ multiply $v$ by a positive number. So they form a homotopy of maps of pairs from the identity of $(E, E_0)$ to $r$, and they keep $(D(E), D_0)$ inside itself. So the inclusion $(D(E), D_0) \to (E, E_0)$ is a homotopy equivalence of pairs with the inverse $r$. Next, $S(E) \subseteq D_0$, and the maps $v \mapsto ((1 - t) + t / |v|) \, v$ deform $D_0$ onto $S(E)$ inside $D_0$. So $S(E) \to D_0$ is a homotopy equivalence. The exact sequences of the pairs $(D(E), S(E))$ and $(D(E), D_0)$ and the five lemma (@prop:exc-five-lemma) show that $(D(E), S(E)) \to (D(E), D_0)$ induces isomorphisms.
:::

## Classes along paths

Let $R$ be a commutative ring with $1$. If $E$ is oriented, the image of $u_b$ in $H^k(E_b, E^0_b; R)$ is a basis of this free module of rank $1$, by @lem:thsm-line and the remark after @eq:thsm-ak. We use the same name $u_b$ for it. For $R = \mathbb{Z}/2$ no orientation is needed: we let $u_b$ be the nonzero element. So each class $u \in H^k(E_S, E^0_S; R)$ has restrictions $u|_b = \lambda(b) \, u_b$ with $\lambda(b) \in R$.

::: lemma lem:thsm-constant (Fibre values along paths) {lean="none: Mathlib has no relative singular cohomology"}
Let $S \subseteq B$, and let $u \in H^k(E_S, E^0_S; R)$ have the restrictions $\lambda(b) \, u_b$. Let $E$ be oriented, or let $R = \mathbb{Z}/2$. Then $\lambda$ is constant along each path in $S$.
:::

::: proof
Let $\gamma \colon I \to S$ be a path, and let $\tilde\gamma \colon \gamma^* E \to E$ be the map of the pullback. By part 2 of @cor:clsp-homotopy-equivalence there is an isomorphism $g \colon \gamma^* E \to I \times \mathbb{R}^k$. Let $L_t \colon \mathbb{R}^k \to E_{\gamma(t)}$ be the linear isomorphism $x \mapsto \tilde\gamma g^{-1}(t, x)$. The maps $x \mapsto g^{-1}(t, x)$ for $t \in I$ are homotopic maps of pairs $(\mathbb{R}^k, \mathbb{R}^k \setminus 0) \to (\gamma^* E, (\gamma^* E)_0)$. So $L_t^* (u|_{\gamma(t)}) = \lambda(\gamma(t)) \, L_t^* u_{\gamma(t)}$ does not depend on $t$. If $R = \mathbb{Z}/2$, then $L_t^* u_{\gamma(t)} = a_k$. If $E$ is oriented, take a trivialization $h$ that preserves the orientations near $\gamma(t_0)$. For $t$ near $t_0$ the map $h_{\gamma(t)} L_t$ is a matrix $M(t)$ that depends continuously on $t$, and $L_t^* u_{\gamma(t)} = M(t)^* a_k = \operatorname{sign}(\det M(t)) \, a_k$ by @lem:thsm-linear. This sign is locally constant, so it is constant on the connected interval $I$. In both cases $\lambda(\gamma(t)) \, a_k$ is constant, and $a_k$ is a basis. So $\lambda(\gamma(t))$ is constant.
:::

## The theorem

::: theorem thm:thsm-thom (Thom isomorphism) {lean="none: Mathlib has no relative singular cohomology and no Thom class"}
Let $E$ be an oriented bundle of rank $k \geq 0$ over a base $B$.

1. There is exactly one class $u_E \in H^k(E, E_0; \mathbb{Z})$ with $u_E|_b = u_b$ for each $b \in B$.
2. Let $R$ be a commutative ring with $1$, and reduce $u_E$ to $R$. Then $H^i(E, E_0; R) = 0$ for $i < k$, and for each $i$ the map $\varphi$ of @eq:thsm-thom-iso is an isomorphism.
3. If $E$ is not oriented, there is still exactly one class $u_E \in H^k(E, E_0; \mathbb{Z}/2)$ with $u_E|_b = u_b$, the nonzero element, for each $b$. Part 2 holds for it with $R = \mathbb{Z}/2$.

Here
$$ \varphi \colon H^i(B; R) \to H^{i+k}(E, E_0; R) , \qquad \varphi(x) = \pi^* x \cup u_E . $$ {#eq:thsm-thom-iso}
:::

The class $u_E$ is the **Thom class** of $E$, and $\varphi$ is the **Thom isomorphism**. The cup product is the relative product $H^i(E) \times H^k(E, E_0) \to H^{i+k}(E, E_0)$ of G5. For $k = 0$ the set $E_0$ is empty and $E = B$. The orientation is a locally constant sign $\epsilon$, and $u_E = \epsilon \in H^0(B)$. @fig:thsm-thom-class shows the disc bundle of a line bundle and the restrictions of the Thom class.

::: figure fig:thsm-thom-class {fig=g11-thsm-thom-class width=0.9}
The disc bundle $D(E)$ of an oriented line bundle $E$ over an interval $B$. Each fibre $D(E_b)$ is a segment, and $S(E)$ is the upper and the lower edge. The Thom class restricts on each pair $(D(E_b), S(E_b))$ to the class that is $1$ on a path from the lower end to the upper end. The orientation picks these ends in a continuous way.
:::

::: proof
*Plan.* Say that $u \in H^k(E_S, E^0_S)$ is a *Thom class over* $S$ if $u|_b = u_b$ for each $b \in S$. We first derive part 2 and the uniqueness from the existence. Then we build a Thom class over more and more sets, in the order of the proof of @prop:swhc-relative. The steps are contractible sets, disjoint unions, a gluing step, finite complexes, all complexes, and a base. Cohomology has coefficients in $\mathbb{Z}$ until the last paragraph. For $k = 0$ the class $\epsilon$ has all the properties, and $\varphi(x) = \epsilon x$ is bijective, so let $k \geq 1$.

*Part 2 and uniqueness.* Let $u_E$ be a Thom class over $B$. The module $H^*(\mathbb{R}^k, \mathbb{R}^k \setminus 0; R)$ is free with the basis $a_k$ of degree $k$. Indeed $H_i(\mathbb{R}^k, \mathbb{R}^k \setminus 0) = 0$ for $i \neq k$, and @thm:coh-uct gives the other degrees. The restrictions of $u_E$ to the fibres are the bases $u_b$. So @prop:swhc-relative, with the one class $c_1 = u_E$, says that $\varphi$ is an isomorphism for each $i$. For $i < k$ the source $H^{i-k}(B; R)$ is $0$, so $H^i(E, E_0; R) = 0$. If $u'$ is a second Thom class, then $u' = \varphi(\lambda)$ for some $\lambda \in H^0(B)$. Restriction to the fibre at $b$ gives $u_b = \lambda(b) \, u_b$, so $\lambda(b) = 1$ for each $b$, and $\lambda = 1$. So $u' = u_E$. The same argument works over each subset $S$ that is a base, with $E_S$ in place of $E$.

*Step 1: contractible sets.* Let $S \subseteq B$ be contractible, paracompact and Hausdorff. By part 2 of @cor:clsp-homotopy-equivalence there is an isomorphism $h \colon E_S \to S \times \mathbb{R}^k$. A contractible space is path connected, and the sign of $\det$ of $h_b$ against the orientation is locally constant in $b$. If the sign is negative, replace $h$ by $(\mathrm{id} \times r) h$ with $r = \operatorname{diag}(1, \dots, 1, -1)$. Then each $h_b$ preserves the orientation, and $u = h^* \mathrm{pr}_2^* a_k$ has the restrictions $h_b^* a_k = u_b$ by @lem:thsm-linear.

*Step 2: disjoint unions.* If $S$ is the union of disjoint open subsets $S_\lambda$ with Thom classes $u_\lambda$, then $H^k(E_S, E^0_S) = \prod_\lambda H^k(E_{S_\lambda}, E^0_{S_\lambda})$, as in step 2 of the proof of @prop:swhc-relative. The family $(u_\lambda)$ is a Thom class over $S$.

*Step 3: gluing.* Let $S = U \cup V$ with $U$ and $V$ open in $S$, and let $W = U \cap V$. Suppose that there are Thom classes $u_U$ over $U$ and $u_V$ over $V$, and that $W$ is a base. Suppose also that each point of $V$ is joined by a path in $V$ to a point of $W$. We show that there is a Thom class over $S$. Write $E$ for $E_S$ and $E_0$ for $E^0_S$. The triple $(E, E_U \cup E_0, E_0)$ has the exact sequence
$$ H^k(E, E_0) \to H^k(E_U \cup E_0, E_0) \xrightarrow{\delta} H^{k+1}(E, E_U \cup E_0) . $$
The set $E_0 \setminus E_U$ is closed in $E_U \cup E_0$ and lies in the open set $E_0$. So excision gives $H^*(E_U \cup E_0, E_0) \cong H^*(E_U, E^0_U)$, as in step 3 of the proof of @prop:swhc-relative. The closed set $E_{S \setminus V}$ lies in the open set $E_U$, and excision gives $H^*(E, E_U \cup E_0) \cong H^*(E_V, E_W \cup E^0_V)$. The triple $(E_V, E_W \cup E^0_V, E^0_V)$ maps into the first triple, and the connecting maps commute with this map. So $\delta u_U$ corresponds to $\delta_V(u_U|_W)$, where $\delta_V$ is the connecting map of the second triple and $u_U|_W \in H^k(E_W, E^0_W)$. Both $u_U|_W$ and $u_V|_W$ are Thom classes over the base $W$, so they are equal by the uniqueness above. The class $u_V|_W$ comes from $H^k(E_V, E^0_V)$, so $\delta_V(u_V|_W) = 0$ by exactness. So $\delta u_U = 0$, and $u_U$ is the restriction of a class $u \in H^k(E, E_0)$. For $b \in U$ we have $u|_b = u_b$. A point of $V$ is joined by a path in $V$ to a point of $W \subseteq U$. By @lem:thsm-constant, applied to $u|_V$, also $u|_b = u_b$ for $b \in V$. So $u$ is a Thom class over $S$.

*Step 4: finite dimension.* We show by induction over $n \geq 0$ that each oriented bundle over a CW complex $X$ of dimension at most $n$ has a Thom class. For $n = 0$ the complex is discrete, and steps 1 and 2 apply. Let $n \geq 1$, and let $U$, $V$, $W$ and the annuli $A_\alpha$ be as in step 5 of the proof of @prop:swhc-relative. The set $V$ is the disjoint union of the open $n$-cells, which are open balls, so steps 1 and 2 give a Thom class over $V$. Each point of an open cell is joined inside the cell to a point of its annulus. Each annulus is homeomorphic to $S^{n-1} \times \mathbb{R}$, which is a CW complex. So $W$ is a CW complex, and it is a base by @prop:clsp-cw-paracompact. The same step 5 shows that $(E_{X^{n-1}}, E^0_{X^{n-1}}) \to (E_U, E^0_U)$ induces isomorphisms on cohomology. So the Thom class over $X^{n-1}$, which exists by induction, is the restriction of a class $u_U$ over $U$. A point $\Phi_\alpha(z)$ of $U$ with $\tfrac12 < |z| < 1$ is joined inside $U$ to $\Phi_\alpha(z / |z|) \in X^{n-1}$ by the radial path. By @lem:thsm-constant, $u_U$ is a Thom class over $U$. Step 3 now gives a Thom class over $X$.

*Step 5: infinite dimension.* Let $X$ be a CW complex. Step 6 of the proof of @prop:swhc-relative works for each fibre bundle pair. It shows that $H^i(E_X, E^0_X) \to H^i(E_{X^m}, E^0_{X^m})$ is an isomorphism for $i \leq m - 1$. We take $m = k + 1$. Then the Thom class over $X^{k+1}$ from step 4 is the restriction of a class $u \in H^k(E_X, E^0_X)$. Each point of $X$ lies in a closed cell $\Phi_\alpha(D^n)$, which is path connected and meets $X^{n-1}$ if $n \geq 1$. So by induction over $n$ each point is joined by a path to a point of $X^0$. By @lem:thsm-constant, $u$ is a Thom class over $X$.

*Step 6: a base.* There is a homotopy equivalence $h \colon X \to B$ from a CW complex $X$. Orient $h^* E$ so that the maps $\tilde{h} \colon (h^* E)_x \to E_{h(x)}$ preserve the orientations. Step 5 gives a Thom class $u'$ of $h^* E$. By part 4 of @lem:swhc-fibre-homotopy, $\tilde{h}^* \colon H^k(E, E_0) \to H^k(h^* E, (h^* E)_0)$ is an isomorphism, so $u' = \tilde{h}^* u$ for a class $u$. For $b = h(x)$ the restriction $u|_b$ corresponds to $u'|_x = u_x$ under $\tilde{h}$, so $u|_b = u_b$. Let $g$ be a homotopy inverse of $h$. A homotopy from $h g$ to $\mathrm{id}_B$ joins each point $b$ by a path to the point $h g(b)$ of the image of $h$. By @lem:thsm-constant, $u$ is a Thom class over $B$. This proves part 1.

*Part 3.* The same proof works with coefficients in $\mathbb{Z}/2$, with $u_b$ the nonzero element. In step 1 no change of sign is needed, since $h_b^* a_k$ is the nonzero element for each isomorphism $h_b$. @lem:thsm-constant holds for $R = \mathbb{Z}/2$, and part 2 follows as before.
:::

For later use we record how the class behaves under maps and sums. For bundles $E$ and $F$ over $B$, the projections $\mathrm{pr}_1 \colon E \oplus F \to E$ and $\mathrm{pr}_2 \colon E \oplus F \to F$ pull back $E_0$ and $F_0$ to open sets whose union is $(E \oplus F)_0$.

::: proposition prop:thsm-thom-natural (Naturality and sums) {lean="none: Mathlib has no relative singular cohomology and no Thom class"}
Let $E$ and $F$ be oriented bundles over a base $B$, of ranks $k$ and $l$.

1. Let $g \colon X \to B$ be a map from a base $X$, and orient $g^* E$ so that $\tilde{g}$ preserves the orientations of the fibres. Then $u_{g^* E} = \tilde{g}^* u_E$. If $f \colon E' \to E$ is an isomorphism over $B$ that preserves the orientations, then $f^* u_E = u_{E'}$.
2. The bundle $E$ with the other orientation has the Thom class $-u_E$.
3. With the orientation of $E \oplus F$ with $E$ first,
$$ u_{E \oplus F} = \mathrm{pr}_1^* u_E \cup \mathrm{pr}_2^* u_F \in H^{k+l}(E \oplus F, (E \oplus F)_0) . $$ {#eq:thsm-thom-sum}

Parts 1 and 3 also hold for the classes with coefficients in $\mathbb{Z}/2$ of part 3 of @thm:thsm-thom, without orientations.
:::

::: proof
In each part the class on the right restricts to the orientation class on each fibre, so it is the Thom class by the uniqueness in @thm:thsm-thom. For part 1 the restriction of $\tilde{g}^* u_E$ to the fibre at $x$ is $\tilde{g}_x^* u_{g(x)}$, which is $u_x$ since $\tilde{g}_x$ preserves the orientation. An isomorphism $f$ over $B$ is the same case with $g = \mathrm{id}$. For part 2 the restrictions of $-u_E$ are the classes $-u_b$ of the other orientations, by @lem:thsm-linear. For part 3 the relative cup product of G5 (@eq:cup-relative) applies, since the two sets are open. On the fibre at $b$ the right side is $\mathrm{pr}_1^* u_b \cup \mathrm{pr}_2^* u_b' = u_b \times u'_b$, where $u'_b$ is the class of $F_b$. This is $u_{E_b \oplus F_b}$ by @eq:thsm-sum-orientation.
:::

## Homology

The Thom isomorphism has a form in homology. Let $c$ be a cocycle that represents $u_E$ and is $0$ on the chains of $E_0$. For a simplex $\sigma$ in $E_0$ the front face of $\sigma$ lies in $E_0$, so $c \frown \sigma = 0$ by @eq:pdual-cap. So the cap product with $u_E$ is defined on $H_*(E, E_0)$, with values in $H_*(E)$.

::: proposition prop:thsm-homology (The Thom isomorphism in homology) {lean="none: Mathlib has no relative singular homology and no cap product"}
Let $E$ be an oriented bundle of rank $k$ over a base $B$, and let $G$ be an abelian group. Then $H_j(E, E_0; G) = 0$ for $j < k$, and for each $i$ the map
$$ H_{i+k}(E, E_0; G) \to H_i(B; G) , \qquad z \mapsto \pi_*(u_E \frown z) $$ {#eq:thsm-homology}
is an isomorphism. The same holds for $G = \mathbb{Z}/2$ and the class $u_E$ with coefficients in $\mathbb{Z}/2$, without an orientation.
:::

::: proof
*A chain map.* Let $A$ be the chain complex with $A_i = C_{i+k}(E) / C_{i+k}(E_0)$ and the usual boundary. It is free, with a basis of the simplices that do not lie in $E_0$. Define $F_i \colon A_i \to C_i(B)$ by $F_i(\sigma) = (-1)^{(i+k)k} \, \pi_\sharp(c \frown \sigma)$. Since $\delta c = 0$, @prop:pdual-cap-boundary gives $\partial(c \frown \sigma) = (-1)^k \, c \frown \partial \sigma$. So $\partial F_i(\sigma)$ and $F_{i-1}(\partial \sigma)$ both carry the sign $(-1)^{(i+k+1)k}$, and $F$ is a chain map. On homology it is the map @eq:thsm-homology up to sign. With coefficients in $G$ we use $F \otimes G$, which is the same formula for chains with coefficients in $G$.

*Its dual.* Let $\Lambda = \mathbb{Z} \oplus G$ with the product $(m, g)(m', g') = (m m', m g' + m' g)$. It is a commutative ring with $1$. The cochains with coefficients in $\Lambda$ are the sums of integral cochains and cochains with coefficients in $G$, so $H^*(Y; \Lambda) = H^*(Y; \mathbb{Z}) \oplus H^*(Y; G)$ for each pair $Y$. Let $\psi \in C^i(B; G)$. By part 2 of @prop:pdual-cap-cup, $\psi(F_i(\sigma)) = \pm (\pi^\sharp \psi)(c \frown \sigma) = \pm (c \cup \pi^\sharp \psi)(\sigma)$, with the cup product over $\Lambda$. So the dual map $F^*$ on cohomology with coefficients in $G$ is $x \mapsto \pm u_E \cup \pi^* x = \pm \pi^* x \cup u_E$, by @thm:cup-commutative over $\Lambda$. This is the Thom isomorphism over $\Lambda$ on the summand $H^i(B; G)$, up to sign. The Thom isomorphism over $\Lambda$ maps $H^*(B; \mathbb{Z})$ into $H^*(E, E_0; \mathbb{Z})$ and $H^*(B; G)$ into $H^*(E, E_0; G)$, and it is bijective by part 2 of @thm:thsm-thom. So $F^*$ is an isomorphism in each degree, for each $G$.

*The cone.* Let $M$ be the complex with $M_i = A_{i-1} \oplus C_i(B)$ and $\partial(a, b) = (-\partial a, F a + \partial b)$. Then $\partial \partial = 0$ since $F$ is a chain map, and $M$ is free. The inclusion of $C(B)$ and the projection to $A$ give a short exact sequence of complexes. In its long exact sequence the connecting map $H_{i-1}(A) \to H_{i-1}(B)$ sends $[a]$ to $[F a]$, since $\partial(a, 0) = (0, F a)$ for a cycle $a$. The dual sequence $0 \to \operatorname{Hom}(A_{i-1}, G) \to \operatorname{Hom}(M_i, G) \to \operatorname{Hom}(C_i(B), G) \to 0$ is exact, and its connecting map is $F^*$ by the same computation: a cocycle $\psi$ on $C(B)$ extends to $(a, b) \mapsto \psi(b)$, whose coboundary is $(a, b) \mapsto \psi(F a)$. Since $F^*$ is bijective in each degree, $H^n(M; G) = 0$ for all $n$ and all $G$.

*Homology.* By @thm:coh-uct, $\operatorname{Hom}(H_n(M), G)$ is a summand of $H^n(M; G) = 0$. For $G = H_n(M)$ the identity map lies in this summand, so $H_n(M) = 0$. So the long exact sequence in homology shows that $F_* \colon H_i(A) \to H_i(B)$ is an isomorphism for each $i$. For $i < 0$ this gives $H_{i+k}(E, E_0) = 0$. By @cor:coh-quasi-iso, $F \otimes G$ is also an isomorphism on homology, which is the claim for $G$.

*Coefficients in $\mathbb{Z}/2$.* Let $c$ represent the class with coefficients in $\mathbb{Z}/2$, and work with complexes of vector spaces over $\mathbb{Z}/2$. The same computation shows that the dual of $F$ is the Thom isomorphism, which is bijective. Over a field each subspace has a complement, so $\operatorname{Hom}(\cdot, \mathbb{Z}/2)$ preserves exact sequences. So the cohomology of the cone $M$ is the dual of its homology, and $H_n(M) = 0$ as before.
:::

::: check chk:thsm-thom

1. What is the Thom class of the trivial bundle $B \times \mathbb{R}^k$?
2. Let $E$ be an oriented bundle of rank $2$ over $S^2$. Which groups $H^i(E, E_0)$ are not $0$?
3. Let $M$ be the Möbius line bundle over $S^1$. Show that $H^1(M, M_0; \mathbb{Z}) = 0$. Why does this not contradict @thm:thsm-thom?
:::
