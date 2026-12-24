---
title: Proper morphisms
---

## Closed for every base

The hyperbola $xy = 1$ is a closed subset of the plane. Its shadow on the $y$-axis is the line without the origin, and this is not closed (@fig:vlc-not-closed). When $y$ goes to $0$, the point $(1/y, y)$ of the hyperbola goes to infinity in the direction of $x$. The $x$-line has no point at infinity that could catch it.

::: figure fig:vlc-not-closed {fig=g13-vlc-not-closed width=0.95}
The hyperbola $xy = 1$ and its projection to the $y$-axis. Left: in $\mathbb{A}^1 \times \mathbb{A}^1$ the shadow misses the point $0$. Right: with the projective line in place of the horizontal line, the closure of the hyperbola has one more point $\infty$ over $y = 0$. The shadow is the whole axis. The picture shows the point $\infty$ on both sides, and it is one point.
:::

The morphism $\mathbb{A}^1_k \to \operatorname{Spec} k$ itself is a closed map, because its target is one point. The defect shows only after the base change from $\operatorname{Spec} k$ to the $y$-line. So the definition must speak of all base changes.

::: definition def:vlc-proper (Proper morphism)
Let $f : X \to S$ be a morphism of schemes.

1. $f$ is *closed* if $f(Z)$ is closed in $S$ for each closed subset $Z$ of $X$. It is a **universally closed morphism** if for each morphism $S' \to S$ the base change $X \times_S S' \to S'$ is closed.
2. $f$ is a **proper morphism** if it is separated, of finite type and universally closed. Then we call $X$ *proper over* $S$.
:::

::: lean def:vlc-proper
:::

In topology a continuous map is [[proper-map|proper]] if the preimages of compact sets are compact (@def:tcpt-proper). A proper map to a locally compact Hausdorff space is closed (@prop:tcpt-proper-closed), and this remains so after a base change. The definition for schemes keeps this consequence and makes it the condition. The definition of a [[complete-variety|complete variety]] in G7 asks that the projections $X \times Y \to Y$ are closed. There @def:mrat-complete treats quasi-projective varieties, and @sec:vspc-complete treats all varieties. This is the case $S = \operatorname{Spec} k$, with varieties as base changes. In @exr:vlc-g7 you show that a variety is complete if its scheme is proper over $k$.

::: proposition prop:vlc-finite-proper (Finite morphisms and the affine line)
1. Finite morphisms are proper. In particular closed immersions are proper.
2. For $n \ge 1$ and a nonempty scheme $S$ the morphism $\mathbb{A}^n_S \to S$ is not proper.
:::

::: proof
1. A finite morphism is affine, so it is separated and of finite type. Every base change is finite by @prop:mph-finite-local, and finite morphisms are closed by @prop:mph-finite-closed.
2. Let $s \in S$ and $k = \kappa(s)$. If $\mathbb{A}^n_S \to S$ is proper, then its base change along $\operatorname{Spec} k[y] \to \operatorname{Spec} k \to S$ is closed. This is the projection $\operatorname{Spec} k[x_1, \dots, x_n, y] \to \operatorname{Spec} k[y]$. The image of $V(x_1y - 1)$ is $D(y)$, which is not closed.
:::

::: lean prop:vlc-finite-proper
:::

A finite morphism has finite fibres, and $\mathbb{P}^1_k \to \operatorname{Spec} k$ has an infinite fibre. We shall see in @sec:vlc-valuative-proper that it is proper. On the other side, a proper morphism with affine source and target is finite [@stacksproject2026, Tag 01WN]. In @exr:vlc-proper-affine you prove this over a field. So over a field an affine scheme of finite type and positive dimension always has missing points at infinity.

::: proposition prop:vlc-proper-rules (Rules for proper morphisms)
1. Proper morphisms are local on the target. Base changes and composites of proper morphisms are proper.
2. Let $X$ be proper over $S$ and $Y$ separated over $S$. Then each $S$-morphism $u : X \to Y$ is proper.
:::

::: proof
1. Part 1 holds for separated morphisms and for morphisms of finite type (@prop:vlc-separated-rules, @prop:mph-finite-type-permanence). For an open cover of $S$, a subset of $S$ is closed if its part in each member is closed there. So "universally closed" is local on the target. A base change of a base change is a base change of the first morphism. A composite of closed morphisms is closed. The base change of $g \circ f$ is the composite of base changes of $f$ and of $g$.
2. By @prop:vlc-graph the morphism $u$ is a closed immersion followed by a base change of $X \to S$. Both are proper.
:::

::: lean prop:vlc-proper-rules
:::

::: proposition prop:vlc-image (Images of proper schemes) {lean="none: the proof is long and is left to a later pass"}
Let $X$ be proper over $S$, let $Y$ be separated over $S$, and let $u : X \to Y$ be an $S$-morphism. Then $u(X)$ is closed in $Y$. If $Y$ is of finite type over $S$, then $u(X)$ with its reduced structure is proper over $S$.
:::

::: proof
By @prop:vlc-proper-rules $u$ is proper, so $u(X)$ is closed. Let $Z = u(X)$ with its reduced structure, and let $Y$ be of finite type over $S$. Then $Z \to Y \to S$ is separated and of finite type. Let $S' \to S$ be a morphism, and let $C$ be a closed subset of $Z' = Z \times_S S'$. The preimage of $Z$ under $u$ is $X$, so $X' = X \times_S S' \to Y \times_S S'$ has its image in the closed set $Z'$. It maps onto $Z'$: a point $z'$ of $Z'$ lies over some $z \in Z$ and some $s' \in S'$, and $z = u(x)$. By @prop:fpr-points, applied to $X' = X \times_Y (Y \times_S S')$, there is a point of $X'$ over $x$ and $z'$. So $C$ and its preimage in $X'$ have the same image in $S'$. Since $X$ is proper over $S$, this is a closed set.
:::

So a proper scheme over $k$ is closed in each separated scheme that contains it. An open subscheme of a connected separated scheme over $k$ is proper over $k$ only if it is empty or everything. Compare this with a compact subset of a connected Hausdorff space.

## Functions on a proper scheme

On a compact connected Riemann surface every holomorphic function is constant. The reason is that $|f|$ has a maximum. For schemes the point $\infty$ of the projective line takes the place of the maximum.

::: proposition prop:vlc-constants (Regular functions are constant) {lean="none: the proof is long and is left to a later pass"}
Let $k$ be a field, and let $X$ be a nonempty scheme that is proper over $k$, geometrically connected and geometrically reduced. Then $k \to \Gamma(X, \mathcal{O}_X)$ is an isomorphism.
:::

::: proof
*The case of an algebraically closed field $k$.* Here $X$ is connected and reduced. Let $f \in \Gamma(X, \mathcal{O}_X)$. It gives a $k$-morphism $X \to \mathbb{A}^1_k \subset \mathbb{P}^1_k$. By @prop:vlc-image its image $C$ is closed, because $\mathbb{P}^1_k$ is separated over $k$. It does not contain $\infty$. So it is not the whole line, and it is a finite set of closed points. Since $X$ is connected and not empty, $C$ is one closed point $c$ of $\mathbb{A}^1_k$. Its residue field is $k$, so $c \in k$. The function $f - c$ has the value $0$ at each point of $X$. On each affine open set it is nilpotent, and $X$ is reduced, so $f = c$.

*Functions and field extensions.* Let $k$ be any field, $K$ an algebraic closure of $k$, and $X_K = X \times_k \operatorname{Spec} K$. The scheme $X$ is separated and quasi-compact. So it has a finite cover by affine open sets $U_i$ with affine intersections, and the sequence @eq:vlc-sections is exact. It is a sequence of vector spaces over $k$, and $K \otimes_k {-}$ keeps it exact. The tensor product commutes with the finite products. So the result is the sequence @eq:vlc-sections for the cover of $X_K$ by the $(U_i)_K$, and
$$ K \otimes_k \Gamma(X, \mathcal{O}_X) = \Gamma(X_K, \mathcal{O}_{X_K}) . $$ {#eq:vlc-functions-base-change}

*The general case.* The scheme $X_K$ is proper over $K$, connected and reduced. By the first part the right side of @eq:vlc-functions-base-change is $K$. So $\Gamma(X, \mathcal{O}_X)$ has dimension $1$ over $k$. It contains the image of $k$, which is not $0$. So it is equal to $k$.
:::

::: example ex:vlc-constants-fail (Each hypothesis is needed)
1. $\operatorname{Spec}\mathbb{C}$ is proper over $\mathbb{R}$, connected and reduced. It is not geometrically connected, and its functions are $\mathbb{C}$.
2. $\operatorname{Spec} k[\varepsilon]/(\varepsilon^2)$ is proper and geometrically connected. It is not reduced, and $\varepsilon$ is not in $k$.
3. $\mathbb{A}^1_k$ is geometrically connected and geometrically reduced. It is not proper, and its functions are $k[x]$.
:::

::: check chk:vlc-proper
1. Is $\operatorname{Spec}\mathbb{Z}[i] \to \operatorname{Spec}\mathbb{Z}$ proper? Is $\operatorname{Spec}\mathbb{Z}[1/2] \to \operatorname{Spec}\mathbb{Z}$ proper?
2. The line with two origins maps to $\mathbb{A}^1_k$ by $t$. Show that this morphism is universally closed and of finite type. Which condition of @def:vlc-proper fails?
3. Let $X$ be proper over $k$ and connected, with more than one point. Show that $X$ is not affine.
4. In the proof of @prop:vlc-constants, where do we use that $X$ is of finite type over $k$?
:::
