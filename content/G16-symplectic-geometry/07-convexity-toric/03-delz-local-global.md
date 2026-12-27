---
title: From local to global convexity
---

The local cones describe small pieces of the image. This section puts them together. The argument uses no symplectic geometry, so we state it for any map with local cones.

::: definition def:delz-local-cones (Local cones) {lean="none: a hypothesis that only this chapter uses"}
Let $M$ be a manifold and $f \colon M \to \mathbb{R}^k$ a continuous map. We say that $f$ *has local cones* if each $x \in M$ has a closed convex cone $C_x \subseteq \mathbb{R}^k$ with the following property. Each neighborhood of $x$ contains an open neighborhood $U$ of $x$ such that $f$ is an open map from $U$ to $f(x) + C_x$, and each fiber of $f$ on $U$ is connected.
:::

We call such a $U$ a *good* neighborhood of $x$. By @cor:delz-local-cone, a moment map of a torus has local cones. In particular $f(U)$ contains all points of $f(x) + C_x$ that are close to $f(x)$.

Local cones are not enough. Let $R$ be a ring in the plane and $M = T^2 \times R$ with the form $\sum_i dq_i \wedge da_i$. The torus acts on the first factor with the moment map $(q, a) \mapsto a$, whose image is the ring. Each cone is the whole plane. In the next example the fibers are disconnected too. Let $R'$ be a band that is wound around the origin more than once, and let $M' = T^2 \times R'$ (@fig:delz-components). These manifolds are not compact.

::: figure fig:delz-components {fig=g16-delz-components width=0.95}
Images of moment maps with local cones on manifolds that are not compact. (a) The image is a ring. (b) A band is wound around the origin and covers a part of the plane twice, and the fiber over the marked point consists of two tori.
:::

From now on let $M$ be compact and connected, and let $f \colon M \to \mathbb{R}^k$ have local cones.

## The space of components

Let $Y$ be the set of all connected components of the fibers of $f$. The map $\pi \colon M \to Y$ sends a point to its component, and $\bar f \colon Y \to \mathbb{R}^k$ is the value of $f$. We give $Y$ the quotient topology. If the theorem holds, $\bar f$ is injective, and $Y$ is the image.

::: lemma lem:delz-components (Neighborhoods of a component) {lean="none: used only for the theorem of this section"}
Let $y$ be a component of the fiber over $c$.

1. The fiber has finitely many components, and all points of $y$ have the same cone $C_y$.
2. Each open $W \subseteq M$ that contains $y$ contains an open set $O \supseteq y$ and there is an $\varepsilon > 0$ such that $f(O) = \{ v \in c + C_y : \lvert v - c\rvert < \varepsilon \}$, and $O$ contains exactly one component of each fiber over $f(O)$ and no other points.
3. $Y$ is a compact Hausdorff space, and $\bar f$ is a homeomorphism from $\pi(O)$, an open neighborhood of $y$, onto $f(O)$.
:::

::: proof
*Part 1.* Each point of the fiber $f^{-1}(c)$ has a good neighborhood, which meets the fiber in a connected set. So the components are open in the fiber. The fiber is compact, hence there are finitely many. Let $U$ be good for $x$, and let $x' \in U$ with $f(x') = c$. Take a good neighborhood $U' \subseteq U$ of $x'$. Then $f(U')$ is a neighborhood of $c$ in $c + C_{x'}$. It is also a neighborhood of $c$ in $c + C_x$, because $U'$ is open in $U$. So the two cones agree near $0$, and they are equal. Thus $x \mapsto C_x$ is locally constant on $f^{-1}(c)$, and constant on $y$.

*Part 2.* The other components of $f^{-1}(c)$ are compact. Make $W$ smaller, so that $W \cap f^{-1}(c) = y$. Cover $y$ by finitely many good neighborhoods $U_1, \dots, U_N \subseteq W$ of points of $y$, and let $G$ be their union. Choose an open $V$ with $y \subseteq V$ and with a closure $\bar V \subseteq G$. The boundary $\partial V$ does not meet $f^{-1}(c)$. So there is an $\varepsilon > 0$ with $\lvert f - c\rvert \ge \varepsilon$ on $\partial V$. Take $\varepsilon$ so small that the sets $f(U_i)$, $f(U_1 \cap V)$ and $f(U_i \cap U_j)$ with $U_i \cap U_j \cap y \ne \emptyset$ contain all $v \in c + C_y$ with $\lvert v - c\rvert < \varepsilon$. This is possible because they are images of open sets that meet $y$, and because $y$ meets $U_1$.

Fix such a $v$. The sets $f^{-1}(v) \cap U_i$ are nonempty and connected. Join $i$ and $j$ if $U_i \cap U_j \cap y \ne \emptyset$. The graph is connected, or else $y$ would be a union of two disjoint nonempty open sets. The fibers of joined $i$ and $j$ meet. So $A = f^{-1}(v) \cap G$ is connected. It does not meet $\partial V$, but it meets $V$. Hence $A \subseteq V$. Let $A'$ be the component of $f^{-1}(v)$ that contains $A$. It meets $V$ and not $\partial V$, so $A' \subseteq V \subseteq G$ and $A' = A$. Now put $O = \{ x \in G : \lvert f(x) - c\rvert < \varepsilon \}$. Since $f(U_i) \subseteq c + C_y$, the set $O$ is the union of the sets $A$.

*Part 3.* The set $O$ is open and a union of components, so $\pi(O)$ is open. The map $\bar f \colon \pi(O) \to f(O)$ is continuous and bijective. It is open, because $f$ is open from each $U_i$ to $c + C_y$. The space $Y = \pi(M)$ is compact. Two components of one fiber have disjoint open neighborhoods $W$ and $W'$, and part 2 gives disjoint open neighborhoods in $Y$. Components of different fibers are separated by $\bar f$.
:::

We write $O_y(\varepsilon)$ for the open set $\pi(O) \subseteq Y$ of the lemma. If it exists for $\varepsilon$, it exists for each smaller positive number.

## Lengths

For a path $\gamma \colon [0, 1] \to Y$ let its length be the Euclidean length of $\bar f \circ \gamma$. Let $d(y, z)$ be the infimum of the lengths of the paths from $y$ to $z$. A path has at least the length of the segment between its ends, so
$$ d(y, z) \ge \lvert\bar f(y) - \bar f(z)\rvert . $$ {#eq:delz-length-bound}

::: lemma lem:delz-length-metric (The length metric) {lean="none: used only for the theorem of this section"}
1. For $z, z' \in O_y(\varepsilon)$ we have $d(z, z') = \lvert\bar f(z) - \bar f(z')\rvert$.
2. $d$ is a metric, and it defines the topology of $Y$. For $0 < \delta \le \varepsilon$ the ball of radius $\delta$ around $y$ is $O_y(\delta)$.
3. Two points $y$, $z$ with $d(y, z) = \ell$ are joined by a map $\gamma \colon [0, \ell] \to Y$ with $d(\gamma(s), \gamma(s')) = \lvert s - s'\rvert$ for all $s, s'$.
:::

::: proof
1. The set $f(O)$ is the intersection of a convex cone and a ball, so it contains the segment from $\bar f(z)$ to $\bar f(z')$. Lift the segment to $O_y(\varepsilon)$. This gives $\le$, and @eq:delz-length-bound is $\ge$.
2. By part 1, the points that a path of finite length joins to $y$ form an open set, and so do the other points. As $Y$ is connected, $d$ is finite. The triangle inequality holds because paths can be joined. Let $\gamma$ start at $y$, and suppose that $\lvert\bar f\gamma - \bar f(y)\rvert \le \varepsilon'$ on the whole path, with $\varepsilon' < \varepsilon$. The points $v \in \bar f(y) + C_y$ with $\lvert v - \bar f(y)\rvert \le \varepsilon'$ form a compact set. Its preimage in $O_y(\varepsilon)$ is compact, so it is closed in $Y$. So the times with $\gamma(t) \in O_y(\varepsilon)$ form a closed set, which is also open. Hence $\gamma$ stays in $O_y(\varepsilon)$. A path from $y$ that leaves $O_y(\varepsilon)$ has therefore at least the length $\varepsilon$. So $d(y, z) \ge \varepsilon$ for $z \notin O_y(\varepsilon)$, and with part 1 the ball of radius $\delta$ is $O_y(\delta)$. In particular $d(y, z) = 0$ only for $y = z$. By @lem:delz-components the sets $O_y(\delta)$ are a basis of the neighborhoods of $y$.
3. For $i \ge 1$ take a path from $y$ to $z$ with a length less than $\ell + \frac1i$, and let $m_i$ be the point that halves its length. Then $d(y, m_i)$ and $d(m_i, z)$ are less than $\frac\ell2 + \frac1i$. Since $Y$ is compact, a subsequence of the $m_i$ converges to a point $m$ with $d(y, m) \le \frac\ell2$ and $d(m, z) \le \frac\ell2$. By the triangle inequality both are equal to $\frac\ell2$. Put $\gamma(\frac\ell2) = m$, and halve again and again. This defines $\gamma$ at the numbers $\ell p/2^q$. Neighbors at the level $q$ have the distance $\ell/2^q$, so $d(\gamma(s), \gamma(s')) \le \lvert s - s'\rvert$. The parts of $[0, \ell]$ add up to $\ell = d(y, z)$, so equality holds. A compact metric space is complete, hence $\gamma$ extends to $[0, \ell]$.
:::

## Shortest paths are straight

::: theorem thm:delz-local-global (Local and global convexity) {lean="none: planned for a later Lean file of this chapter"}
Let $M$ be a compact connected manifold, and let $f \colon M \to \mathbb{R}^k$ have local cones. Then $f(M)$ is convex and each fiber of $f$ is connected. Near $f(x)$ the set $f(M)$ is equal to $f(x) + C_x$, for each $x \in M$. The map $f \colon M \to f(M)$ is open.
:::

::: proof
Let $y, z \in Y$ with $\ell = d(y, z) > 0$, and let $\gamma$ be the map of @lem:delz-length-metric. For each $s_0 \in [0, \ell]$ the set $O_{\gamma(s_0)}(\varepsilon)$ contains $\gamma(s)$ for all $s$ near $s_0$. So for $s$ and $s'$ near $s_0$
$$ \lvert\bar f(\gamma(s)) - \bar f(\gamma(s'))\rvert = d(\gamma(s), \gamma(s')) = \lvert s - s'\rvert . $$
A map from an interval to $\mathbb{R}^k$ that keeps distances is affine, because equality in the triangle inequality puts the middle one of three points on the segment. So $\bar f \circ \gamma$ is affine near each $s_0$. Then its derivative is locally constant, hence constant, and $\bar f \circ \gamma$ is a segment that is traversed with speed $1$. Its ends have the distance $\ell$. This gives two conclusions. The segment from $\bar f(y)$ to $\bar f(z)$ lies in $f(M)$, and $\lvert\bar f(y) - \bar f(z)\rvert = \ell > 0$.

So $f(M)$ is convex, and $\bar f$ is injective. Each fiber has one component. The continuous bijection $\bar f \colon Y \to f(M)$ from a compact space to a Hausdorff space is a homeomorphism. Since $O_y(\varepsilon)$ is open in $Y$, its image is open in $f(M)$. This image consists of the points of $\bar f(y) + C_y$ at a distance less than $\varepsilon$ from $\bar f(y)$. So $f(M)$ and $\bar f(y) + C_y$ agree near $\bar f(y)$. A good neighborhood $U$ of $x$ maps openly to $f(x) + C_x$, and so to $f(M)$. The $U$ form a basis of the topology, and $f$ is open.
:::

@fig:delz-geodesic shows what happens in a set with a dent. A shortest path bends at the corner of the dent, and there the set is not a convex cone.

::: figure fig:delz-geodesic {fig=g16-delz-geodesic width=0.95}
(a) In a convex cone a path with a bend, dashed, is longer than the segment. (b) In a set with a dent a shortest path bends at the corner $e$. Near $e$ the set is not of the form $e + C$ with a convex cone $C$.
:::

A closed connected set in $\mathbb{R}^k$ that is convex near each of its points is convex. Tietze and Nakajima proved this in 1928. For moment maps the step from local to global convexity was used by Condevaux, Dazord and Molino, and by Hilgert, Neeb and Plank [@hilgertneebplank1993]. Bjorndahl and Karshon tell this history and prove a theorem for more general maps [@bjorndahlkarshon2010].

::: check chk:delz-local-global
1. Where does the proof use that $M$ is compact? Name the step that fails for the ring.
2. The height function of a torus that stands upright has fibers with two components. Which part of the definition of local cones fails, and at which points?
3. Let $f$ have local cones, and let all cones be the whole space $\mathbb{R}^k$, $k \ge 1$. Can $M$ be compact?
:::
