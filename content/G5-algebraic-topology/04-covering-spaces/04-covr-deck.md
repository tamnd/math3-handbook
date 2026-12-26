---
title: Deck transformations and group actions
---

This section studies the symmetries of a covering space, such as the translations of $\mathbb{R}$ over $S^1$. Then it shows that a group that acts well on a simply connected space is the fundamental group of the orbit space.

## The deck group

In this section $p \colon \tilde{X} \to X$ is a covering map, $X$ is path-connected and locally path-connected, and $\tilde{X}$ is path-connected. We fix $x_0 \in X$ and $\tilde{x}_0 \in p^{-1}(x_0)$, and we write $H = p_* \pi_1(\tilde{X}, \tilde{x}_0)$.

::: definition def:covr-deck (Deck transformation)
A **deck transformation** of $p$ is a homeomorphism $\varphi \colon \tilde{X} \to \tilde{X}$ with $p \circ \varphi = p$. The deck transformations form a group under composition, the deck group $\operatorname{Deck}(\tilde{X})$.
:::

::: lean def:covr-deck
:::

A deck transformation is a lift of $p$ through $p$. So by @prop:covr-unique-lift, a deck transformation is fixed by the image of one point, and only the identity has a fixed point. If $\tilde{f}$ lifts $f$, then so does $\varphi \circ \tilde{f}$, so in terms of the action @eq:covr-fiber-action,
$$ \varphi(\tilde{x} \cdot [f]) = \varphi(\tilde{x}) \cdot [f] \quad \text{for } \tilde{x} \in p^{-1}(x_0), \ [f] \in \pi_1(X, x_0) . $$ {#eq:covr-deck-commutes}

::: example ex:covr-deck-examples (Deck groups)
For the line over the circle, the translations $x \mapsto x + n$ are deck transformations. Each deck transformation maps $0$ to some integer $n$, so it is the translation by $n$, and $\operatorname{Deck}(\mathbb{R}) \cong \mathbb{Z}$. For $z \mapsto z^n$ the deck group is the group of the rotations $z \mapsto \zeta z$ with $\zeta^n = 1$, a cyclic group of order $n$. For the plane over the torus it is the group $\mathbb{Z}^2$ of the integer translations, and for $S^n \to \mathbb{R}P^n$ it is $\{ \mathrm{id}, -\mathrm{id} \}$. For the tree over the figure eight, each $g \in F_2$ gives a deck transformation. It sends the edge from $w$ to $w a$ to the edge from $g w$ to $g w a$, and the same for $b$, and the deck group is $F_2$.
:::

In each of these examples the deck group acts transitively on each fiber. This does not always hold.

::: definition def:covr-normal (Normal covering space)
The covering space $\tilde{X}$ is a **normal covering space** of $X$ when $\operatorname{Deck}(\tilde{X})$ acts transitively on each fiber of $p$.
:::

::: lean def:covr-normal
:::

Some books say regular covering. Since deck transformations map lifts of paths to lifts of paths, it is enough that the deck group acts transitively on one fiber. Recall from A3 the normalizer $N(H) = \{ g : g H g^{-1} = H \}$ of a subgroup $H$ (@def:act-centralizer). It is the largest subgroup of $\pi_1(X, x_0)$ in which $H$ is normal.

::: theorem thm:covr-deck-group (The deck group) {lean="none: Mathlib has the deck group, but not its description by the normalizer"}
Let $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$ be as above, with $H = p_* \pi_1(\tilde{X}, \tilde{x}_0)$, and let $N(H)$ be the normalizer of $H$ in $\pi_1(X, x_0)$.

1. The covering space is normal if and only if $H$ is a normal subgroup of $\pi_1(X, x_0)$.
2. For $[g] \in N(H)$, let $\varphi_g$ be the deck transformation with $\varphi_g(\tilde{x}_0) = \tilde{x}_0 \cdot [g]$. The map $[g] \mapsto \varphi_g$ is a surjective homomorphism $N(H) \to \operatorname{Deck}(\tilde{X})$ with kernel $H$. So
$$ \operatorname{Deck}(\tilde{X}) \cong N(H) / H . $$ {#eq:covr-deck-group}

If $\tilde{X}$ is normal, then $\operatorname{Deck}(\tilde{X}) \cong \pi_1(X, x_0) / H$. If $\tilde{X}$ is simply connected, then $\operatorname{Deck}(\tilde{X}) \cong \pi_1(X, x_0)$.
:::

::: proof
Each point of the fiber over $x_0$ is $\tilde{x}_1 = \tilde{x}_0 \cdot [g]$ for some loop $g$, by the proof of @prop:covr-sheets. A deck transformation with $\tilde{x}_0 \mapsto \tilde{x}_1$ is an isomorphism of the covering space with itself that moves the basepoint $\tilde{x}_0$ to $\tilde{x}_1$. By @prop:covr-isomorphic it exists if and only if $p_* \pi_1(\tilde{X}, \tilde{x}_1) = H$. By @lem:covr-conjugate this means $[g]^{-1} H [g] = H$, that is $[g] \in N(H)$. So $\varphi_g$ exists exactly for $[g] \in N(H)$, and it is unique.

1. The covering space is normal exactly when $\varphi_g$ exists for all $[g]$, that is when $N(H) = \pi_1(X, x_0)$. This means that $H$ is normal.

2. For $[g], [h] \in N(H)$, by @eq:covr-deck-commutes,
$$ \varphi_g \varphi_h (\tilde{x}_0) = \varphi_g(\tilde{x}_0 \cdot [h]) = \varphi_g(\tilde{x}_0) \cdot [h] = \tilde{x}_0 \cdot [g] [h] . $$
So $\varphi_g \varphi_h$ and $\varphi_{gh}$ agree at $\tilde{x}_0$, and they are equal. The map is onto: a deck transformation $\varphi$ maps $\tilde{x}_0$ to some $\tilde{x}_0 \cdot [g]$, and then $[g] \in N(H)$ and $\varphi = \varphi_g$. Its kernel is the set of the $[g]$ with $\tilde{x}_0 \cdot [g] = \tilde{x}_0$, which is $H$ by @prop:covr-injective. The isomorphism @eq:covr-deck-group follows from the first isomorphism theorem (@thm:hom-first-isomorphism). If $H$ is normal, then $N(H)$ is the whole group, and if $\tilde{X}$ is simply connected, then $H$ is trivial.
:::

The fundamental group acts on the fiber from the right, and the deck group acts from the left. The isomorphism of the theorem turns one action into the other: $\varphi_g(\tilde{x}_0) = \tilde{x}_0 \cdot [g]$.

## Covering space actions

Now we start from a group $G$ that acts on a space $Y$ by homeomorphisms (@def:act-action), with the quotient map $q \colon Y \to Y / G$ of @def:spq-orbit-space.

::: definition def:covr-action (Covering space action)
Let a group $G$ act on a space $Y$ by homeomorphisms. The action is a **covering space action** when each point $y \in Y$ has an open neighbourhood $V$ such that the sets $g V$, $g \in G$, are pairwise disjoint.
:::

::: lean def:covr-action
:::

Since $g V \cap h V = g (V \cap g^{-1} h V)$, it is enough that $V \cap g V$ is empty for each $g \ne 1$. A covering space action is free: $g y = y$ forces $g = 1$. Some books say properly discontinuous action, but this name has other meanings.

::: lemma lem:covr-finite-free (Free actions of finite groups) {lean="none: this library has not stated it yet"}
A free action of a finite group $G$ on a Hausdorff space $Y$ is a covering space action.
:::

::: proof
Let $y \in Y$ and let $G = \{ g_1, \dots, g_k \}$. The points $g_1 y, \dots, g_k y$ are distinct, since the action is free. Since $Y$ is Hausdorff, there are pairwise disjoint open sets $W_i$ with $g_i y \in W_i$: separate each pair, and take for $W_i$ the intersection of the $k - 1$ sets round $g_i y$. Let $V = g_1^{-1} W_1 \cap \dots \cap g_k^{-1} W_k$. It is an open neighbourhood of $y$, and $g_i V \subseteq W_i$, so the sets $g_i V$ are pairwise disjoint.
:::

::: theorem thm:covr-orbit (Orbit spaces of covering space actions) {lean="none: this library has the covering map of part 1 and part 3, but not the normality and the deck group of part 1, and not part 2"}
Let a group $G$ act on a space $Y$ by a covering space action, and let $q \colon Y \to Y / G$ be the quotient map.

1. The map $q$ is a covering map. If $Y$ is path-connected, it is a normal covering map, and its deck group is $G$.
2. If $Y$ is path-connected and locally path-connected, then $G \cong \pi_1(Y / G) / q_* \pi_1(Y)$.
3. If $Y$ is simply connected and locally path-connected, then $\pi_1(Y / G) \cong G$.
:::

::: proof
1. The map $q$ is continuous and open (@prop:spq-orbit-open). Let $y \in Y$, let $V$ be as in @def:covr-action, and let $U = q(V)$, an open set. Its preimage $q^{-1}(U)$ is the union of the sets $g V$, which are open and pairwise disjoint. The map $q$ is continuous and open on $g V$, and it maps $g V$ onto $U$. It is injective on $g V$: if $q(g v) = q(g v')$ with $v, v' \in V$, then $g v' = h g v$ for some $h \in G$, so $g v'$ lies in $g V \cap h g V$, and thus $h g = g$ and $v = v'$. So $q$ maps each $g V$ homeomorphically onto $U$, and $U$ is evenly covered.

Each $g \in G$ is a homeomorphism of $Y$ with $q \circ g = q$, so a deck transformation. The fibers of $q$ are the orbits, so $G$ acts transitively on each fiber, and $q$ is normal. Let $Y$ be path-connected and let $\varphi$ be a deck transformation. Fix $y_0 \in Y$. Then $\varphi(y_0)$ lies in the orbit of $y_0$, so $\varphi(y_0) = g y_0$ for some $g$. The deck transformations $\varphi$ and $g$ agree at $y_0$, so $\varphi = g$. The action is free, so distinct elements of $G$ give distinct deck transformations, and $G = \operatorname{Deck}(Y)$.

2. The orbit space is path-connected, as the image of $Y$. It is locally path-connected, since $q$ is a local homeomorphism and open. By part 1 and @thm:covr-deck-group, $G = \operatorname{Deck}(Y) \cong \pi_1(Y / G) / q_* \pi_1(Y)$.

3. If $Y$ is simply connected, then $q_* \pi_1(Y)$ is trivial.
:::

The isomorphism of part 3 sends the class of a loop $f$ at $q(y_0)$ to the element $g$ with $g y_0 = \tilde{f}(1)$, where $\tilde{f}$ is the lift of $f$ from $y_0$.

::: corollary cor:covr-rpn (The group of projective space) {lean="none: the proof needs that the spheres are simply connected, which this library has not stated yet"}
For $n \ge 2$, $\pi_1(\mathbb{R}P^n) \cong \mathbb{Z}/2$. The generator is the class of the image of a path in $S^n$ from a point to its antipode.
:::

::: proof
The group $\{ 1, -1 \}$ acts freely on the Hausdorff space $S^n$, so by @lem:covr-finite-free it is a covering space action. The sphere $S^n$ is simply connected for $n \ge 2$ (@prop:fgrp-sphere) and locally path-connected. By @thm:covr-orbit, $\pi_1(\mathbb{R}P^n) \cong \{ 1, -1 \} \cong \mathbb{Z}/2$. The image of a path from $x$ to $-x$ is a loop whose lift from $x$ ends at $-x$, so it maps to $-1$.
:::

This proves the claim of G2 that $\pi_1(\mathbb{R}P^2)$ has order $2$, and it agrees with @prop:svk-surfaces. For $n = 1$ it fails, since $S^1$ is not simply connected.

## The Klein bottle and the lens spaces

::: example ex:covr-klein (The Klein bottle as an orbit space)
Let $a$ and $b$ be the maps of the plane
$$ a(x, y) = (x + 1, y) , \qquad b(x, y) = (-x, y + 1) , $$ {#eq:covr-klein-maps}
and let $G$ be the group of homeomorphisms that they generate. A short computation gives $b a b^{-1} = a^{-1}$, and
$$ a^m b^n (x, y) = ((-1)^n x + m, y + n) \quad \text{for } m, n \in \mathbb{Z} . $$
The relation lets us move each $b^{\pm 1}$ in a word to the right of each $a^{\pm 1}$, so each element of $G$ is some $a^m b^n$, and these maps are distinct. Each $g \ne 1$ in $G$ moves each point by a distance at least $1$: if $n \ne 0$ it changes $y$ by $n$, and if $n = 0$ it changes $x$ by $m \ne 0$. So for an open disc $V$ of radius $\frac12$, the disc $g V$ does not meet $V$, and the action is a covering space action.

The unit square $[0, 1]^2$ meets each orbit, and only at its edges does it meet an orbit more than once. The map $a$ glues $(0, y)$ to $(1, y)$, and $a b$ glues $(x, 0)$ to $(1 - x, 1)$. These are the identifications of the Klein bottle $K$, so $\mathbb{R}^2 / G \cong K$, and @thm:covr-orbit gives $\pi_1(K) \cong G$. The relation $b a b^{-1} = a^{-1}$ is the relation $a b a b^{-1} = 1$ of @prop:svk-surfaces.
:::

Let $m \ge 2$ and let $r$ be an integer prime to $m$. Put $\zeta = e^{2 \pi i / m}$, and view $S^3$ as the set of the pairs $(z_1, z_2) \in \mathbb{C}^2$ with $|z_1|^2 + |z_2|^2 = 1$. The cyclic group $\mathbb{Z}/m$ acts on $S^3$ by
$$ k \cdot (z_1, z_2) = (\zeta^k z_1, \zeta^{k r} z_2) . $$ {#eq:covr-lens-action}
The orbit space $L(m, r) = S^3 / (\mathbb{Z}/m)$ is the **lens space**. For $m = 2$ and $r = 1$ the action is $x \mapsto -x$, and $L(2, 1) = \mathbb{R}P^3$.

::: proposition prop:covr-lens (The group of a lens space) {lean="none: the proof needs that the spheres are simply connected, which this library has not stated yet"}
The action @eq:covr-lens-action is a covering space action, and $\pi_1(L(m, r)) \cong \mathbb{Z}/m$.
:::

::: proof
Let $k \cdot (z_1, z_2) = (z_1, z_2)$. One of $z_1$ and $z_2$ is not $0$. If $z_1 \ne 0$, then $\zeta^k = 1$, so $m$ divides $k$. If $z_2 \ne 0$, then $\zeta^{k r} = 1$, so $m$ divides $k r$, and since $r$ is prime to $m$, $m$ divides $k$. So the action is free. The group is finite and $S^3$ is Hausdorff, so the action is a covering space action (@lem:covr-finite-free). The sphere $S^3$ is simply connected and locally path-connected, and @thm:covr-orbit gives $\pi_1(L(m, r)) \cong \mathbb{Z}/m$.
:::

The lens spaces $L(m, r)$ for a fixed $m$ have the same fundamental group, but they need not be homeomorphic. For instance $L(7, 1)$ and $L(7, 2)$ are homotopy equivalent but not homeomorphic [@reidemeister1935].

::: check chk:covr-deck
1. Find the deck transformation $\varphi_g$ of the plane over the torus for the class $g = (2, -1)$ in $\pi_1(T^2) \cong \mathbb{Z}^2$.
2. Let $G = \mathbb{Z}$ act on $\mathbb{R}$ by $n \cdot x = 2^n x$. Is this a covering space action? What about the same action on $(0, \infty)$?
3. Which element of $\mathbb{Z}/m$ does the loop $t \mapsto (e^{2 \pi i t / m}, 0)$, read in $L(m, r)$, give under the isomorphism of @prop:covr-lens?
:::
