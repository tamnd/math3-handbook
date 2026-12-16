---
title: Solutions
---

## Check yourself

::: answer chk:spq-subspaces
1. Each point $1/n$ is open in $A$, as the trace of a small interval about it. An open set of $A$ that holds $0$ holds all $1/n$ from some $n$ on. So the open sets of $A$ are the sets that miss $0$, and the sets that hold $0$ and all but finitely many points $1/n$.
2. The traces of $\varnothing$ and $X$ are $\varnothing$ and $A$, so $A$ has the indiscrete topology.
3. It is not open: each open interval about $1$ holds rationals in $(1, 2)$. It is closed, as the trace $A \cap [0, 1]$ of a closed set.
:::

::: answer chk:spq-products
1. The basic open sets are the products $U \times V$ with $U, V \in \{ \varnothing, \{ 1 \}, S \}$. Besides $\varnothing$ and $S \times S$, they are $\{ (1, 1) \}$, $\{ 1 \} \times S$ and $S \times \{ 1 \}$.
2. The product topology of $\mathbb{R} \times \mathbb{R}$ is the metric topology of the plane, and $|(x + y) - (x' + y')| \le |x - x'| + |y - y'|$.
3. It is open in the box topology, as a box. It is not open in the product topology: each basic open set about $0$ leaves some coordinate free, so it holds a point with that coordinate equal to $2$.
:::

::: answer chk:spq-quotients
1. The preimages of $\{ 0 \}$ and $\{ 1 \}$ are $(-\infty, 0)$ and $[0, \infty)$. Only the first is open, so the open sets are $\varnothing$, $\{ 0 \}$ and $\{ 0, 1 \}$: a Sierpiński space.
2. The projection is a continuous surjection, since $Y$ is not empty, and it is open by @prop:spq-projection-open. Apply @prop:spq-closed-surjection.
3. An interval. The map $t \mapsto \max(0, t - \tfrac12)$ from $[0, 1]$ onto $[0, \tfrac12]$ is continuous and closed, since $[0, 1]$ is compact, and it glues exactly the points of $[0, \tfrac12]$.
:::

::: answer chk:spq-gluing
1. With base points $0$ and $0$ yes. Send $t$ in the first copy to $-t$ and $t$ in the second to $t$: this is a closed continuous surjection onto $[-1, 1]$ that glues exactly the two zeros. With base points $1$ and $0$ the wedge is $[0, 2]$, also an interval.
2. Two segments joined at the apex: a copy of $[-1, 1]$, with the apex in the middle.
3. The quotient map $q$ is open, by the proof of @prop:spq-two-origins, and $X \setminus \{ (0, 1) \}$ is open and is a union of classes. So its image, the complement of $\{ 0_1 \}$, is open.
:::

::: answer chk:spq-groups
1. The preimage of $\mathbb{Z} \setminus \{ 0 \}$ under addition is the complement of the set $\{ (m, -m) \}$. Each nonempty basic open set $(\mathbb{Z} \setminus F) \times (\mathbb{Z} \setminus F')$, with $F$ and $F'$ finite, holds points $(m, -m)$. So the preimage holds no nonempty open set and is not open.
2. The map $x \mapsto |x|$ from $\mathbb{R}$ onto $[0, \infty)$ is continuous and constant on the orbits $\{ x, -x \}$, and it glues nothing else. It sends open intervals to intervals open in $[0, \infty)$, so it is open and a quotient map. Apply @thm:spq-quotient-universal.
3. $U A$ is the union of the sets $U a$, and $x \mapsto x a$ is a homeomorphism (@exr:spq-translations).
:::

## Exercises

::: solution exr:spq-subspace-examples
1. $\{ n \} = \mathbb{Z} \cap (n - \tfrac12, n + \tfrac12)$ is open in $\mathbb{Z}$, so each subset is open.
2. $\{ 2 \} = A \cap (\tfrac32, \tfrac52)$ and $[0, 1] = A \cap (-1, \tfrac32)$ are open, and each is the complement of the other in $A$. The set $\{ 1 \}$ is not open in $A$: each open interval about $1$ holds points of $[0, 1)$.
:::

::: solution exr:spq-open-subspace
If $B$ is open in $X$, then $B = B \cap A$ is open in $A$. If $B = U \cap A$ with $U$ open in $X$, then $B$ is an intersection of two open sets of $X$. For $A = [0, 1]$ in $\mathbb{R}$, the set $B = A$ is open in $A$ and not in $\mathbb{R}$.
:::

::: solution exr:spq-three-factors
1. The sets $U \times V \times W$ with $U$, $V$, $W$ open in $X$, $Y$, $Z$.
2. The map is a bijection. It sends each basic set $U \times V \times W$ onto the basic set $(U \times V) \times W$ of $(X \times Y) \times Z$, and the sets $(U \times V) \times W$ form a basis there. So the map and its inverse send open sets to open sets.
:::

::: solution exr:spq-edge-words
1. The torus and the Klein bottle have $V = 1$ and $E = 2$, so $V - E + F = 0$. The projective plane has $V = 2$ and $E = 2$, so $1$. The Möbius band has $V = 2$ and $E = 3$, with two free edges, so $0$.
2. The corners form three classes, so $V - E + F = 3 - 2 + 1 = 2$. Closing the zip $a a^{-1}$ makes a cone with the edge $b b^{-1}$ round its base; closing that zip gives a sphere.
:::

::: solution exr:spq-product-closure
The basic open sets about $x$ form a basis at $x$, and each open set about $x$ holds one; this gives the first claim. Let $x \in \prod_i \overline{A_i}$ and let $\prod_i U_i$ be a basic set about $x$. Each $U_i$ is an open set about $x_i \in \overline{A_i}$, so it meets $A_i$ in a point $a_i$, and $(a_i)$ lies in $\prod_i U_i \cap \prod_i A_i$. So $x$ is in the closure. If $x \notin \prod_i \overline{A_i}$, some $x_j \notin \overline{A_j}$, and an open $U_j$ about $x_j$ misses $A_j$. Then $p_j^{-1}(U_j)$ is open about $x$ and misses $\prod_i A_i$.
:::

::: solution exr:spq-subspace-of-subspace
The open sets of $B$ in $A$ are the sets $(U \cap A) \cap B$ with $U$ open in $X$. Since $B \subseteq A$, these are the sets $U \cap B$, the open sets of $B$ in $X$.
:::

::: solution exr:spq-hausdorff-product
1. If $U$ and $V$ separate $a$ and $b$ in $X$, then $U \cap A$ and $V \cap A$ separate them in $A$.
2. If $x \ne y$ in $\prod_i X_i$, then $x_j \ne y_j$ for some $j$. Disjoint open $U$ and $V$ about $x_j$ and $y_j$ give disjoint open sets $p_j^{-1}(U)$ and $p_j^{-1}(V)$ about $x$ and $y$.
3. The point $(x, y)$ with $x \ne y$ lies outside the closure of the diagonal exactly when some basic set $U \times V$ about it misses the diagonal, that is when $U \cap V = \varnothing$.
:::

::: solution exr:spq-r-mod-q
Let $V$ be a nonempty open set of $\mathbb{R}/\mathbb{Q}$. Then $q^{-1}(V)$ is open, nonempty and a union of cosets, so it holds an interval and all its translates by rationals. Each real number $y$ lies in such a translate, since $y - x \in \mathbb{Q}$ for some $x$ in the interval, as $\mathbb{Q}$ is dense. So $q^{-1}(V) = \mathbb{R}$ and $V$ is the whole space.
:::

::: solution exr:spq-cone-suspension
1. The map $(p, t) \mapsto (1 - t) p$ from $S^1 \times [0, 1]$ onto $D^2$ is continuous and closed, since its domain is compact. It sends the whole circle $S^1 \times \{ 1 \}$ to $0$, and it is injective elsewhere, since $p$ and $1 - t$ are the direction and the length of a nonzero point. Apply @thm:spq-quotient-universal.
2. Use $(p, t) \mapsto (\sqrt{1 - t^2}\, p, t)$ from $S^1 \times [-1, 1]$ onto $S^2$. It sends the top circle and the bottom circle to the two poles and is injective elsewhere.
:::

::: solution exr:spq-translations
1. The map $x \mapsto x g$ is continuous, with the continuous inverse $x \mapsto x g^{-1}$. The inverse map is continuous and is its own inverse.
2. The map $m(x, y) = x y^{-1}$ is continuous, and $m(H \times H) \subseteq H$. By @prop:spq-product-closure and @exr:tmap-closure-image, $m(\overline{H} \times \overline{H}) = m(\overline{H \times H}) \subseteq \overline{H}$. So $\overline{H}$ is a subgroup.
:::

::: solution exr:spq-lean
Mathlib gives the universal property of the product as `continuous_pi_iff`, and the continuity of the quotient map as `continuous_quot_mk`:

```lean
example {Z : Type*} [TopologicalSpace Z] {ι : Type*} {X : ι → Type*}
    [∀ i, TopologicalSpace (X i)] (f : Z → ∀ i, X i) :
    Continuous f ↔ ∀ i, Continuous fun z => f z i :=
  continuous_pi_iff

example {X : Type*} [TopologicalSpace X] (r : X → X → Prop) :
    Continuous (Quot.mk r : X → Quot r) :=
  continuous_quot_mk
```
:::

::: solution exr:spq-quotient-universal
Each $y \in Y$ is $f(x)$ for some $x$, since $f$ is surjective, and $h(y) = g(x)$ does not depend on the choice of $x$, since $g$ is constant on $f^{-1}(y)$. This is the only map with $h \circ f = g$. For $W$ open in $Z$, $f^{-1}(h^{-1}(W)) = g^{-1}(W)$ is open, so $h^{-1}(W)$ is open, since $f$ is a quotient map. In the last part, the first part applied to $g$ and $f$ gives a continuous $k \colon Z \to Y$ with $k \circ g = f$. Then $k \circ h \circ f = f$ and $h \circ k \circ g = g$, and since $f$ and $g$ are surjective, $k \circ h$ and $h \circ k$ are identities.
:::

::: solution exr:spq-box-fails
1. A basic open set about a point $y$ restricts finitely many coordinates $n_1, \dots, n_m$ to open intervals. If each coordinate sequence converges, the $k$-th point lies in each of these intervals for $k$ large, so in the basic set. The converse holds since the projections are continuous. Here each coordinate of $x_k$ is $1/k \to 0$.
2. The box $\prod_n (-1/n, 1/n)$ holds no $x_k$, since the coordinate $n = k$ of $x_k$ is $1/k$. If $x_k \to y$ in the box topology, then also in the coarser product topology, so $y = 0$ by part 1. So there is no limit.
:::

::: solution exr:spq-projective-plane
Let $P(x) = x x^{T}$, the matrix of the projection onto the line through $x$, for $x \in S^2$. It is continuous, and $P(x) = P(y)$ exactly when $y = \pm x$. So $P$ is a closed continuous surjection from the compact $S^2$ onto its image $M$ in the space of $3 \times 3$ matrices, and it glues exactly the orbits: $\mathbb{R}P^2 \cong M$. Next let $s(u, v) = (u, v, \sqrt{1 - u^2 - v^2})$, from $D^2$ onto the closed upper half of $S^2$. Each orbit $\{ x, -x \}$ meets this half in one point, or in two antipodal points of the equator. So $P \circ s$ is a closed continuous surjection from $D^2$ onto $M$ that glues exactly the pairs $x \sim -x$ of the boundary circle, and $D^2/{\sim} \cong M$. Cut the boundary circle into four arcs: antipodal arcs are glued, and a square with the word $a b a b$ glues its edges in the same way.
:::

::: solution exr:spq-closed-subgroup
1. The map $(x, y) \mapsto x^{-1} y$ is continuous, and $R$ is the preimage of the closed set $H$.
2. $q$ is open by @prop:spq-orbit-open, and the image of a basic open set $U \times V$ under $q \times q$ is $q(U) \times q(V)$, which is open.
3. Let $q(x) \ne q(y)$. Then $(x, y) \notin R$, and since $R$ is closed some $U \times V$ about $(x, y)$ misses $R$. So $q(U) \times q(V)$ misses the diagonal of $G/H$, that is $q(U)$ and $q(V)$ are disjoint.
:::

::: solution exr:spq-two-origins
1. By @prop:spq-two-origins, $q(\mathbb{R} \times \{ 1 \})$ and $q(\mathbb{R} \times \{ 2 \})$ are open copies of $\mathbb{R}$ that cover $L$. The images of the intervals with rational ends in both copies form a countable basis, since $q$ is open.
2. Each neighbourhood of $0_1$ meets each neighbourhood of $0_2$, by @prop:spq-two-origins.
3. Both maps are $q$ composed with the continuous inclusions of the two copies. If two continuous maps $f$ and $g$ into a Hausdorff space differ at a point $x$, disjoint open sets about $f(x)$ and $g(x)$ give an open set about $x$ on which $f \ne g$. So the set where they agree is closed, and if it is dense they agree everywhere.
:::

::: solution exr:spq-tychonoff
1. This is part 1 of @exr:spq-box-fails, with the coordinates indexed by $S$.
2. The maps $f_k(x) = x^k$ are continuous and converge at each point to the map that is $0$ on $[0, 1)$ and $1$ at $1$, which is not continuous.
3. The box $\prod_n [0, 1/n)$ is open in the box topology and holds no $f_k$, since $f_k(k) = 1/k$; as in @exr:spq-box-fails the only candidate limit is $0$. So the box topology does not describe convergence at each point, while by part 1 the product topology does. This is why convergence at each point is also called convergence in the product topology.
:::
