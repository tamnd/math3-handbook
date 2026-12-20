---
title: The universal cover and the classification
---

By @prop:covr-isomorphic, a path-connected covering space of $X$ is fixed by a subgroup of $\pi_1(X, x_0)$. This section shows that every subgroup occurs. The main step is the subgroup $1$: a simply connected covering space. We build it from the classes of paths, under a local condition on $X$.

## A local condition

::: definition def:covr-slsc (Semilocally simply connected space)
A space $X$ is **semilocally simply connected** when each point $x \in X$ has a neighbourhood $U$ such that each loop in $U$ at $x$ is nullhomotopic in $X$. In other words, the map $\pi_1(U, x) \to \pi_1(X, x)$ induced by the inclusion is trivial.
:::

The loops need not be nullhomotopic in $U$. A simply connected space, a manifold and a graph are semilocally simply connected.

::: lemma lem:covr-slsc-necessary (A simply connected cover needs the condition)
Let $X$ be connected. If $X$ has a simply connected covering space, then $X$ is semilocally simply connected.
:::

::: proof
Let $p \colon \tilde{X} \to X$ be a covering map with $\tilde{X}$ simply connected, and let $x \in X$. Let $U$ be an evenly covered neighbourhood of $x$, and let $V$ be a sheet over $U$. The fiber over $x$ is not empty, by @lem:covr-sheets-constant, so $V$ holds a point $\tilde{x}$ over $x$. Let $f$ be a loop in $U$ at $x$. Then $(p|_V)^{-1} \circ f$ is a loop in $\tilde{X}$ at $\tilde{x}$. It is nullhomotopic, by a homotopy $F$ rel $\partial I$ to the constant loop, since $\tilde{X}$ is simply connected. Then $p \circ F$ is a homotopy rel $\partial I$ from $f$ to the constant loop at $x$.
:::

::: proposition prop:covr-hawaiian (The Hawaiian earring)
For $n \ge 1$ let $C_n \subseteq \mathbb{R}^2$ be the circle of radius $1/n$ with centre $(1/n, 0)$, and let $W = \bigcup_{n \ge 1} C_n$, with the topology of a subspace of $\mathbb{R}^2$. Then $W$ is path-connected and locally path-connected, but not semilocally simply connected. So $W$ has no simply connected covering space.
:::

::: proof
Each circle $C_n$ passes through $0$, so $W$ is path-connected. A point of $C_n$ other than $0$ has a small arc of $C_n$ as a neighbourhood in $W$. A small open disc round $0$ meets $W$ in a union of arcs through $0$ and of whole circles through $0$, which is path-connected. So $W$ is locally path-connected.

Fix $n$, and let $r_n \colon W \to C_n$ be the identity on $C_n$ and the constant map $0$ on the union $E_n$ of the circles $C_m$ with $m \ne n$. The set $E_n$ is closed in $\mathbb{R}^2$, since the circles $C_m$ shrink to the point $0$, which lies in $E_n$. The sets $C_n$ and $E_n$ are closed, they cover $W$ and they meet only at $0$, so $r_n$ is continuous by @thm:tmap-pasting. Thus $r_n$ is a retraction of $W$ onto $C_n$. Let $f_n$ be the loop at $0$ that runs once round $C_n$. If $f_n$ were nullhomotopic in $W$, then $r_n \circ f_n = f_n$ would be nullhomotopic in $C_n$. This is false, since $C_n$ is a circle and $f_n$ has degree $\pm 1$ (@thm:fgrp-circle).

Each neighbourhood $U$ of $0$ holds a disc round $0$ of some radius $\varepsilon > 0$. The circle $C_n$ lies in the disc of radius $2/n$ round $0$, so $U$ holds $C_n$ for $n > 2 / \varepsilon$. Then $f_n$ is a loop in $U$ at $0$ that is not nullhomotopic in $W$. So $W$ is not semilocally simply connected at $0$, and @lem:covr-slsc-necessary shows that it has no simply connected covering space.
:::

So the earring is not a wedge of countably many circles: near $0$, a neighbourhood must hold all but finitely many circles.

## The universal cover

::: theorem thm:covr-universal (The universal cover)
Let $X$ be path-connected, locally path-connected and semilocally simply connected, and let $x_0 \in X$. Then $X$ has a simply connected covering space $p \colon \tilde{X} \to X$. A simply connected covering space of $X$ is unique up to isomorphism, and it covers each path-connected covering space of $X$.
:::

::: proof
The proof has four steps.

1. We define $\tilde{X}$ as a set of classes of paths, with a map $p$ onto $X$.
2. We give $\tilde{X}$ a topology by a basis.
3. We show that $p$ is a covering map.
4. We show that $\tilde{X}$ is simply connected, unique, and a cover of each path-connected covering space.

*The set.* Let $\tilde{X}$ be the set of the classes $[\gamma]$, rel $\partial I$, of the paths $\gamma$ in $X$ that start at $x_0$, and let $p[\gamma] = \gamma(1)$. A homotopy rel $\partial I$ does not move the end of a path, so $p$ is well defined. It is onto, since $X$ is path-connected.

*A basis of $X$.* Let $\mathcal{U}$ be the set of the path-connected open sets $U \subseteq X$ such that each loop in $U$ is nullhomotopic in $X$. A path-connected open subset of a set in $\mathcal{U}$ lies in $\mathcal{U}$. Let $A$ be open and $x \in A$. Let $U$ be a neighbourhood of $x$ as in @def:covr-slsc. Since $X$ is locally path-connected, there is a path-connected open set $V$ with $x \in V \subseteq U \cap A$. Each loop in $V$ at $x$ is nullhomotopic in $X$, and so is each loop in $V$ at each other point of $V$, by @thm:fgrp-basepoint with a path in $V$. So $V \in \mathcal{U}$, and $\mathcal{U}$ is a basis of the topology of $X$.

*A basis of $\tilde{X}$.* For $U \in \mathcal{U}$ and a path $\gamma$ from $x_0$ with $\gamma(1) \in U$, let
$$ U_{[\gamma]} = \{ [\gamma \cdot \eta] : \eta \text{ is a path in } U \text{ with } \eta(0) = \gamma(1) \} . $$ {#eq:covr-basic-set}
Three facts follow.

1. The map $p$ is a bijection from $U_{[\gamma]}$ onto $U$. It is onto, since $U$ is path-connected. Let $\eta$ and $\eta'$ be paths in $U$ from $\gamma(1)$ with the same end. The loop $\eta \cdot \bar{\eta}'$ lies in $U$, so it is nullhomotopic in $X$, and $\eta \simeq \eta'$ rel $\partial I$. Thus $[\gamma \cdot \eta] = [\gamma \cdot \eta']$.
2. If $[\gamma'] \in U_{[\gamma]}$, then $U_{[\gamma']} = U_{[\gamma]}$. Indeed, let $\gamma' \simeq \gamma \cdot \eta$ with $\eta$ in $U$. Then $[\gamma' \cdot \mu] = [\gamma \cdot (\eta \cdot \mu)]$ and $[\gamma \cdot \nu] = [\gamma' \cdot (\bar{\eta} \cdot \nu)]$ for paths $\mu$ and $\nu$ in $U$.
3. Let $[\gamma''] \in U_{[\gamma]} \cap V_{[\gamma']}$. Take $O \in \mathcal{U}$ with $\gamma''(1) \in O \subseteq U \cap V$. By fact 2, $O_{[\gamma'']} \subseteq U_{[\gamma'']} = U_{[\gamma]}$, and in the same way $O_{[\gamma'']} \subseteq V_{[\gamma']}$.

By fact 3, the sets $U_{[\gamma]}$ form a basis of a topology on $\tilde{X}$, and we give $\tilde{X}$ this topology.

*The map $p$ is a covering map.* Let $U \in \mathcal{U}$. The sets $V \in \mathcal{U}$ with $V \subseteq U$ form a basis of $U$. The sets $V_{[\gamma']}$ with such $V$ and $[\gamma'] \in U_{[\gamma]}$ lie in $U_{[\gamma]}$, by fact 2, and by fact 3 they form a basis of $U_{[\gamma]}$. The bijection $U_{[\gamma]} \to U$ of fact 1 maps $V_{[\gamma']}$ onto $V$, and the preimage of $V$ is the union of the sets $V_{[\gamma']}$ with $[\gamma'] \in U_{[\gamma]}$ and $\gamma'(1) \in V$. So the bijection and its inverse map open sets to open sets, and it is a homeomorphism. The preimage $p^{-1}(U)$ is the union of the sets $U_{[\gamma]}$ with $\gamma(1) \in U$. Two of them are equal or disjoint: a common point $[\gamma'']$ gives $U_{[\gamma]} = U_{[\gamma'']} = U_{[\gamma']}$, by fact 2. So $U$ is evenly covered, and $p$ is a covering map, since $\mathcal{U}$ covers $X$.

*The space $\tilde{X}$ is simply connected.* Let $\tilde{x}_0 = [c]$, the class of the constant path at $x_0$. For a path $\gamma$ from $x_0$ and $t \in I$, let $\gamma_t(s) = \gamma(t s)$. The path $\tilde{\gamma}(t) = [\gamma_t]$ in $\tilde{X}$ is continuous: if $\gamma$ maps an interval $J$ round $t_0$ into a set $U \in \mathcal{U}$, then for $t \in J$, $[\gamma_t]$ lies in $U_{[\gamma_{t_0}]}$, and there $\tilde{\gamma} = (p|_{U_{[\gamma_{t_0}]}})^{-1} \circ \gamma$. So $\tilde{\gamma}$ is the lift of $\gamma$ from $\tilde{x}_0$, and it ends at $[\gamma]$. This shows that $\tilde{X}$ is path-connected. If $\gamma$ is a loop and its lift $\tilde{\gamma}$ is a loop, then $[\gamma] = \tilde{\gamma}(1) = [c]$. By @prop:covr-injective, $p_* \pi_1(\tilde{X}, \tilde{x}_0)$ is trivial, and since $p_*$ is injective, $\tilde{X}$ is simply connected.

*Uniqueness.* Two simply connected covering spaces have the same subgroup $1$, so they are isomorphic by @prop:covr-isomorphic. Let $p' \colon (\tilde{X}', \tilde{x}_0') \to (X, x_0)$ be a path-connected covering map. The space $\tilde{X}$ is simply connected and locally path-connected, so $p$ has a lift $r \colon (\tilde{X}, \tilde{x}_0) \to (\tilde{X}', \tilde{x}_0')$ through $p'$, by @cor:covr-simply-connected-lift. The map $r$ is onto: for $x' \in \tilde{X}'$, take a path $\gamma$ from $\tilde{x}_0'$ to $x'$, and let $\tilde{\gamma}$ be the lift of $p' \circ \gamma$ to $\tilde{X}$ from $\tilde{x}_0$. Then $r \circ \tilde{\gamma}$ and $\gamma$ are lifts of $p' \circ \gamma$ through $p'$ from $\tilde{x}_0'$, so they are equal (@prop:covr-unique-lift), and $x' = r(\tilde{\gamma}(1))$.

The map $r$ is a covering map. Let $x' \in \tilde{X}'$. Since $X$ is locally path-connected, $p'(x')$ has a path-connected open neighbourhood $U$ that is evenly covered by $p$ and by $p'$. Let $V'$ be the sheet of $p'$ over $U$ that holds $x'$. Each sheet $V$ of $p$ over $U$ is path-connected, so $r(V)$ lies in one sheet of $p'$ over $U$. If this sheet is $V'$, then $p' \circ r = p$ gives $r|_V = (p'|_{V'})^{-1} \circ p|_V$, a homeomorphism of $V$ onto $V'$. So $r^{-1}(V')$ is the union of these sheets $V$, and $V'$ is evenly covered by $r$.
:::

The covering space of the theorem is the **universal cover** of $X$. For the circle it is the line, for the torus the plane, for $\mathbb{R}P^n$ with $n \ge 2$ the sphere $S^n$, and for the figure eight the tree $\Gamma$. By @thm:covr-deck-group, $\pi_1(X, x_0)$ is the deck group of the universal cover, so it acts on $\tilde{X}$, and by the proof of the theorem it acts by $\varphi_g [\gamma] = [g \cdot \gamma]$.

## The classification

::: theorem thm:covr-classification (Classification of covering spaces)
Let $X$ be path-connected, locally path-connected and semilocally simply connected, and let $x_0 \in X$.

1. For each subgroup $H$ of $\pi_1(X, x_0)$ there is a covering map $p_H \colon (X_H, \tilde{x}_H) \to (X, x_0)$ with $X_H$ path-connected and $p_{H*} \pi_1(X_H, \tilde{x}_H) = H$.
2. The rule $p \mapsto p_* \pi_1(\tilde{X}, \tilde{x}_0)$ is a bijection from the classes of the path-connected covering spaces $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$, up to isomorphisms that keep the basepoint, to the subgroups of $\pi_1(X, x_0)$.
3. Without basepoints, it is a bijection from the classes of the path-connected covering spaces up to isomorphism to the conjugacy classes of subgroups of $\pi_1(X, x_0)$.

The number of sheets of $X_H$ is the index of $H$, and $X_H$ is normal exactly when $H$ is normal.
:::

::: proof
Parts 2 and 3 follow from part 1 and @prop:covr-isomorphic, and the last claims follow from @prop:covr-sheets and @thm:covr-deck-group. We prove part 1 in three steps.

1. In the deck group of the universal cover, we take the group $D_H$ that matches $H$, and we show that it acts by a covering space action.
2. We show that the map $p_H \colon \tilde{X} / D_H \to X$ is a covering map.
3. We show that a loop lifts to a loop in $\tilde{X} / D_H$ exactly when its class lies in $H$.

Let $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$ be the universal cover, and for $[g] \in \pi_1(X, x_0)$ let $\varphi_g$ be the deck transformation with $\varphi_g(\tilde{x}_0) = \tilde{x}_0 \cdot [g]$, as in @thm:covr-deck-group. The set $D_H = \{ \varphi_h : [h] \in H \}$ is a group of deck transformations. Its action on $\tilde{X}$ is a covering space action. To see this, let $U$ be a path-connected evenly covered open set, and let $V$ be a sheet over $U$. The sheets over $U$ are the path components of $p^{-1}(U)$, and a deck transformation $\varphi$ maps the path-connected set $V$ into one of them, say $V'$. Since $p \circ \varphi = p$, the set $\varphi(V)$ maps onto $U$, and $p$ is injective on $V'$, so $\varphi(V) = V'$. If $\varphi(V) = V$, then for $v \in V$ the points $\varphi(v)$ and $v$ lie in $V$ and have the same image, so $\varphi(v) = v$ and $\varphi = \mathrm{id}$. So the sheets $\varphi(V)$, $\varphi \in D_H$, are pairwise disjoint.

Let $X_H = \tilde{X} / D_H$ with the quotient map $q$, a covering map by @thm:covr-orbit, and let $\tilde{x}_H = q(\tilde{x}_0)$. Since $p \circ \varphi = p$, the map $p$ factors as $p = p_H \circ q$ for a map $p_H \colon X_H \to X$, which is continuous by @thm:spq-quotient-universal. It is a covering map: for $U$ and $V$ as above, $p_H^{-1}(U)$ is the union of the sets $q(V')$ for the sheets $V'$ over $U$. Two of these sets are equal or disjoint, since $q(V') = q(V'')$ exactly when $V'' = \varphi(V')$ for some $\varphi \in D_H$. The map $q$ is injective, continuous and open on $V'$, and $p_H \circ q = p$ maps $V'$ homeomorphically onto $U$, so $p_H$ maps $q(V')$ homeomorphically onto $U$.

Let $f$ be a loop at $x_0$ and let $\tilde{f}$ be its lift to $\tilde{X}$ from $\tilde{x}_0$. Then $q \circ \tilde{f}$ is its lift to $X_H$ from $\tilde{x}_H$. It is a loop exactly when $\tilde{x}_0 \cdot [f] = \tilde{f}(1)$ lies in the orbit of $\tilde{x}_0$ under $D_H$, that is when $\tilde{x}_0 \cdot [f] = \tilde{x}_0 \cdot [h]$ for some $[h] \in H$. The stabilizer of $\tilde{x}_0$ is trivial, since $\tilde{X}$ is simply connected, so this means $[f] \in H$. By @prop:covr-injective, $p_{H*} \pi_1(X_H, \tilde{x}_H) = H$.
:::

The correspondence reverses the order. If $H_1 \subseteq H_2$, then the lifting criterion gives a map $X_{H_1} \to X_{H_2}$ over $X$, and the larger subgroup belongs to the smaller covering space. The subgroup $1$ belongs to the universal cover, and the whole group to $X$ itself. This is the pattern of the Galois correspondence of fields, and in both theories normal subgroups give the objects with the most symmetry. @fig:covr-galois shows the pattern for the circle.

::: figure fig:covr-galois {fig=g5-covr-galois width=0.9}
The classification for the circle. (a) Some subgroups of $\pi_1(S^1) = \mathbb{Z}$, with $0$ at the top and $\mathbb{Z}$ at the bottom, and a line for each inclusion with no subgroup of the list between. (b) The matching covering spaces: the line $\mathbb{R}$ for $0$, the circle with $z \mapsto z^n$ for $n \mathbb{Z}$, and $S^1$ itself for $\mathbb{Z}$. The line from $n \mathbb{Z}$ down to $d \mathbb{Z}$ for $d$ dividing $n$ is the map $z \mapsto z^{n/d}$.
:::

::: example ex:covr-classification-examples (Covering spaces of familiar spaces)
The subgroups of $\pi_1(S^1) = \mathbb{Z}$ are $0$ and $n \mathbb{Z}$ for $n \ge 1$. So each path-connected covering space of the circle is isomorphic to $\mathbb{R} \to S^1$ or to $z \mapsto z^n$. For $n \ge 2$, the group $\pi_1(\mathbb{R}P^n) = \mathbb{Z}/2$ has two subgroups, so $\mathbb{R}P^n$ has two path-connected covering spaces: itself and $S^n$. The subgroups of index $k$ in $\pi_1(T^2) = \mathbb{Z}^2$ are the sublattices of index $k$, and each of them gives a torus with a $k$-sheeted covering map to $T^2$. For instance the lattice spanned by $(2, 0)$ and $(0, 3)$ gives the map $(x, y) \mapsto (2 x, 3 y)$ of the plane, read on $\mathbb{R}^2 / \mathbb{Z}^2$, with $6$ sheets (@exr:covr-torus-six).
:::

::: check chk:covr-classification
1. Is the subspace $\{ (x, \sin(1/x)) : 0 < x \le 1 \} \cup (\{ 0 \} \times [-1, 1])$ of the plane semilocally simply connected? Is it locally path-connected?
2. How many path-connected covering spaces does the lens space $L(6, 1)$ have, up to isomorphism, and how many sheets has each?
3. In @fig:covr-galois, which covering space lies between the line and the map $z \mapsto z^2$, and what is its map to the circle for $z \mapsto z^2$?
:::
