---
title: Orientations
---

An orientation of a surface is a sense of rotation at each point that does not jump. This section states this with local homology, so that it makes sense for every manifold, with or without a smooth structure.

## Local orientations

Throughout, $M$ is a manifold of dimension $n \ge 1$ (@def:ury-manifold), and $R$ is a commutative ring with $1$. For $A \subseteq M$ write
$$ H_k(M \mid A; R) = H_k(M, M \setminus A; R) , $$
and $H_k(M \mid x; R)$ when $A = \{ x \}$. We drop $R$ when $R = \mathbb{Z}$. For $A \subseteq B$ the inclusion of pairs $(M, M \setminus B) \to (M, M \setminus A)$ gives a restriction $H_k(M \mid B) \to H_k(M \mid A)$. We write $\alpha_x$ for the image of a class $\alpha$ in $H_n(M \mid x)$.

By @prop:exc-manifold-local, $H_n(M \mid x) \cong \mathbb{Z}$ and $H_k(M \mid x) = 0$ for $k \ne n$. In $\mathbb{R}^n$ the boundary map is an isomorphism $H_n(\mathbb{R}^n \mid x) \to \tilde{H}_{n-1}(\mathbb{R}^n \setminus x)$, so a generator is a choice of generator of $H_{n-1}$ of a small sphere round $x$. For $n = 2$ it is a sense of rotation round $x$.

::: definition def:pdual-local-orientation (Local orientation) {lean="none: the definition uses local homology, which Mathlib does not have"}
A **local orientation** of $M$ at a point $x$ is a generator $\mu_x$ of the infinite cyclic group $H_n(M \mid x)$.
:::

To compare local orientations at nearby points, we use balls. A ball in $M$ is an open set $B = h^{-1}(D)$, where $h \colon U \to h(U)$ is a chart and $D$ is an open ball whose closure lies in $h(U)$. The balls form a basis of the topology of $M$.

::: lemma lem:pdual-convex (Convex sets) {lean="none: the statement uses relative homology, which Mathlib does not have"}
Let $K$ be a bounded convex subset of $\mathbb{R}^n$, and let $y \in K$. Then the restriction $H_k(\mathbb{R}^n \mid K; R) \to H_k(\mathbb{R}^n \mid y; R)$ is an isomorphism for every $k$. So $H_n(\mathbb{R}^n \mid K; R) \cong R$, and the other groups are $0$. The same holds in $M$ for a ball $B$ and a point $y \in B$.
:::

::: proof
Let $S$ be a sphere centred at $y$ with $K$ inside it. Push each point $z \ne y$ along the ray from $y$ through $z$ to the point of this ray on $S$. If $z \notin K$, the segment of this push misses $K$, since $K$ is convex and contains $y$. So $S$ is a deformation retract of $\mathbb{R}^n \setminus K$ and of $\mathbb{R}^n \setminus y$, and the inclusion $\mathbb{R}^n \setminus K \to \mathbb{R}^n \setminus y$ induces isomorphisms on homology. The five lemma (@prop:exc-five-lemma), applied to the sequences of the two pairs, gives the first statement, and @prop:exc-manifold-local gives the groups. For a ball, excision (@thm:exc-excision) replaces $M$ by the domain $U$ of its chart, and then $h$ replaces $U$ by an open set of $\mathbb{R}^n$, and that set by $\mathbb{R}^n$.
:::

So for a ball $B$ each generator $\mu_B$ of $H_n(M \mid B)$ gives a local orientation at each point of $B$ at once (@fig:pdual-local-orientation).

::: figure fig:pdual-local-orientation {fig=g5-pdual-local-orientation width=0.75}
Local orientations of a surface. A ball $B$ carries a generator $\mu_B$ of $H_2(M \mid B)$. Its images at the points $x$ and $y$ of $B$ are the local orientations $\mu_x$ and $\mu_y$, drawn as small circles with the same sense of rotation.
:::

::: definition def:pdual-orientation (Orientation) {lean="none: the definition uses local homology, which Mathlib does not have"}
A **homological orientation** of $M$, or an orientation for short, is a function $x \mapsto \mu_x$ that assigns a local orientation $\mu_x$ to each point $x$ and is locally consistent. This means that each point has a ball $B$ and a class $\mu_B \in H_n(M \mid B)$ with $(\mu_B)_y = \mu_y$ for all $y \in B$. The manifold is orientable if it has an orientation, and oriented once an orientation is chosen.
:::

The space $\mathbb{R}^n$ is orientable. Let $D_r$ be the open ball of radius $r$ about $0$. By @lem:pdual-convex the restrictions $H_n(\mathbb{R}^n \mid D_r) \to H_n(\mathbb{R}^n \mid D_s)$ for $s < r$ are isomorphisms. So a generator at $0$ gives compatible generators of all these groups, and their images give the local orientations. An open subset of an oriented manifold is oriented by the same local orientations, by excision.

## Coefficients in a ring

By the universal coefficient theorem for homology (@thm:coh-uct-homology), $H_n(M \mid x; R) \cong \mathbb{Z} \otimes R \cong R$. A generator of $R$ as an $R$-module is a unit of $R$.

::: definition def:pdual-r-orientation (Orientation with coefficients) {lean="none: the definition uses local homology, which Mathlib does not have"}
An **orientation with coefficients in a ring** $R$, or an $R$-orientation, is a function $x \mapsto \mu_x$ such that each $\mu_x$ generates $H_n(M \mid x; R)$ as an $R$-module. It must also be locally consistent as in @def:pdual-orientation.
:::

An orientation gives an $R$-orientation, by the map $\mathbb{Z} \to R$. For $R = \mathbb{Z}/2$ the condition on the generators is empty, since $1$ is the only unit.

::: proposition prop:pdual-z2-orientable (Every manifold is orientable over Z/2) {lean="none: the statement uses orientations, which this library has not defined yet"}
Each manifold has exactly one $\mathbb{Z}/2$-orientation.
:::

::: proof
Let $\mu_x$ be the nonzero element of $H_n(M \mid x; \mathbb{Z}/2) \cong \mathbb{Z}/2$. For a ball $B$, the group $H_n(M \mid B; \mathbb{Z}/2)$ is $\mathbb{Z}/2$, and by @lem:pdual-convex its nonzero element maps to $\mu_y$ for each $y \in B$. So $x \mapsto \mu_x$ is locally consistent. There is no other choice.
:::

## The orientation double cover

Let $\hat{M}$ be the set of pairs $(x, \mu_x)$, where $x \in M$ and $\mu_x$ is a local orientation at $x$, and let $p(x, \mu_x) = x$. For a ball $B$ and a generator $\mu_B$ of $H_n(M \mid B)$ let
$$ U(\mu_B) = \{ (y, (\mu_B)_y) : y \in B \} . $$
If $(y, \mu_y)$ lies in $U(\mu_B)$ and in $U(\mu_{B'})$, take a ball $B''$ about $y$ inside $B \cap B'$, and let $\mu_{B''}$ be the image of $\mu_B$. By @lem:pdual-convex the classes $\mu_{B''}$ and the image of $\mu_{B'}$ agree, since both map to $\mu_y$. So $U(\mu_{B''})$ lies in both sets, and the sets $U(\mu_B)$ are a basis of a topology on $\hat{M}$.

::: proposition prop:pdual-orientation-cover (The orientation double cover) {lean="none: the statement uses orientations, which this library has not defined yet"}
1. The map $p \colon \hat{M} \to M$ is a covering map with two sheets.
2. An orientation of $M$ is the same as a section of $p$, a map $s \colon M \to \hat{M}$ with $p \circ s = \mathrm{id}$.
3. Let $M$ be connected. Then $M$ is orientable exactly when $\hat{M}$ is not connected, and then $M$ has exactly two orientations.
4. If $M$ is connected and $\pi_1(M)$ has no subgroup of index $2$, then $M$ is orientable. In particular each simply connected manifold is orientable.
:::

::: proof
1. Over a ball $B$, the set $p^{-1}(B)$ is the union of $U(\mu_B)$ and $U(-\mu_B)$. They are disjoint, since $\mu_y \ne -\mu_y$ in $\mathbb{Z}$. The map $p$ is a bijection from each of them onto $B$. It maps the basic open sets inside $U(\mu_B)$ onto the balls inside $B$, so it is a homeomorphism onto $B$.
2. A function $s(x) = (x, \mu_x)$ is continuous at $x$ when $s$ maps a neighbourhood of $x$ into each basic set $U(\mu_B)$ that contains $s(x)$. This is the local consistency of @def:pdual-orientation.
3. An orientation $\mu$ gives the two disjoint open sets $s(M)$ and $(-s)(M)$, which cover $\hat{M}$. Conversely, let $W \subseteq \hat{M}$ be open, closed and neither empty nor all of $\hat{M}$. Over a ball $B$, the set $W$ contains all of $U(\mu_B)$ or none of it, since $B$ is connected. So the number of points of $W$ over $x$ is locally constant, hence constant on $M$. It is $1$, since $W$ is neither empty nor $\hat{M}$. Then $W$ is the image of a section. Two orientations agree on an open set and are opposite on an open set, so on a connected $M$ they are equal or opposite.
4. Suppose that $M$ is not orientable. Then $\hat{M}$ is connected by part 3, and it is locally path-connected, since $p$ is a local homeomorphism. So it is path-connected, and by @prop:covr-sheets the subgroup $p_* \pi_1(\hat{M})$ has index $2$ in $\pi_1(M)$.
:::

So $S^n$ is orientable for $n \ge 2$, and so is $\mathbb{C}P^n$, which is simply connected (Section 11.6). The open Möbius band is the standard example of the other case. A small circle with an arrow, moved once round the middle circle of the band, comes back with the opposite sense of rotation (@fig:pdual-orientation-cover). The band is a strip $[0, 1] \times (-1, 1)$ with $(0, t)$ glued to $(1, -t)$, and the map $t \mapsto -t$ is a reflection. Reflections have degree $-1$ by part 6 of @thm:cell-degree-properties, and this is the reversal of the sense of rotation. So the two points over a point of the middle circle are joined by a path in $\hat{M}$, and $\hat{M}$ is connected. Section 11.3 proves that $\mathbb{R}P^2$ and the Klein bottle are not orientable.

::: figure fig:pdual-orientation-cover {fig=g5-pdual-orientation-cover width=0.85}
The Möbius band as a strip whose ends are glued with a half turn. A local orientation at $x$, moved along the middle circle, comes back to $x$ as the opposite one. So the orientation double cover $\hat{M}$ is connected. It is an annulus that runs twice round the band.
:::

::: check chk:pdual-orientation
1. What are the two local orientations of $\mathbb{R}$ at a point $x$? Describe them with the boundary map to $\tilde{H}_0(\mathbb{R} \setminus x)$.
2. Why does each manifold with $\pi_1(M) \cong \mathbb{Z}/3$ have an orientation?
3. Let $M$ be a disjoint union of two circles. How many orientations does $M$ have, and how many components has $\hat{M}$?
:::
