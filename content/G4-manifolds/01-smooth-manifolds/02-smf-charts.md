---
title: Topological manifolds and charts
---

G1 defined a [[topological-manifold|topological manifold]] of dimension $n$ (@def:ury-manifold). It is a space $M$ with three properties:

1. $M$ is [[hausdorff-space|Hausdorff]]: two different points have disjoint open neighbourhoods;
2. $M$ is [[second-countable|second countable]]: its topology has a countable basis;
3. $M$ is locally Euclidean of dimension $n$: each point $p$ has an open neighbourhood $U$ with a homeomorphism $\varphi \colon U \to \varphi(U)$ onto an open set of $\mathbb{R}^n$.

The pair $(U, \varphi)$ in condition 3 is a chart, and $U$ is its domain. We write $\varphi = (x^1, \dots, x^n)$ for the coordinates of a chart, with upper indices, and call the functions $x^i \colon U \to \mathbb{R}$ the coordinate functions. A chart with $p \in U$ is a chart at $p$, and it is centred at $p$ when $\varphi(p) = 0$. A chart at $p$ gives a chart centred at $p$ after a translation of $\mathbb{R}^n$. This section looks at charts of the sphere and at the reasons for conditions 1 and 2.

## The stereographic charts of the sphere

Let $N = (0, 0, 1)$ and $S = (0, 0, -1)$ be the poles of $S^2$. The stereographic projection from $N$ takes a point $p \ne N$ of the sphere to the point where the line from $N$ through $p$ meets the plane $z = 0$ (@fig:smf-stereographic). The points of this line are $N + s(p - N)$, and the third coordinate $1 + s(z - 1)$ is $0$ at $s = 1/(1 - z)$. So
$$ \varphi_N(x, y, z) = \frac{(x, y)}{1 - z} , \qquad \varphi_S(x, y, z) = \frac{(x, y)}{1 + z} , $$ {#eq:smf-stereographic}
where $\varphi_S$ is the projection from $S$, defined in the same way on $S^2 \setminus \{ S \}$.

::: figure fig:smf-stereographic {fig=g4-smf-stereographic width=1.0}
(a) The stereographic projections of a point $p$ of the sphere from the north pole $N$ and from the south pole $S$ to the plane of the equator. (b) The section by the plane through $N$, $S$ and $p$: the two images lie on one ray from $0$, at the distances $r$ and $1/r$.
:::

::: example ex:smf-stereographic (The inverse of the stereographic chart)
We check that $\varphi_N$ is a homeomorphism from $U_N = S^2 \setminus \{ N \}$ onto $\mathbb{R}^2$, with the inverse
$$ \varphi_N^{-1}(\mathbf{u}) = \frac{\big( 2u^1, \ 2u^2, \ \lVert \mathbf{u} \rVert^2 - 1 \big)}{\lVert \mathbf{u} \rVert^2 + 1} . $$ {#eq:smf-stereo-inverse}
Call the right side $\sigma(\mathbf{u})$ and write $s = \lVert \mathbf{u} \rVert^2$. The point $\sigma(\mathbf{u})$ lies on the sphere, since $4s + (s - 1)^2 = (s + 1)^2$, and its third coordinate $(s - 1)/(s + 1)$ is less than $1$. Its first two coordinates are $2\mathbf{u}/(s + 1)$, and $1 - (s - 1)/(s + 1) = 2/(s + 1)$, so $\varphi_N(\sigma(\mathbf{u})) = \mathbf{u}$.

In the other order, let $p = (x, y, z) \in U_N$ and $\mathbf{u} = \varphi_N(p)$. Then $s = (x^2 + y^2)/(1 - z)^2 = (1 - z^2)/(1 - z)^2 = (1 + z)/(1 - z)$. So $s + 1 = 2/(1 - z)$ and $s - 1 = 2z/(1 - z)$, and $\sigma(\mathbf{u}) = (x, y, z)$. Both maps are continuous, as quotients of polynomials with denominators that are not $0$. So $\varphi_N$ is a homeomorphism. The same computation with $z$ replaced by $-z$ works for $\varphi_S$. G1 did the case of the circle in @prop:tmap-stereographic.
:::

The two charts $(U_N, \varphi_N)$ and $(U_S, \varphi_S)$ cover $S^2$. So $S^2$ is locally Euclidean of dimension $2$. It is Hausdorff and second countable as a subspace of $\mathbb{R}^3$. So $S^2$ is a topological manifold of dimension $2$. In the same way the stereographic projections of $S^n \subseteq \mathbb{R}^{n+1}$ from the two poles $(0, \dots, 0, \pm 1)$ are charts onto $\mathbb{R}^n$, given by the same formulas with $(x^1, \dots, x^n)$ in place of $(x, y)$.

## Why Hausdorff

Each subspace of $\mathbb{R}^N$ is Hausdorff. Spaces built by gluing need not be. G1 built the line with two origins $L$ by gluing two copies of $\mathbb{R}$ at each point $x \ne 0$ (@prop:spq-two-origins). Write $0_1$ and $0_2$ for the two origins. The sets $U_1 = L \setminus \{ 0_2 \}$ and $U_2 = L \setminus \{ 0_1 \}$ are open, and each is a copy of $\mathbb{R}$. So $L$ is locally Euclidean of dimension $1$, and it is second countable. But each neighbourhood of $0_1$ meets each neighbourhood of $0_2$, and the sequence $1/n$ converges to both origins (@fig:smf-two-origins).

::: figure fig:smf-two-origins {fig=g4-smf-two-origins width=0.85}
The line with two origins. The points $1, \frac12, \frac13, \dots$ converge to $0_1$ and to $0_2$. The charts $U_1$ and $U_2$ each contain one origin, and together they cover the line.
:::

A limit that is not unique breaks much of analysis. A function on $L$ that is $0$ at $0_1$, $1$ at $0_2$ and continuous elsewhere cannot be continuous at both origins. Later chapters build global objects, such as a metric or an integral, by gluing local pieces. These constructions need limits to be unique, and they need compact sets to be closed. Condition 1 gives both, by G1.

## Why second countable

The long line of G1 (@prop:metz-long-line) is Hausdorff, and each of its points has a neighbourhood homeomorphic to an open interval of $\mathbb{R}$. It is too long to have a countable basis. G1 showed that it is not metrizable and not paracompact. A topological manifold, with condition 2, is paracompact, and it has partitions of unity (@thm:ury-partition). Chapter 4 builds smooth partitions of unity on each smooth manifold, and many constructions of this book need them. The long line has no such partitions, and condition 2 excludes it.

Condition 2 has a second use. A second countable space has at most countably many components, and so has each of its open sets. An uncountable set with the discrete topology is locally Euclidean of dimension $0$, Hausdorff and not second countable. Condition 2 excludes it too, and so it excludes the disjoint union of uncountably many lines.

## The dimension

The number $n$ in condition 3 is the dimension of $M$. Could a nonempty space have charts onto open sets of $\mathbb{R}^n$ and of $\mathbb{R}^m$ with $m \ne n$? A nonempty open set of $\mathbb{R}^n$ and one of $\mathbb{R}^m$ are never homeomorphic when $m \ne n$. This is the invariance of dimension, a theorem of Brouwer [@brouwer1911b]. Its proof for open sets needs the tools of algebraic topology, and G5 proves it. For smooth manifolds the question is easier. Chapter 2 proves that a diffeomorphism between open sets of $\mathbb{R}^n$ and $\mathbb{R}^m$ forces $m = n$, by the chain rule. So the dimension of a smooth manifold is well defined, and we write $\dim M = n$. We call a manifold of dimension $n$ an $n$-manifold.

::: check chk:smf-charts
1. Find $\varphi_N(0, 0.6, 0.8)$ and $\varphi_S(0, 0.6, 0.8)$, and check that the second is the first divided by its length squared.
2. Find $\varphi_N^{-1}(1, 0)$ and $\varphi_N^{-1}(0, 0)$.
3. Is the union of the two coordinate axes in $\mathbb{R}^2$, with the subspace topology, locally Euclidean of dimension $1$? Look at the origin.
:::
