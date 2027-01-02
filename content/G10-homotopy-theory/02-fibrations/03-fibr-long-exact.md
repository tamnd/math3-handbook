---
title: The long exact sequence
---

A pair $(X, A)$ has the exact sequence of @thm:hhgp-pair-sequence, with the relative groups $\pi_n(X, A, x_0)$ as every third term. For a fibration $p \colon E \to B$ and its fibre $F$ over a point, the relative groups $\pi_n(E, F)$ are the groups $\pi_n(B)$ in disguise. So the sequence of the pair $(E, F)$ becomes a sequence in the groups of $F$, $E$ and $B$. This section proves it and applies it to the Hopf map.

In this section $p \colon E \to B$ is a Serre fibration, $b_0 \in B$, $F = p^{-1}(b_0)$, and $x_0 \in F$. We write a point of $I^n$ as $s = (s', s_n)$ with $s' \in I^{n-1}$. As in @def:hhgp-relative, $J^{n-1} = \partial I^{n-1} \times I \cup I^{n-1} \times 1$, so the face $s_n = 0$ is the one face of $I^n$ that is not in $J^{n-1}$.

## The relative groups of a fibration

The lifts in this section are given on $J^{n-1}$ or on a set of the same shape. We turn them into the form of @prop:fibr-cw-lifting by a reflection of the last coordinate.

::: lemma lem:fibr-lift-j (Lifts from the open box) {lean="none: Mathlib has no Serre fibrations"}
Let $n \ge 1$, let $f \colon I^n \to B$ be a map, and let $L \colon J^{n-1} \to E$ be a map with $p \circ L = f$ on $J^{n-1}$. Then $L$ extends to a map $\tilde{f} \colon I^n \to E$ with $p \circ \tilde{f} = f$.
:::

::: proof
Let $G(s', t) = f(s', 1 - t)$ on $I^{n-1} \times I$. The reflection $(s', s_n) \mapsto (s', 1 - s_n)$ maps $J^{n-1}$ onto $I^{n-1} \times 0 \cup \partial I^{n-1} \times I$. So $(s', t) \mapsto L(s', 1 - t)$ is a lift of $G$ on that set. The pair $(I^{n-1}, \partial I^{n-1})$ is a CW pair, with $\partial I^0 = \emptyset$. By @prop:fibr-cw-lifting the lift extends to a lift $\tilde{G}$ of $G$ on $I^{n-1} \times I$. Put $\tilde{f}(s', s_n) = \tilde{G}(s', 1 - s_n)$.
:::

@fig:fibr-relative shows this construction for $n = 2$.

::: figure fig:fibr-relative {fig=g10-fibr-relative width=0.9}
The lift of @lem:fibr-lift-j for $n = 2$. On the left, the square $I^2$ with $J^1$ drawn thick: the two sides and the top. Its image under $f$ lies in $B$. On the right, the lift $\tilde{f}$ in $E$. It is given on $J^1$, and it is built downward, in the direction of decreasing $s_2$, until it reaches the free face $s_2 = 0$.
:::

A map of triples $f \colon (I^n, \partial I^n, J^{n-1}) \to (B, b_0, b_0)$ is the same as a map of cubes $(I^n, \partial I^n) \to (B, b_0)$, so $\pi_n(B, b_0, b_0) = \pi_n(B, b_0)$, as noted after @def:hhgp-relative. The map $p$ is a map of triples $(E, F, x_0) \to (B, b_0, b_0)$. So it induces a map
$$ p_* \colon \pi_n(E, F, x_0) \to \pi_n(B, b_0) , \qquad n \ge 1 , $$
and a homomorphism for $n \ge 2$.

::: lemma lem:fibr-relative-iso (The relative groups of a fibration) {lean="none: Mathlib has no Serre fibrations and no relative homotopy groups"}
For $n \ge 1$ the map $p_* \colon \pi_n(E, F, x_0) \to \pi_n(B, b_0)$ is a bijection. For $n \ge 2$ it is an isomorphism of groups.
:::

::: proof
*Onto.* Let $f \colon (I^n, \partial I^n) \to (B, b_0)$. By @lem:fibr-lift-j, with $L$ the constant map with the value $x_0$, there is a lift $\tilde{f}$ of $f$ with $\tilde{f}(J^{n-1}) = x_0$. Since $p \circ \tilde{f} = f$ maps $\partial I^n$ to $b_0$, $\tilde{f}$ maps $\partial I^n$ into $F$. So $\tilde{f}$ is a map of triples $(I^n, \partial I^n, J^{n-1}) \to (E, F, x_0)$, and $p_*[\tilde{f}] = [f]$.

*One to one.* Let $\tilde{f}_0, \tilde{f}_1$ be maps of triples into $(E, F, x_0)$, and let $H \colon I^n \times I \to B$ be a homotopy from $p \circ \tilde{f}_0$ to $p \circ \tilde{f}_1$ through maps of cubes. Write a point of $I^n \times I$ as $(s', s_n, u)$, where $u$ is the homotopy coordinate. Let $M \subseteq I^n \times I$ be the union of $I^n \times \{ 0, 1 \}$ and $J^{n-1} \times I$. Define $L$ on $M$ as $\tilde{f}_0$ at $u = 0$, as $\tilde{f}_1$ at $u = 1$, and as $x_0$ on $J^{n-1} \times I$. These rules agree where two of the sets meet, since $\tilde{f}_0$ and $\tilde{f}_1$ map $J^{n-1}$ to $x_0$. So $L$ is continuous by @thm:tmap-pasting, and $p \circ L = H$ on $M$.

Now exchange the coordinates by $(s', s_n, u) \mapsto (s', u, s_n)$. This homeomorphism of $I^{n+1}$ maps $M$ onto $\partial I^{n-1} \times I \times I \cup I^{n-1} \times \{ 0, 1 \} \times I \cup I^{n-1} \times I \times 1$. That set is $J^n$, the union of $\partial I^n \times I$ and $I^n \times 1$ for the cube $I^n$ with the coordinates $(s', u)$. So @lem:fibr-lift-j for $n + 1$, applied to $H$ and $L$ after this exchange, gives a lift $\tilde{H}$ of $H$ on $I^n \times I$ that extends $L$. Each map $\tilde{H}(\cdot, u)$ sends $J^{n-1}$ to $x_0$, and it sends $\partial I^n$ into $F$, since $H(\cdot, u)$ sends $\partial I^n$ to $b_0$. So $\tilde{H}$ is a homotopy of maps of triples from $\tilde{f}_0$ to $\tilde{f}_1$, and $[\tilde{f}_0] = [\tilde{f}_1]$.

For $n \ge 2$ the map $p_*$ is a homomorphism, as noted after @def:hhgp-relative. A bijective homomorphism is an isomorphism.
:::

## The sequence

Let $i \colon F \to E$ be the inclusion. We define the connecting map $\partial \colon \pi_n(B, b_0) \to \pi_{n-1}(F, x_0)$ for $n \ge 1$ as the composite of $(p_*)^{-1}$ with the map $\partial$ of the pair $(E, F)$. The pair map restricts a map of triples to the face $s_n = 0$ (@thm:hhgp-pair-sequence). The proof of @lem:fibr-relative-iso gives the inverse of $p_*$ by a lift. So
$$ \partial [f] = [\tilde{f}|_{I^{n-1} \times 0}] , $$ {#eq:fibr-boundary}
where $\tilde{f}$ is any lift of $f$ with $\tilde{f}(J^{n-1}) = x_0$. We identify the face $I^{n-1} \times 0$ with $I^{n-1}$. For $n = 1$ the lift $\tilde{f}$ is a path in $E$ that ends at $x_0$, and $\partial [f]$ is the path component of its start $\tilde{f}(0)$ in $F$.

::: theorem thm:fibr-long-exact (The long exact sequence of a fibration) {lean="none: Mathlib has no Serre fibrations and no long exact sequence of homotopy groups"}
Let $p \colon E \to B$ be a Serre fibration, $b_0 \in B$, $F = p^{-1}(b_0)$ and $x_0 \in F$. The sequence
$$ \begin{gathered} \cdots \to \pi_n(F, x_0) \xrightarrow{i_*} \pi_n(E, x_0) \xrightarrow{p_*} \pi_n(B, b_0) \xrightarrow{\partial} \pi_{n-1}(F, x_0) \to \cdots \\ \cdots \to \pi_1(B, b_0) \xrightarrow{\partial} \pi_0(F, x_0) \xrightarrow{i_*} \pi_0(E, x_0) \xrightarrow{p_*} \pi_0(B, b_0) \end{gathered} $$ {#eq:fibr-long-exact}
is exact at each term except the last. Here $\partial$ is given by @eq:fibr-boundary. The terms $\pi_0$ are pointed sets, and the maps between the groups $\pi_k$ with $k \ge 1$ are homomorphisms. If $B$ is path-connected, then $p_* \colon \pi_0(E) \to \pi_0(B)$ has one element as its target, and $i_* \colon \pi_0(F) \to \pi_0(E)$ is onto.
:::

*Plan of the proof.* The sequence of the pair $(E, F)$ is exact by @thm:hhgp-pair-sequence. Replace each group $\pi_n(E, F, x_0)$ by $\pi_n(B, b_0)$ through the bijection $p_*$ of @lem:fibr-relative-iso. Check that the maps to and from the new terms are $p_*$ and $\partial$. Then prove exactness at $\pi_0(E)$ by the lifting of paths.

::: proof
Let $j \colon (E, x_0, x_0) \to (E, F, x_0)$ be the map of triples that is the identity of $E$. The composite $p \circ j$ is the map $p \colon (E, x_0, x_0) \to (B, b_0, b_0)$, so $p_* \circ j_* = p_*$ on $\pi_n(E, x_0)$. By the definition of $\partial$, the pair map is $\partial \circ p_*$ on $\pi_n(E, F, x_0)$. So the diagram
$$ \begin{array}{ccccccc} \pi_n(E, x_0) & \xrightarrow{j_*} & \pi_n(E, F, x_0) & \xrightarrow{\partial} & \pi_{n-1}(F, x_0) \\ \| & & \downarrow p_* & & \| \\ \pi_n(E, x_0) & \xrightarrow{p_*} & \pi_n(B, b_0) & \xrightarrow{\partial} & \pi_{n-1}(F, x_0) \end{array} $$
commutes, and the vertical maps are bijections that keep the base points. Exactness is a statement about images and the preimages of base points. A bijection that commutes with the maps carries these sets onto each other. So the lower row is exact wherever the upper row is exact, and @thm:hhgp-pair-sequence gives exactness at each term up to $\pi_0(F, x_0)$.

For the homomorphisms: $i_*$ and $p_*$ are homomorphisms for $n \ge 1$ by @prop:hhgp-induced, and the pair map $\partial$ and the inverse of $p_*$ are homomorphisms for $n \ge 2$.

*Exactness at $\pi_0(E)$.* If $e \in F$, then $p(e) = b_0$, so $p_* i_*$ maps each class to the base point $[b_0]$. Conversely let $e \in E$ with $p(e)$ in the path component of $b_0$. Let $\gamma$ be a path in $B$ from $p(e)$ to $b_0$. By the lifting property for $I^0$, $\gamma$ has a lift $\tilde{\gamma}$ with $\tilde{\gamma}(0) = e$. Its end $\tilde{\gamma}(1)$ lies over $b_0$, so it is a point of $F$, and it lies in the path component of $e$. So $[e] = i_*[\tilde{\gamma}(1)]$.

If $B$ is path-connected, then $\pi_0(B)$ has one element, and every class of $\pi_0(E)$ maps to the base point. So exactness at $\pi_0(E)$ says that $i_*$ is onto.
:::

The sequence says nothing about the image of $p_* \colon \pi_0(E) \to \pi_0(B)$. It can miss path components. For example, the inclusion of a point into $S^0$ is a covering map in the sense of @def:covr-covering, which does not ask for a map onto the base. So it is a Hurewicz fibration, and $p_*$ misses one of the two points of $\pi_0(S^0)$. @exr:fibr-image asks you to show that the image of $p$ is a union of path components of $B$.

The sequence is natural. Let $p' \colon E' \to B'$ be a second Serre fibration with $b'_0$, $F'$ and $x'_0$, and let $\varphi \colon E \to E'$ and $\beta \colon B \to B'$ be maps with $p' \circ \varphi = \beta \circ p$, $\beta(b_0) = b'_0$ and $\varphi(x_0) = x'_0$. Then $\varphi$ maps $F$ into $F'$, and we write $\varphi_F$ for the restriction.

::: proposition prop:fibr-les-natural (Maps of fibrations) {lean="none: Mathlib has no long exact sequence of homotopy groups"}
In this setting the maps $(\varphi_F)_*$, $\varphi_*$ and $\beta_*$ commute with the maps of the two sequences @eq:fibr-long-exact. That is, $\varphi_* i_* = i'_* (\varphi_F)_*$, $\beta_* p_* = p'_* \varphi_*$ and $(\varphi_F)_* \partial = \partial' \beta_*$.
:::

::: proof
The first two equations hold since $\varphi \circ i = i' \circ \varphi_F$ and $\beta \circ p = p' \circ \varphi$, by part 3 of @prop:hhgp-induced. For the third, let $f \colon (I^n, \partial I^n) \to (B, b_0)$, and let $\tilde{f}$ be a lift with $\tilde{f}(J^{n-1}) = x_0$. Then $\varphi \circ \tilde{f}$ is a lift of $\beta \circ f$ along $p'$, with $\varphi \circ \tilde{f}(J^{n-1}) = x'_0$. By @eq:fibr-boundary, $\partial' \beta_* [f]$ is the class of $\varphi \circ \tilde{f}$ on the face $s_n = 0$. This is $(\varphi_F)_*$ of the class of $\tilde{f}$ on that face, which is $(\varphi_F)_* \partial [f]$.
:::

## First examples

::: example ex:fibr-les-covering (Coverings and the real line)
Let $p \colon E \to B$ be a covering. It is a Serre fibration by example 2 of Section 2.2, and its fibre $F$ is discrete. So $\pi_n(F, x_0)$ is trivial for $n \ge 1$, and $\pi_0(F)$ is the set $F$. The sequence gives that $p_* \colon \pi_n(E) \to \pi_n(B)$ is an isomorphism for $n \ge 2$, as in @prop:hhgp-covering. It also gives the exact sequence
$$ 1 \to \pi_1(E, x_0) \xrightarrow{p_*} \pi_1(B, b_0) \xrightarrow{\partial} F \to \pi_0(E) . $$
For $p \colon \mathbb{R} \to S^1$, $p(t) = e^{2 \pi i t}$, with $b_0 = 1$ and $x_0 = 0$, the space $\mathbb{R}$ is contractible. So $\partial \colon \pi_1(S^1, 1) \to \mathbb{Z}$ is a bijection. Let $\gamma$ be a loop at $1$, and let $\hat{\gamma}$ be its lift that starts at $0$. It ends at $\deg \gamma$, as in @thm:fgrp-circle. Then $\hat{\gamma} - \deg \gamma$ is the lift that ends at $0$, and it starts at $-\deg \gamma$. So
$$ \partial [\gamma] = - \deg \gamma , \qquad \partial [\omega] = -1 \text{ for } \omega(t) = e^{2 \pi i t} . $$
So $\partial = -\deg$ is an isomorphism of groups. The sign comes from the rule that the lift ends at $x_0$. This is the first test of a sign of the table of Section 1.4 in this chapter, and Section 2.8 returns to it.
:::

The map $\partial \colon \pi_1(B, b_0) \to \pi_0(F)$ is a homomorphism here only because $\pi_0(F) = \mathbb{Z}$ happens to be a group. In general $\pi_0(F)$ is a pointed set.

::: corollary cor:fibr-hopf-s2 (The homotopy groups of the Hopf bundle) {lean="none: Mathlib has no long exact sequence of homotopy groups"}
Let $\eta \colon S^3 \to S^2$ be the Hopf map. Then $\eta_* \colon \pi_n(S^3) \to \pi_n(S^2)$ is an isomorphism for $n \ge 3$. The group $\pi_2(S^2)$ is isomorphic to $\mathbb{Z}$, and the degree $\deg \colon \pi_2(S^2) \to \mathbb{Z}$ is an isomorphism. So $\pi_2(S^2)$ is generated by $\iota_2 = [\mathrm{id}]$.
:::

::: proof
The map $\eta$ is a fibre bundle with fibre $S^1$ (Section 2.2, and @prop:fibr-hopf-bundles). So it is a Serre fibration by @thm:fibr-bundle-serre. For $n \ge 2$, $\pi_n(S^1) \cong \pi_n(\mathbb{R})$ by @prop:hhgp-covering, and this group is trivial since $\mathbb{R}$ is contractible. The sequence @eq:fibr-long-exact has the part
$$ \pi_n(S^1) \to \pi_n(S^3) \xrightarrow{\eta_*} \pi_n(S^2) \to \pi_{n-1}(S^1) . $$
For $n \ge 3$ both outer groups are trivial, so $\eta_*$ is an isomorphism. For $n = 2$ the part
$$ \pi_2(S^3) \to \pi_2(S^2) \xrightarrow{\partial} \pi_1(S^1) \to \pi_1(S^3) $$
has $\pi_2(S^3) = \pi_1(S^3) = 0$, by part 1 of @prop:hhgp-spheres. So $\partial$ is an isomorphism, and $\pi_2(S^2) \cong \pi_1(S^1) \cong \mathbb{Z}$. By part 2 of @prop:hhgp-spheres the degree is a homomorphism $\pi_2(S^2) \to \mathbb{Z}$ onto $\mathbb{Z}$. A homomorphism from $\mathbb{Z}$ onto $\mathbb{Z}$ is an isomorphism, since its kernel is a subgroup $k \mathbb{Z}$ with $\mathbb{Z} / k \mathbb{Z} \cong \mathbb{Z}$, so $k = 0$. Since $\deg \iota_2 = 1$, the class $\iota_2$ generates.
:::

The corollary says that $\pi_3(S^2) \cong \pi_3(S^3)$, with $\iota_3 \mapsto \eta_* \iota_3 = [\eta]$. So $[\eta]$ has the same order as $\iota_3$. By part 2 of @prop:hhgp-spheres, $\deg \iota_3 = 1$ and the degree is a homomorphism into $\mathbb{Z}$, so $\iota_3$ has infinite order. So $[\eta]$ has infinite order, which is more than the fact that $\eta$ is not null homotopic. Chapter 3 shows that $\pi_3(S^3) \cong \mathbb{Z}$, and then $\pi_3(S^2) \cong \mathbb{Z}$, generated by $[\eta]$ (@exr:fibr-pi3-s2). The groups $\pi_n(S^2)$ for $n \ge 3$ are as hard as the groups $\pi_n(S^3)$, and Chapter 8 computes some of them.

A product $E = B \times F$ is a fibre bundle, and its sequence splits into short exact sequences $0 \to \pi_n(F) \to \pi_n(B \times F) \to \pi_n(B) \to 0$, with $\partial = 0$. This agrees with @prop:hhgp-product. The Hopf bundle is not a product, since its $\partial \colon \pi_2(S^2) \to \pi_1(S^1)$ is not zero.

::: check chk:fibr-long-exact
1. Let $p \colon E \to B$ be a Serre fibration with $E$ contractible. Show that $\partial \colon \pi_n(B, b_0) \to \pi_{n-1}(F, x_0)$ is an isomorphism for $n \ge 2$ and onto for $n = 1$.
2. In @ex:fibr-les-covering compute $\partial [\omega^2]$, where $\omega^2(t) = e^{4 \pi i t}$.
3. Show that $\pi_2(S^3 \times S^1)$ is trivial, with the sequence of the projection $S^3 \times S^1 \to S^1$.
:::
