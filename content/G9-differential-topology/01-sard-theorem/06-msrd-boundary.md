---
title: Regular values and boundaries
---

From here on all maps are smooth, and Sard's theorem in the form of G4 is enough (@thm:pou-sard).

::: corollary cor:msrd-dense (Regular values are dense) {lean="none: Mathlib has no regular values of maps between manifolds"}
Let $N$ be a smooth manifold, and let $f_j \colon M_j \to N$ for $j = 1, 2, \dots$ be countably many smooth maps from smooth manifolds. The points of $N$ that are regular values of all $f_j$ form a dense set, and the other points have measure zero. If one map $f \colon M \to N$ is [[proper-map|proper]], then the set of its regular values is also open.
:::

::: proof
The critical values of each $f_j$ have measure zero, and so has their countable union. A set of measure zero has a dense complement. Let $f$ be proper. Near a point where $df_p$ is onto, some minor of the Jacobian matrix is not $0$, so $df$ stays onto. Hence the critical points form a closed set. A proper map to a manifold is closed (@prop:tcpt-proper-closed), so the critical values form a closed set.
:::

If $M$ is compact, every map is proper. If $f$ is not proper, the regular values need not form an open set: see @chk:msrd-boundary.

## Preimages in a manifold with boundary

Let $X$ be a smooth $m$-manifold with boundary and $f \colon X \to N$ a smooth map to an $n$-manifold without boundary. Near a boundary point $f$ is, in a chart, the restriction of a smooth map on an open set of $\mathbb{R}^m$ to the half-space $\mathbb{H}^m$ (@def:smf-half-space). The map $\partial f$ is the restriction of $f$ to $\partial X$, a manifold of dimension $m - 1$ (@thm:smf-boundary-manifold; for $m = 1$ a discrete set). A value $c$ is regular for $f$ if $df_p$ is onto for each $p \in f^{-1}(c)$, also for $p \in \partial X$.

::: theorem thm:msrd-preimage-boundary (Preimages with boundary) {lean="none: Mathlib has no preimage theorem for regular values"}
Let $c \in N$ be a regular value of $f$ and of $\partial f$. Then $S = f^{-1}(c)$ is empty or a smooth manifold with boundary of dimension $m - n$. It is a closed subset of $X$, and $\partial S = S \cap \partial X$.
:::

::: proof
The set $S$ is closed since $f$ is continuous. If $n = 0$, then $S$ is a union of components of $X$. Let $n \geq 1$. In the interior of $X$ the claim is @thm:sie-regular-level-set: near each point of $S$ there are coordinates $x$ of $X$ in which $S$ is given by $x^1 = \dots = x^n = 0$.

Let $p \in S \cap \partial X$. Take a chart of $X$ with $p \mapsto 0 \in \mathbb{H}^m$ and a chart of $N$ with $c \mapsto 0 \in \mathbb{R}^n$. In these charts $f$ is the restriction of a smooth map $F \colon O \to \mathbb{R}^n$ on an open set $O \ni 0$ of $\mathbb{R}^m$. The derivative of $\partial f$ at $0$ consists of the first $m - 1$ columns of $DF(0)$. It is onto because $c$ is a regular value of $\partial f$. So $n \leq m - 1$, and after a permutation of $x^1, \dots, x^{m-1}$ the first $n$ columns form an invertible matrix. Then
$$ \Phi(x) = \bigl( F^1(x), \dots, F^n(x), \, x^{n+1}, \dots, x^m \bigr) $$ {#eq:msrd-boundary-chart}
has an invertible derivative at $0$, so it is a diffeomorphism of a neighbourhood of $0$ onto an open set (@thm:inverse-function). It does not change the last coordinate $x^m$. So it maps the points with $x^m \geq 0$ to such points, and it gives a new chart of $X$ at $p$. In this chart $S$ is the set
$$ y^1 = \dots = y^n = 0 , \qquad y^m \geq 0 . $$
The coordinates $(y^{n+1}, \dots, y^m)$ are a chart of $S$ onto an open set of $\mathbb{H}^{m-n}$. The boundary points of $S$ are the points with $y^m = 0$, and these are the points in $\partial X$. All these charts are restrictions of charts of $X$ to coordinate planes, so the transition maps are smooth. The space $S$ is Hausdorff and second countable as a subspace of $X$.
:::

At a boundary point the regularity of $\partial f$ implies that of $f$. The converse is false, and the condition on $\partial f$ is needed.

::: example ex:msrd-touching (A level that touches the boundary)
Let $X = \mathbb{H}^2$ be the half-plane $y \geq 0$, and let $f(x, y) = y + x^2$. The derivative $(2x, 1)$ is never $0$, so $0$ is a regular value of $f$. But $\partial f(x) = x^2$, and $0$ is a critical value of $\partial f$. The set $f^{-1}(0)$ is the point $(0, 0)$, a manifold of dimension $0$. The theorem would give dimension $1$. For $f(x, y) = y - x^2$ the preimage of $0$ is a parabola, without boundary points, although it meets $\partial X$ at the origin.
:::

By @cor:msrd-dense, applied to $f$ on the interior of $X$ and to $\partial f$, almost every $c \in N$ satisfies both conditions. Chapters 2 to 4 use the theorem in this way.

::: proposition prop:msrd-sublevel (Sublevel sets) {lean="none: Mathlib has no preimage theorem for regular values"}
Let $M$ be a smooth $n$-manifold without boundary with $n \geq 1$, and let $c$ be a regular value of a smooth function $f \colon M \to \mathbb{R}$. Then $M_c = \{ p \in M : f(p) \leq c \}$ is empty or a smooth $n$-manifold with boundary, and $\partial M_c = f^{-1}(c)$.
:::

::: proof
The set $f < c$ is open in $M$, so it is an $n$-manifold. Let $f(p) = c$. In a chart at $p$ some partial derivative of $f$ is not $0$, say $\partial f/\partial x^n$. By the inverse function theorem the functions $x^1, \dots, x^{n-1}, c - f$ are coordinates of $M$ near $p$. In them $M_c$ is given by the condition that the last coordinate is at least $0$. So they give a chart of $M_c$ onto an open set of $\mathbb{H}^n$, and it maps the points with $f = c$ to $\partial\mathbb{H}^n$. All these charts are restrictions of charts of $M$ to $M_c$, so the transition maps are smooth. The space $M_c$ is Hausdorff and second countable as a subspace of $M$.
:::

If $M$ itself has a boundary that meets $f^{-1}(c)$, then corners can appear: take the closed disc and the function $y$ with $c = 0$. Chapters 6 and 7 avoid this: there $f$ is constant on each component of the boundary.

::: check chk:msrd-boundary
1. Find a smooth function on $\mathbb{R}$ whose critical values are dense in $\mathbb{R}$. Why is the set of its regular values not open?
2. Let $X$ be the closed unit disc and $f(x, y) = x$. For which $c$ is $f^{-1}(c)$ a manifold with the boundary $f^{-1}(c) \cap \partial X$?
3. Let $f \colon M \to \mathbb{R}$ be smooth and proper with $f \geq 0$. Show that $M_c$ is compact for each $c$.
:::
