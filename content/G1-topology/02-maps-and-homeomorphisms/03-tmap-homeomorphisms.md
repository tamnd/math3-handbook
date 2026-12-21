---
title: Homeomorphisms
---

Two spaces are the same for topology when a bijection matches their open sets. N3 defines this for metric spaces (@def:mcont-homeomorphism), and the definition needs only continuity.

::: definition def:tmap-homeomorphism (Homeomorphism)
A **homeomorphism** $f \colon X \to Y$ is a bijection such that $f$ and its inverse $f^{-1}$ are continuous. Then $X$ and $Y$ are **homeomorphic**, and we write $X \cong Y$.
:::

::: lean def:tmap-homeomorphism
:::

A bijection $f$ is a homeomorphism exactly when, for each $U \subseteq X$, the set $f(U)$ is open in $Y$ exactly when $U$ is open in $X$: the preimage of $U$ under $f^{-1}$ is $f(U)$. So $f$ carries the topology of $X$ onto the topology of $Y$. The inverse of a homeomorphism and the composite of two homeomorphisms are homeomorphisms, by @prop:tmap-composition, so $\cong$ is reflexive, symmetric and transitive. A [[topological-property]] is now a property of spaces that each homeomorphism keeps, such as being discrete, having a countable basis, or being metrizable.

::: example ex:tmap-interval-line (An interval and the line)
The map $t \mapsto \tan(\pi (t - \tfrac12))$ is a continuous bijection from $(0, 1)$ onto $\mathbb{R}$, with the continuous inverse $x \mapsto \tfrac12 + \tfrac1\pi \arctan x$. So $(0, 1) \cong \mathbb{R}$. With the affine maps $t \mapsto a + (b - a) t$, each open interval $(a, b)$ is homeomorphic to $\mathbb{R}$. Being bounded is not a topological property.
:::

The circle $S^1 = \{ (u, v) \in \mathbb{R}^2 : u^2 + v^2 = 1 \}$ without one point is homeomorphic to the line. The map draws a line from the north pole $N = (0, 1)$ through $p$ and takes the point where it meets the axis $v = 0$, as in @fig:tmap-stereographic.

::: proposition prop:tmap-stereographic (Stereographic projection)
The map $\sigma(u, v) = u / (1 - v)$ is a homeomorphism from $S^1 \setminus \{ N \}$ onto $\mathbb{R}$, with the inverse
$$ \tau(t) = \Big( \frac{2t}{t^2 + 1}, \frac{t^2 - 1}{t^2 + 1} \Big) . $$
:::

::: proof
Both maps are continuous, as quotients of polynomials with denominators that are not zero, since $v \ne 1$ on $S^1 \setminus \{ N \}$. The point $\tau(t)$ lies on $S^1$, since $(2t)^2 + (t^2 - 1)^2 = (t^2 + 1)^2$, and $\tau(t) \ne N$. Next, $1 - (t^2 - 1)/(t^2 + 1) = 2/(t^2 + 1)$, so $\sigma(\tau(t)) = t$. For $(u, v)$ on $S^1$ with $v \ne 1$ and $t = u/(1 - v)$, we get $t^2 = (1 - v^2)/(1 - v)^2 = (1 + v)/(1 - v)$. So $t^2 + 1 = 2/(1 - v)$ and $t^2 - 1 = 2v/(1 - v)$, and $\tau(t) = (u, v)$. So $\sigma$ and $\tau$ are inverse bijections.
:::

::: figure fig:tmap-stereographic {fig=g1-tmap-stereographic width=0.95}
Stereographic projection. The line from $N$ through a point $p$ of the circle meets the axis at $\sigma(p)$. Points near $N$ go far out on the axis, and the lower half of the circle goes onto $(-1, 1)$.
:::

The same formula works on the sphere in $\mathbb{R}^{n+1}$ (@exr:mcon-sphere). A continuous bijection need not be a homeomorphism, and N3 gives an example (@ex:mcont-circle-bijection). In the language of open sets the reason is short.

::: example ex:tmap-wrap (Wrapping an interval round the circle)
The map $w(t) = (\cos 2\pi t, \sin 2\pi t)$ is a continuous bijection from $[0, 1)$ onto $S^1$. The set $U = [0, \tfrac14)$ is open in $[0, 1)$, as $(-1, \tfrac14) \cap [0, 1)$. Its image $w(U)$ is an arc that starts at $w(0) = (1, 0)$ and goes one way only. Each open set of $S^1$ that holds $(1, 0)$ also holds points $w(t)$ with $t$ near $1$, which are not in $w(U)$. So $w(U)$ is not open, and $w^{-1}$ is not continuous (@fig:tmap-wrap).
:::

::: figure fig:tmap-wrap {fig=g1-tmap-wrap width=0.95}
The map $w$ wraps $[0, 1)$ once round the circle. The open set $U = [0, \tfrac14)$ goes to a thick arc that ends at $w(0)$. The grey points $w(t)$ with $t$ near $1$ come close to $w(0)$ from below, outside $w(U)$.
:::

To prove that two spaces are not homeomorphic, we find a topological property that one has and the other does not. N3 counts the pieces that are left when a point is removed (@def:mcon-cut-point), and @fig:tmap-letters sorts the capital letters in this way. Within each box the letters are homeomorphic; Chapter 4 proves the invariants for topological spaces.

::: figure fig:tmap-letters {fig=g1-tmap-letters width=1}
The capital letters, drawn with thin strokes, in eight classes. A dot marks a point where three or more strokes meet. The letters in one box are homeomorphic, and letters in different boxes are not.
:::

Often a space sits inside another one as a copy.

::: definition def:tmap-embedding (Embedding)
A map $f \colon X \to Y$ is an **embedding** when it is injective and continuous, and the bijection $f \colon X \to f(X)$ is a homeomorphism, with the subspace topology on $f(X)$.
:::

::: lean def:tmap-embedding
:::

The inclusion of a subset $A \subseteq X$ is an embedding. For a continuous $g \colon \mathbb{R} \to \mathbb{R}$, the map $x \mapsto (x, g(x))$ is an embedding of $\mathbb{R}$ onto the graph of $g$, since its inverse is the restriction of the projection $(x, y) \mapsto x$. The map $w$ of @ex:tmap-wrap is injective and continuous, and it is not an embedding.

::: check chk:tmap-homeomorphisms
1. Find a homeomorphism from $(0, 1)$ onto $(0, \infty)$.
2. Is the identity map from $\mathbb{R}$ with the discrete topology to $\mathbb{R}$ with its usual topology a homeomorphism?
3. Show that a homeomorphism maps the closure of each set $A$ onto the closure of $f(A)$.
:::
