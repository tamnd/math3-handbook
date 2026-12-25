---
title: Embedded submanifolds
---

A subset of a manifold can be a manifold in its own right in two ways. It can carry a smooth structure for which the inclusion is an embedding, or it can look, in suitable charts of the big manifold, like a flat piece $\mathbb{R}^k \times 0$ of $\mathbb{R}^m$. The main theorem of this section says that the two views agree, and that the smooth structure is unique.

## Slice charts

Let $M$ be a manifold of dimension $m$ and let $0 \le k \le m$. Write $\pi \colon \mathbb{R}^m \to \mathbb{R}^k$ for the projection to the first $k$ coordinates, and $\mathbb{R}^k \times 0$ for the set of points whose last $m - k$ coordinates are $0$.

::: definition def:sie-slice-chart (Slice chart)
Let $S \subseteq M$. A **slice chart** for $S$, of dimension $k$, is a chart $(U, \varphi)$ of $M$ with
$$ \varphi(U \cap S) = \varphi(U) \cap (\mathbb{R}^k \times 0) . $$ {#eq:sie-slice}
:::

::: lean def:sie-slice-chart
:::

In a slice chart, $S$ is the set where the last $m - k$ coordinates vanish. The unit circle $S^1 \subseteq \mathbb{R}^2$ has the slice chart $\varphi(x, y) = (\theta, r - 1)$ on the plane minus the ray $\{(x, 0) : x \le 0\}$, where $(r, \theta)$ are the polar coordinates with $-\pi < \theta < \pi$. The circle is the set $r - 1 = 0$. @fig:sie-slice draws it.

::: figure fig:sie-slice {fig=g4-sie-slice width=1.0}
A slice chart for the circle. (a) The polar grid on an annulus about $S^1$, with the circle in bold. (b) The chart $\varphi = (\theta, r - 1)$ maps it to a rectangle, and the circle to the segment on the axis $r - 1 = 0$.
:::

::: definition def:sie-embedded-submanifold (Embedded submanifold)
An **embedded submanifold** of $M$ of dimension $k$ is a subset $S \subseteq M$, with the subspace topology and a smooth structure of dimension $k$, such that the inclusion $\iota \colon S \to M$ is a smooth embedding. Its codimension is $m - k$.
:::

::: lean def:sie-embedded-submanifold
:::

Other books call these regular submanifolds. The subspace topology is part of the definition, so the inclusion is a homeomorphism onto its image automatically, and the condition is that $\iota$ is an immersion.

## The slice chart theorem

::: theorem thm:sie-slice-chart (Slice charts) {lean="none: the proof needs the inverse function theorem for manifolds, which Mathlib does not have"}
Let $M$ be a manifold of dimension $m$, let $S \subseteq M$, and let $0 \le k \le m$.

1. If $S$ is an embedded submanifold of dimension $k$, each point of $S$ lies in the domain of a slice chart for $S$ of dimension $k$.
2. Suppose that each point of $S$ lies in the domain of a slice chart of dimension $k$. Then $S$, with the subspace topology, has exactly one smooth structure that makes it an embedded submanifold of dimension $k$. Its charts include the maps $\pi \circ \varphi|_{U \cap S}$ for the slice charts $(U, \varphi)$.
:::

::: proof
*Part 1.* Let $p \in S$. The inclusion $\iota$ is an immersion, so by @cor:sie-local-forms there are a chart $(U_0, \varphi_0)$ of $S$ at $p$ and a chart $(V, \psi)$ of $M$ at $p$ with $U_0 \subseteq V$ and $\psi \circ \varphi_0^{-1}(\mathbf{x}) = (\mathbf{x}, \mathbf{0})$ for $\mathbf{x} \in A = \varphi_0(U_0)$. As $S$ has the subspace topology, $U_0 = W \cap S$ for an open set $W$ of $M$. Let $V' = V \cap W \cap \psi^{-1}(A \times \mathbb{R}^{m-k})$. A point $q \in V' \cap S$ lies in $W \cap S = U_0$, so $\psi(q) = (\varphi_0(q), \mathbf{0}) \in \mathbb{R}^k \times 0$. Conversely, if $(\mathbf{x}, \mathbf{0}) \in \psi(V')$, then $\mathbf{x} \in A$ and $\psi^{-1}(\mathbf{x}, \mathbf{0}) = \varphi_0^{-1}(\mathbf{x}) \in S$. So $(V', \psi|_{V'})$ is a slice chart.

*Part 2, existence.* Give $S$ the subspace topology. It is Hausdorff and second countable, because $M$ is. For a slice chart $(U, \varphi)$, the map $\hat\varphi = \pi \circ \varphi|_{U \cap S}$ is a bijection of the open set $U \cap S$ of $S$ onto the set $\hat{A} = \{ \mathbf{x} : (\mathbf{x}, \mathbf{0}) \in \varphi(U) \}$, which is open in $\mathbb{R}^k$. It is continuous, and its inverse $\mathbf{x} \mapsto \varphi^{-1}(\mathbf{x}, \mathbf{0})$ is continuous, so it is a homeomorphism. For two slice charts, the transition map is
$$ \hat\psi \circ \hat\varphi^{-1}(\mathbf{x}) = \pi \circ \psi \circ \varphi^{-1}(\mathbf{x}, \mathbf{0}) , $$
a composite of smooth maps. So the maps $\hat\varphi$ form a smooth atlas, which lies in one maximal atlas by @thm:smf-maximal-atlas. In the charts $\hat\varphi$ and $\varphi$, the inclusion has the local representative $\mathbf{x} \mapsto (\mathbf{x}, \mathbf{0})$, of rank $k$. So $\iota$ is an immersion, and a homeomorphism onto its image, so a smooth embedding.

*Part 2, uniqueness.* Let $\mathcal{A}$ be a smooth structure on $S$, with the subspace topology, that makes $\iota$ an embedding of dimension $k$. Let $(U, \varphi)$ be a slice chart. The map $\hat\varphi = \pi \circ \varphi \circ \iota$ on $U \cap S$ is smooth for $\mathcal{A}$, as a composite of smooth maps. Its differential at a point $q$ is $d\pi \circ d\varphi_q \circ d\iota_q$. Here $d\iota_q$ is one to one, and so is $d\varphi_q$. The image of $d(\varphi \circ \iota)_q$ lies in $\mathbb{R}^k \times 0$, because $\varphi \circ \iota$ takes values in $\mathbb{R}^k \times 0$, and $\pi$ is one to one there. So $d\hat\varphi_q$ is an isomorphism of $k$-dimensional spaces. By the inverse function theorem (@thm:tgt-inverse-function), $\hat\varphi$ is a local diffeomorphism. It is also a homeomorphism onto $\hat{A}$, so its inverse is smooth, and $\hat\varphi$ is a chart of $\mathcal{A}$. So $\mathcal{A}$ contains the atlas of the existence part, and the two maximal atlases are equal.
:::

So "embedded submanifold" is a property of the subset, not extra data: there is at most one structure. We say that a subset $S$ is an embedded submanifold when it has slice charts, and we use the unique structure. In this structure, a map $G \colon P \to S$ is smooth exactly when $\iota \circ G$ is smooth into $M$, by @thm:sie-immersed-smooth below. The slice charts also show that $S$ is locally closed: in the domain $U$ of a slice chart $(U, \varphi)$, it is the set $\varphi^{-1}(\mathbb{R}^k \times 0)$, which is closed in $U$.

## Examples

The images of embeddings are the basic examples. Let $F \colon P \to M$ be a smooth embedding. Then $F(P)$ is an embedded submanifold of $M$, with the same dimension as $P$, and $F$ is a diffeomorphism of $P$ onto $F(P)$. To see this, transport the structure of $P$ to $F(P)$ through the homeomorphism $F$. In this structure $F \colon P \to F(P)$ is a diffeomorphism, and the inclusion of $F(P)$ is $F$ composed with the inverse diffeomorphism, so it is an immersion and a homeomorphism onto its image. By @thm:sie-proper-embedding the torus $X(S^1 \times S^1) \subseteq \mathbb{R}^3$ of @sec:sie-embeddings is an embedded submanifold.

::: proposition prop:sie-graph (Graphs are embedded submanifolds) {lean="none: this library has not stated it yet"}
Let $U \subseteq \mathbb{R}^m$ be open and $f \colon U \to \mathbb{R}^n$ smooth. The graph $\Gamma(f) = \{ (\mathbf{x}, f(\mathbf{x})) : \mathbf{x} \in U \}$ is an embedded submanifold of $\mathbb{R}^{m+n}$ of dimension $m$.
:::

::: proof
The map $\varphi(\mathbf{x}, \mathbf{y}) = (\mathbf{x}, \mathbf{y} - f(\mathbf{x}))$ is a diffeomorphism of $U \times \mathbb{R}^n$ onto itself, with the inverse $(\mathbf{x}, \mathbf{z}) \mapsto (\mathbf{x}, \mathbf{z} + f(\mathbf{x}))$. It maps $\Gamma(f)$ onto $U \times \{\mathbf{0}\}$. So it is a slice chart that covers all of $\Gamma(f)$, and @thm:sie-slice-chart applies.
:::

The chart $\hat\varphi$ of the graph is the projection $(\mathbf{x}, f(\mathbf{x})) \mapsto \mathbf{x}$, the chart of @prop:smf-graph-charts. So the structure of Chapter 1 is the unique embedded one. The same holds for the sphere. The upper hemisphere $\{ z > 0 \}$ of $S^2$ is the graph of $\sqrt{1 - x^2 - y^2}$ over the open disc, so each point of $S^2$ has a slice chart, and the structure of @thm:smf-sphere is the embedded one.

Open subsets are embedded submanifolds of codimension $0$, with the identity charts as slice charts. A single point is an embedded submanifold of dimension $0$, with a chart centred at it. The figure eight $E$ of @prop:sie-figure-eight is not an embedded submanifold of dimension $1$, in any structure. @exr:sie-eight-not-submanifold asks for the proof.

## Tangent spaces of submanifolds

Let $S \subseteq M$ be an embedded submanifold and $p \in S$. The differential $d\iota_p \colon T_pS \to T_pM$ is one to one, and we identify $T_pS$ with its image, a subspace of dimension $k$ of $T_pM$.

::: proposition prop:sie-tangent-subspace (The tangent space of a submanifold) {lean="none: this library has not stated it yet"}
Let $S \subseteq M$ be an embedded submanifold of dimension $k$ and $p \in S$.

1. In a slice chart $(U, \varphi) = (U, x^1, \dots, x^m)$ at $p$, the subspace $T_pS$ is spanned by $\partial/\partial x^1|_p, \dots, \partial/\partial x^k|_p$.
2. A vector $v \in T_pM$ lies in $T_pS$ exactly when $v = \gamma'(0)$ for a smooth curve $\gamma \colon (-\varepsilon, \varepsilon) \to M$ with $\gamma(0) = p$ and $\gamma(t) \in S$ for all $t$.
:::

::: proof
*Part 1.* In the charts $\hat\varphi$ and $\varphi$ the inclusion is $\mathbf{x} \mapsto (\mathbf{x}, \mathbf{0})$. By @prop:tgt-jacobian, $d\iota_p$ maps the coordinate vector $\partial/\partial \hat{x}^i|_p$ of $\hat\varphi$ to $\partial/\partial x^i|_p$ for $i \le k$.

*Part 2.* If $\gamma$ is a smooth curve in $M$ with values in $S$, then for small $t$ the point $\gamma(t)$ lies in $U \cap S$, so the last $m - k$ components of $\varphi \circ \gamma$ vanish. By @def:tgt-velocity, $\gamma'(0) = \sum_i (x^i \circ \gamma)'(0) \, \partial/\partial x^i|_p$, and the terms with $i > k$ vanish, so $\gamma'(0) \in T_pS$ by part 1. Conversely, for $v = \sum_{i \le k} a^i \, \partial/\partial x^i|_p$, the curve $\gamma(t) = \varphi^{-1}\big( \varphi(p) + t(a^1, \dots, a^k, 0, \dots, 0) \big)$ has values in $S$ by @eq:sie-slice, for small $t$, and $\gamma'(0) = v$.
:::

For $S^2 \subseteq \mathbb{R}^3$ the second part gives back the tangent plane of @ex:tgt-sphere-velocities: the velocities of curves on the sphere at $p$ are the vectors orthogonal to $p$. @sec:sie-level-sets gives a third description, as a kernel.

::: check chk:sie-submanifolds
1. Give a slice chart for the $x$-axis in $\mathbb{R}^2$ at each point. What are the charts $\hat\varphi$?
2. Is the closed half-line $\{ (x, 0) : x \ge 0 \}$ an embedded submanifold of $\mathbb{R}^2$?
3. Let $S$ be the parabola $y = x^2$. Which vectors at $(1, 1)$ lie in $T_{(1,1)}S$?
:::
