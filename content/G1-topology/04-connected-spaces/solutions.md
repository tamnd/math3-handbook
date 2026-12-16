---
title: Solutions
---

## Check yourself

::: answer chk:tcon-connected
1. The first is discrete, and $\{ 0 \}$ is clopen, so it is not connected. The second is the Sierpiński space with its points renamed, and it is connected: its only nonempty proper open set $\{ 0 \}$ is not closed.
2. The set $f(X)$ is connected by @thm:tcon-image, and the connected subsets of $\mathbb{R}$ are the intervals.
3. Each circle is connected, as a continuous image of $[0, 1]$, and the two circles have a common point. Apply @thm:tcon-union.
:::

::: answer chk:tcon-products
1. Both factors are connected, so the product is connected by @thm:tcon-products.
2. No, when $X$ is not empty. The sets $X \times \{ a \}$ and $X \times \{ b \}$ form a separation.
3. A basic open set of the product topology restricts finitely many coordinates, and a sequence that agrees with a given point on them and is $0$ after them lies in it. In the box topology the box $\prod_n (1, 2)$ holds no such sequence.
:::

::: answer chk:tcon-components
1. The components are $[0, 1]$, $(2, 3)$ and $\{ 4 \}$, the largest intervals in the set.
2. The set $\{ 1, 2 \}$ is clopen, and as a subspace it has the open sets $\varnothing$, $\{ 1 \}$, $\{ 1, 2 \}$, so it is connected. The components are $\{ 1, 2 \}$ and $\{ 3 \}$.
3. Let $h \colon X \to Y$ be a homeomorphism and $C$ a component of $X$. Then $h(C)$ is connected, so it lies in a component $D$. The set $h^{-1}(D)$ is connected and contains $C$, so it is $C$, and $h(C) = D$.
:::

::: answer chk:tcon-paths
1. The map $t \mapsto (\cos 2\pi t, \sin 2\pi t)$ is a continuous surjection from $[0, 1]$ onto $S^1$, so $S^1$ is path-connected by @thm:tcon-paths.
2. The union of the axes is path-connected, through the origin. The union of the open half lines is not connected: each half line is the trace of an open half plane, so the two form a separation.
3. A path in a discrete space is constant, since its image is connected and the components are points.
:::

::: answer chk:tcon-local
1. No. Each open set about $0$ holds points $1/n$, and a set of the subspace that holds $0$ and some $1/n$ is not connected, since $\{ 1/n \}$ is clopen in it.
2. A connected subset of $\mathbb{Q}$ has at most one point, since between two rationals there is an irrational $c$, and the sets on the two sides of $c$ separate them. A nonempty open set of $\mathbb{Q}$ is infinite, so it is not connected.
3. The space $X$ is open in itself, so its components are its path components by @thm:tcon-open-path-connected. There is one component, so there is one path component.
:::

::: answer chk:tcon-invariants
1. Removing $0$ leaves $[0, 1)$ connected. Removing any point of $(0, 1)$ leaves two components. A homeomorphism would send $0$ to a point whose removal leaves one component.
2. The letter L, a bent segment, has cut points. The letter O, a circle, has none.
3. Each point of $\mathbb{R}$ is a cut point, and $0$ is not a cut point of $[0, 1]$.
:::

## Exercises

::: solution exr:tcon-plane-sets
1. Path-connected. A point with $x$ rational lies on the vertical line through it, and a point with $y$ rational on the horizontal line. These lines lie in the set, and each vertical line with $x$ rational meets each horizontal line with $y$ rational.
2. Not connected: the vertical line $x = \sqrt{2}$ separates it.
3. Not connected: the two open discs are disjoint, open and not empty.
4. Path-connected: the segment from a point of either disc to $(1, 0)$ lies in the disc, except for its end.
:::

::: solution exr:tcon-q-cantor
1. By @chk:tcon-local, the connected subsets of $\mathbb{Q}$ are points. For the quasi-components, the set $\mathbb{Q} \cap (-\infty, c)$ with $c$ irrational is clopen, so any two rationals lie in different clopen sets.
2. Two points $x < y$ of the Cantor set lie in different intervals of some step of its construction. The points of the Cantor set in one of these intervals form a clopen set.
:::

::: solution exr:tcon-sorgenfrey
The set $[a, b)$ is a basic open set, and its complement $(-\infty, a) \cup [b, \infty)$ is a union of basic sets. For $x < y$, the set $[x, y)$ is clopen and holds $x$ and not $y$, so no connected set holds both. The line is not locally connected, since an open set about $x$ holds some $[x, y)$, which is not connected.
:::

::: solution exr:tcon-union-proof
Let $B_n = A_1 \cup \dots \cup A_n$. If $B_n$ is connected, then $B_n$ and $A_{n + 1}$ are connected and meet, so $B_{n+1}$ is connected by part 1. All the sets $B_n$ contain $A_1$. If $A_1$ is empty, then so is the whole union. Otherwise they have a common point, and part 1 shows that $\bigcup_n B_n$ is connected.
:::

::: solution exr:tcon-cofinite
1. Two nonempty open sets have finite complements, so they meet, since $X$ is infinite. So $X$ has no separation. The subspace topology on an infinite subset is again the cofinite topology.
2. The set $\mathbb{N}$ with the cofinite topology is countable and connected, and so is the Sierpiński space.
:::

::: solution exr:tcon-path-relation
Reflexive and symmetric as in the text. Let $\alpha$ join $x$ to $y$ and $\beta$ join $y$ to $z$. Let $\gamma(t) = \alpha(2t)$ for $t \le \tfrac12$ and $\gamma(t) = \beta(2t - 1)$ for $t \ge \tfrac12$. The two formulas agree at $t = \tfrac12$, where both give $y$. They are continuous on the closed sets $[0, \tfrac12]$ and $[\tfrac12, 1]$, so $\gamma$ is continuous by @thm:tmap-pasting, and it joins $x$ to $z$.
:::

::: solution exr:tcon-interval-square
1. The point $\tfrac12$ is a cut point of $[0, 1]$. The square minus a point is path-connected: two of its points are joined by a segment, or by two segments through a third point when the segment holds the removed point.
2. Two points of the circle split it into two open arcs, each a trace of an open half plane. In the theta curve, remove one inner point from each of two arcs. What remains holds the third arc with both vertices, and each leftover piece is joined to a vertex. So the circle has no pair that leaves it connected, and the theta curve has one.
3. The circle minus two points is not connected. The sphere minus two points is path-connected, by stereographic projection from one of them: it is homeomorphic to the plane minus one point.
:::

::: solution exr:tcon-sine-local
1. Let $N$ be the set of the points of the curve at distance less than $\tfrac12$ from $(0, 0)$, and let $V \subseteq N$ be open with $(0, 0) \in V$. Then $V$ holds a point $(x_0, \sin(1/x_0))$ of the graph. Take $c \in (0, x_0)$ with $\sin(1/c) = 1$. The only point of the curve on the line $x = c$ is $(c, 1)$, which is not in $N$. So the points of $V$ on the two sides of this line form a separation of $V$.
2. By @thm:tcon-open-path-connected with $U = X$, each component is open. It is closed by @prop:tcon-components-partition.
:::

::: solution exr:tcon-lean
Mathlib gives both facts, as `IsConnected.image` and `isConnected_univ_pi`:

```lean
example {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] (s : Set X)
    (hs : IsConnected s) (f : X → Y) (hf : Continuous f) : IsConnected (f '' s) :=
  hs.image f hf.continuousOn

example {ι : Type*} {X : ι → Type*} [∀ i, TopologicalSpace (X i)] (s : ∀ i, Set (X i))
    (hs : ∀ i, IsConnected (s i)) : IsConnected (Set.univ.pi s) :=
  isConnected_univ_pi.mpr hs
```
:::

::: solution exr:tcon-products-proof
1. Each projection is continuous and onto, since $X$ is not empty. Apply @thm:tcon-image.
2. Send $y \in \prod_{i \in F} X_i$ to the point $x$ with $x_i = y_i$ for $i \in F$ and $x_i = a_i$ otherwise. Each coordinate of this map is a projection or a constant, so it is continuous by @thm:spq-product-universal. Its inverse is the restriction of the projection onto the coordinates in $F$, so it is continuous too.
3. Pick $x$ with $x_i \ne a_i$ for infinitely many $i$. Then $x \notin D$, but $x \in \overline{D} = X$.
:::

::: solution exr:tcon-quasi-proof
The quasi-components are the classes of the relation of the text, so they partition $X$. Each is an intersection of closed sets, so it is closed. For part 2, let $W$ be clopen with $x \in W$. Then $W \cap C(x)$ is clopen in the connected set $C(x)$ and holds $x$, so it is $C(x)$. So $C(x) \subseteq W$ for each such $W$, and $C(x) \subseteq Q(x)$.
:::

::: solution exr:tcon-local-quotient
1. Let $x \in q^{-1}(C)$ and let $K$ be the component of $x$ in $q^{-1}(W)$. Then $q(K)$ is connected, lies in $W$ and holds $q(x) \in C$, so $q(K) \subseteq C$ and $K \subseteq q^{-1}(C)$.
2. By part 1 and @thm:tcon-open-path-connected for $X$, the set $q^{-1}(C)$ is a union of open sets. So $C$ is open, since $q$ is a quotient map, and $Y$ is locally connected by the same theorem.
:::

::: solution exr:tcon-cofinite-paths
Points are closed in the cofinite topology, so the sets $\gamma^{-1}(n)$ are closed. They are disjoint, there are countably many, they cover $[0, 1]$, and two of them are not empty, those for $\gamma(0)$ and $\gamma(1)$. @exr:mcon-sierpinski shows that this cannot happen.
:::

::: solution exr:tcon-compact-quasi
Let $x \in Q$, and say $x \in A$. Each point $y$ of the compact set $X \setminus (U \cup V)$ is outside $Q$, so a clopen set $W_y$ about $x$ misses $y$. The complements of the sets $W_y$ cover $X \setminus (U \cup V)$, so finitely many of them do. Let $W$ be the intersection of the finitely many sets $W_y$. Then $W$ is clopen, it holds $x$, and $W \subseteq U \cup V$. The set $W \cap U$ is open, and it is $W \setminus V$, so it is closed. It holds $x$, so $Q \subseteq W \cap U$. But $B \subseteq Q$ lies in $V$, which misses $U$. So $Q$ is connected. It holds $C(x)$ by @prop:tcon-quasi, and it is a connected set about $x$, so $Q = C(x)$.
:::

::: solution exr:tcon-sura-bura
1. A clopen set that meets the connected set $C$ contains it, so the clopen sets about a point $x$ of $C$ are the clopen sets that contain $C$. Their intersection is $Q(x) = C(x) = C$.
2. As in @exr:tcon-compact-quasi with $U$ in place of $U \cup V$: the compact set $X \setminus U$ is covered by the complements of finitely many clopen sets that contain $C$, and their intersection is $W$.
3. The components are points. For $x$ in an open set $U$, part 2 gives a clopen $W$ with $x \in W \subseteq U$.
:::

::: solution exr:tcon-lennes
1. If $A = P \cup Q$ with $P, Q$ separated and not empty, then $P = A \setminus \overline{Q}$ and $Q = A \setminus \overline{P}$ are open in $A$, and they form a separation. Conversely, let $(P, Q)$ be a separation of $A$. Then $P$ is closed in $A$, so $P = A \cap \overline{P}$, and $Q \cap \overline{P} = \varnothing$. In the same way $P \cap \overline{Q} = \varnothing$.
2. Disjoint closed sets are their own closures. The closure $[0, 1]$ of $(0, 1)$ misses $(1, 2)$, and the closure $[1, 2]$ of $(1, 2)$ misses $(0, 1)$. The closure of $(1, 2)$ holds $1 \in (0, 1]$.
:::
