---
title: Solutions
---

## Check yourself

::: answer chk:tcpt-covers
1. Both are compact. The Sierpiński space is finite. In the cofinite topology each subset is compact, as shown in the text.
2. The sets $(n - 1/2, n + 1/2)$ with $n \in \mathbb{Z}$ are open and cover $\mathbb{Z}$, and each of them holds one integer. No finite part of them covers $\mathbb{Z}$.
3. Each finite part of the family has the intersection $F_n$ for its largest index $n$, and $F_n$ is not empty. So the family has the finite intersection property, and @thm:tcpt-fip gives a common point.
:::

::: answer chk:tcpt-hausdorff
1. The space $\mathbb{Q}$ is a metric space, so it is a Hausdorff space. The Sierpiński space is not: the only open set about $0$ is the whole space. In the cocountable topology on $\mathbb{R}$ two nonempty open sets have countable complements, so they meet, and the space is not a Hausdorff space.
2. The map $t \mapsto q(t, 1)$ is continuous on $[-1, 1]$, so $K$ is compact by @thm:tcpt-image. Each neighbourhood of $0_2$ holds $q(t, 2) = q(t, 1)$ for small $t \ne 0$, and so meets $K$. But $0_2 \notin K$.
3. The map $t \mapsto (\cos 2\pi t, \sin 2\pi t)$. The space $[0, 1)$ is not compact, and the inverse map is not continuous at $(1, 0)$.
:::

::: answer chk:tcpt-products
1. The circle $S^1$ is closed and bounded in $\mathbb{R}^2$, so it is compact, and so is $[0, 1]$. Apply @thm:tcpt-finite-product.
2. The set $[0, 1] \times \mathbb{R}$ is not compact, since it is not bounded. The second set is closed, and it lies in the square $[-1, 1]^2$, so it is compact.
3. Let $C \subseteq X \times Y$ be closed, and let $y \notin \pi(C)$, where $\pi$ is the projection to $Y$. Then the open set $(X \times Y) \setminus C$ contains $X \times \{ y \}$. The tube lemma, with the roles of the factors exchanged, gives an open $W \ni y$ with $X \times W$ disjoint from $C$. So $W$ misses $\pi(C)$, and $\pi(C)$ is closed.
:::

::: answer chk:tcpt-variants
1. Let $F$ be closed in a countably compact space $X$, and let $U_1, U_2, \dots$ be open sets of $X$ that cover $F$. Add $X \setminus F$, and take a finite subcover of $X$.
2. With the discrete topology, no: the set $\mathbb{N}$ has no limit point. With the cofinite topology, yes: each point is a limit point of each infinite set, since an open set about it misses only finitely many points.
3. Each open set about $\omega_1$ contains an interval $(\alpha, \omega_1]$, which holds countable ordinals, so $\omega_1$ is a limit point. A sequence $(\alpha_n)$ of countable ordinals has a countable supremum $\gamma$, as in the proof of @prop:tcpt-omega-one. Then $(\gamma, \omega_1]$ is an open set about $\omega_1$ that holds no term.
:::

::: answer chk:tcpt-local
1. Yes. A point $x \in [0, 1)$ has the open set $[0, (x + 1)/2)$ of the subspace inside the compact set $[0, (x + 1)/2]$, and the point $2$ is isolated.
2. It is homeomorphic to $[0, 1]$, with $\infty \mapsto 1$, by part 3 of @thm:tcpt-one-point. @exr:tcpt-interval-circle asks for the details.
3. Two numbers $m$ and $n$ have the open sets $\{ m \}$ and $\{ n \}$. A number $n$ and the point $\infty$ have the open sets $\{ n \}$ and $\mathbb{N}^* \setminus \{ n \}$; the second is open, since $\{ n \}$ is closed and compact.
:::

::: answer chk:tcpt-proper
1. The first is proper: the preimage of a compact set $K \subseteq [0, R]$ is a closed subset of the disc of radius $\sqrt{R}$. The second is not: the preimage of $\{ 0 \}$ is a line.
2. If $f \colon X \to Y$ and $g \colon Y \to Z$ are proper and $K \subseteq Z$ is compact, then $(g \circ f)^{-1}(K) = f^{-1}(g^{-1}(K))$, and $g^{-1}(K)$ is compact.
3. The preimage of $K$ under a homeomorphism $h$ is the image of $K$ under the continuous map $h^{-1}$, so it is compact by @thm:tcpt-image.
:::

## Exercises

::: solution exr:tcpt-which
1. Compact, since a finite space has finitely many open sets.
2. Not compact: it is not closed in $\mathbb{R}^2$, and a compact subset of a Hausdorff space is closed.
3. Compact: it is closed and bounded in $\mathbb{R}^3$.
4. Not compact. If the set is countable, then the topology is discrete. If it is uncountable, take distinct points $a_1, a_2, \dots$ and let $U_n$ be the complement of the set of all $a_m$ with $m \ne n$. These sets are open and cover the space, and $a_n$ lies only in $U_n$.
5. Not compact, as shown in @sec:tcpt-covers.
6. Compact. An open set about $0$ in the Sorgenfrey line contains an interval $[0, \varepsilon)$, so it holds all but finitely many of the points $1/n$; finitely many more open sets hold the rest.
7. Compact, since each subset of a cofinite space is compact.
:::

::: solution exr:tcpt-no-subcover
For $\mathbb{R}$, the intervals $(-n, n)$. For the open disc, the discs of radius $1 - 1/n$ about $0$. For $\mathbb{Q} \cap [0, 1]$, the sets of the points $q$ with $|q - 1/\sqrt{2}| > 1/n$: their union is the whole set, since $1/\sqrt{2}$ is irrational, and each finite union misses the rationals near $1/\sqrt{2}$. For $[0, \omega_1)$, the sets $[0, \alpha)$ with $\alpha < \omega_1$.
:::

::: solution exr:tcpt-interval-circle
The space $(0, 1)$ is locally compact and Hausdorff. The map $t \mapsto (\cos 2\pi t, \sin 2\pi t)$ is a homeomorphism from $(0, 1)$ onto $S^1 \setminus \{ (1, 0) \}$: it is a continuous bijection, and its inverse is continuous, since it is given by an argument function with values in $(0, 1)$. The circle is compact and Hausdorff, so part 3 of @thm:tcpt-one-point gives $(0, 1)^* \cong S^1$. In the same way, the identity of $[0, 1)$ is a homeomorphism onto $[0, 1] \setminus \{ 1 \}$, so $[0, 1)^* \cong [0, 1]$.
:::

::: solution exr:tcpt-tube-proof
The sets $V_y$ cover $Y$, so finitely many of them, $V_{y_1}, \dots, V_{y_k}$, cover $Y$. Let $W = U_{y_1} \cap \dots \cap U_{y_k}$, an open set about $x$. Let $(a, b) \in W \times Y$. Then $b \in V_{y_i}$ for some $i$, and $a \in U_{y_i}$, so $(a, b) \in U_{y_i} \times V_{y_i} \subseteq N$. Hence $W \times Y \subseteq N$.
:::

::: solution exr:tcpt-two-compact
For each $y \in L$, @thm:tcpt-compact-closed gives disjoint open sets $U_y \supseteq K$ and $V_y \ni y$. Finitely many sets $V_{y_1}, \dots, V_{y_k}$ cover $L$. Let $V$ be their union and $U = U_{y_1} \cap \dots \cap U_{y_k}$.
:::

::: solution exr:tcpt-intersection
1. Both sets are closed, so their intersection $C$ is closed. It is a closed subset of the compact set $K$, so it is compact by @thm:tcpt-closed-subset, applied in the subspace $K$.
2. Let $K_i = q([-1, 1] \times \{ i \})$ for $i = 1, 2$. Both are compact as continuous images of $[-1, 1]$. Their intersection is $q(([-1, 0) \cup (0, 1]) \times \{ 1 \})$, which is homeomorphic to $[-1, 0) \cup (0, 1]$ and is not compact.
:::

::: solution exr:tcpt-order-max
Suppose that $f(X)$ has no largest element. Then each $x \in X$ has a $y \in f(X)$ with $f(x) < y$, so the open sets $f^{-1}((-\infty, y))$ with $y \in f(X)$ cover $X$. Finitely many of them cover $X$, for $y_1, \dots, y_n$. Let $y_j$ be the largest of these. Then $f(x) < y_j$ for each $x$, which fails for a point $x$ with $f(x) = y_j$.
:::

::: solution exr:tcpt-product-factors
The projection $X \times Y \to X$ is continuous and onto, so $X$ is compact by @thm:tcpt-image. The closed map property is @chk:tcpt-products, part 3, with the factors exchanged. The hyperbola $\{ (x, y) : x y = 1 \}$ is closed, and its projection to the first factor is $\mathbb{R} \setminus \{ 0 \}$, which is not closed.
:::

::: solution exr:tcpt-lean
```lean
example {X : Type*} [TopologicalSpace X] [CompactSpace X] (s : Set X) (hs : IsClosed s) :
    IsCompact s :=
  hs.isCompact

example {X : Type*} [TopologicalSpace X] [T2Space X] (s : Set X) (hs : IsCompact s) :
    IsClosed s :=
  hs.isClosed
```
:::

::: solution exr:tcpt-omega-one-closed
1. Let $B$ be the set of the ordinals $\beta \le \omega_1$ such that finitely many sets of $\mathcal{U}$ cover $[\beta, \omega_1]$. A set of $\mathcal{U}$ holds $\omega_1$, and it contains an interval $(\alpha, \omega_1]$, so $\alpha + 1 \in B$. Let $\beta$ be the least element of $B$, and suppose $\beta > 0$. A set $U \in \mathcal{U}$ holds $\beta$. If $\beta$ is a limit ordinal, then $U$ contains an interval $(\alpha, \beta]$ with $\alpha < \beta$, and then $\alpha + 1 < \beta$ lies in $B$. If $\beta = \alpha + 1$, then a set of $\mathcal{U}$ holds $\alpha$, and $\alpha \in B$. Both cases contradict the choice of $\beta$, so $\beta = 0$.
2. The space $[0, \omega_1]$ is compact, its order topology is Hausdorff, and $[0, \omega_1)$ is the subspace without the point $\omega_1$. Part 3 of @thm:tcpt-one-point applies, since $[0, \omega_1)$ is locally compact. Each point $\alpha$ lies in the open set $[0, \alpha + 1)$, which is inside the compact set $[0, \alpha]$ by part 1 applied to $\alpha$ in place of $\omega_1$.
3. A sequence in $[0, \omega_1]$ either takes the value $\omega_1$ infinitely often, and then has a constant subsequence, or it has a subsequence in $[0, \omega_1)$, which has a convergent subsequence by @prop:tcpt-omega-one.
:::

::: solution exr:tcpt-q-star
Part 1 of @thm:tcpt-one-point shows that $\mathbb{Q}^*$ is compact. Let $U$ be an open set about $0$ and $\mathbb{Q}^* \setminus K$ an open set about $\infty$, with $K$ compact. A compact subset of $\mathbb{Q}$ has empty interior in $\mathbb{Q}$, by the argument in @sec:tcpt-local. So $U \not\subseteq K$, and the two open sets meet. Part 2 of the proof fails, since $0$ has no compact neighbourhood.
:::

::: solution exr:tcpt-closed-fibres
The set $X \setminus U_y$ is closed, so $f(X \setminus U_y)$ is closed, and $V_y$ is open. It holds $y$, since $f^{-1}(y) \subseteq U_y$. Also $f^{-1}(V_y) \subseteq U_y$. Finitely many sets $V_{y_1}, \dots, V_{y_k}$ cover $K$. Then $f^{-1}(K)$ lies in $U_{y_1} \cup \dots \cup U_{y_k}$, a finite union of sets of $\mathcal{U}$.
:::

::: solution exr:tcpt-compact-nbhds
Take $U$ open and $K$ compact with $x \in U \subseteq K$. The set $K$ is a compact Hausdorff space, and the point $x$ and the set $K \setminus (U \cap W)$ are disjoint. The second set is closed in $K$, so compact. By @thm:tcpt-compact-closed in $K$ there are disjoint sets $A \ni x$ and $B \supseteq K \setminus (U \cap W)$, open in $K$. Let $V = A \cap U \cap W$, which is open in $X$. Its closure lies in $K$, since $K$ is closed, and it misses $B$, since $K \setminus B$ is closed in $K$ and holds $A$. So $\overline{V} \subseteq K \setminus B \subseteq U \cap W \subseteq W$, and $\overline{V}$ is compact as a closed subset of $K$.
:::

::: solution exr:tcpt-not-sequential
Let $S = \{ n_2, n_4, n_6, \dots \}$. Then $x_{n_k}(S) = 1$ for even $k$ and $x_{n_k}(S) = 0$ for odd $k$, since the indices $n_k$ are distinct. The projection to the coordinate $S$ is continuous, so if $x_{n_k} \to x$, then $x_{n_k}(S) \to x(S)$ in the discrete space $\{ 0, 1 \}$. But this sequence takes both values infinitely often, so it does not converge.
:::

::: solution exr:tcpt-bicompact
The paper uses the word bicompact for each open cover having a finite subcover. A bicompact space is limit point compact by @thm:tcpt-variants. Conversely, let $X$ be a Hausdorff space with a countable basis $\mathcal{B}$ that is limit point compact, and let $\mathcal{U}$ be an open cover. For each $B \in \mathcal{B}$ that lies in some set of $\mathcal{U}$, choose one such set. The chosen sets form a countable subcover, since each point $x \in U \in \mathcal{U}$ has a basic set $B$ with $x \in B \subseteq U$. By part 3 of @thm:tcpt-variants, $X$ is countably compact, so this countable cover has a finite subcover.
:::

::: solution exr:tcpt-alexandroff
The space $X$ is a subspace of the metric space $X^*$, so it is metrizable. Each $x \in X$ has $d(x, \infty) > 0$, so it lies in some $K_n$. The set $K_n$ is closed in $X^*$, since $d(\cdot, \infty)$ is continuous, so it is compact. An uncountable discrete space is locally compact and metrizable. Its one-point compactification is compact, and it has uncountably many isolated points, so it is not separable; but a compact metric space is separable (@prop:cpt-separable). So it is not metrizable.
:::
