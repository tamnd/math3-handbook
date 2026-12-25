---
title: Embeddings
---

An injective immersion puts a copy of $M$ into $N$ with no corners and no self-crossings. It can still fail to be a good copy. The image can come back close to itself, so that the topology of the image as a subset of $N$ is not the topology of $M$. This section names the good case and gives two examples of the bad case.

## Smooth embeddings

::: definition def:sie-smooth-embedding (Smooth embedding)
A **smooth embedding** is a smooth map $F \colon M \to N$ that is an immersion and a [[top-embedding|topological embedding]], that is, a homeomorphism of $M$ onto the subspace $F(M)$ of $N$ (@def:tmap-embedding).
:::

::: lean def:sie-smooth-embedding
:::

The two conditions are independent. The cusp $t \mapsto (t^2, t^3)$ of @sec:sie-rank is a topological embedding of $\mathbb{R}$ into $\mathbb{R}^2$, with the continuous inverse $(x, y) \mapsto y^{1/3}$ on its image, but it is not an immersion at $0$. The two examples below are injective immersions that are not topological embeddings.

The figure eight $\beta(t) = (\sin 2t, \sin t)$ of @ex:sie-figure-eight, on the interval $(-\pi, \pi)$, is an injective immersion. Its image $E$ is the full curve, with the origin $\beta(0) = (0, 0)$ as the crossing point. As $t \to \pm\pi$ the point $\beta(t)$ comes back to the origin, along the other branch.

::: proposition prop:sie-figure-eight (The figure eight is not an embedding) {lean="none: this library has not stated it yet"}
The injective immersion $\beta \colon (-\pi, \pi) \to \mathbb{R}^2$, $\beta(t) = (\sin 2t, \sin t)$, is not a smooth embedding.
:::

::: proof
The image $E = \beta\big( (-\pi, \pi) \big)$ is also the image $\beta\big( [-\pi, \pi] \big)$ of a compact interval, since $\beta(\pm\pi) = (0, 0) = \beta(0)$. So $E$ is compact. The interval $(-\pi, \pi)$ is not compact. So $\beta$ is not a homeomorphism onto $E$.

A second proof shows where it fails, and @fig:sie-figure-eight draws it. The set $I = (-0.2, 0.2)$ is open in $(-\pi, \pi)$. If $\beta$ were a homeomorphism onto $E$, the set $\beta(I)$ would be open in $E$, so there would be a disc $D$ about the origin with $D \cap E \subseteq \beta(I)$. But $\beta(t) \to (0, 0)$ as $t \to \pi$, so $D$ contains points $\beta(t)$ with $t$ near $\pi$, and these are not in $\beta(I)$ since $\beta$ is injective.
:::

::: figure fig:sie-figure-eight {fig=g4-sie-figure-eight width=1.0}
The figure eight is not an embedding. (a) The image $E$ of $\beta(t) = (\sin 2t, \sin t)$ and a disc about the origin. The disc meets $E$ in a short arc through $\beta(0)$ and also in two arcs that come from the ends of the interval. (b) The preimage of the disc in $(-\pi, \pi)$: three intervals, one in the middle and two at the ends.
:::

In the figure, each disc about the origin pulls back to three pieces of $(-\pi, \pi)$, two of them at the ends. So the topology of $E$ near the origin is not the topology of the interval.

## The dense line on the torus

The torus $T^2 = S^1 \times S^1 \subseteq \mathbb{C}^2$ is a manifold of dimension $2$. A line of irrational slope winds around it and never closes, as @fig:sie-dense-line shows.

::: proposition prop:sie-dense-line (The dense line) {lean="none: this library has not stated it yet"}
Let $\alpha$ be an irrational number and let $\gamma \colon \mathbb{R} \to T^2$, $\gamma(t) = \big( e^{2\pi i t}, e^{2\pi i \alpha t} \big)$. Then $\gamma$ is an injective immersion, its image is dense in $T^2$, and $\gamma$ is not a smooth embedding.
:::

::: proof
*Immersion.* The velocity $\gamma'(t) = \big( 2\pi i e^{2\pi i t}, 2\pi i\alpha e^{2\pi i \alpha t} \big)$ is not zero.

*Injective.* If $\gamma(s) = \gamma(t)$, then $s - t$ and $\alpha(s - t)$ are integers. If $s \neq t$, then $\alpha = \alpha(s - t)/(s - t)$ is rational, which is false. So $s = t$.

*Dense.* For an integer $k$ let $\{k\alpha\}$ be the fractional part of $k\alpha$. The numbers $\{k\alpha\}$ for $k \in \mathbb{Z}$ are distinct, by the same argument. Fix $N \ge 1$. Among the $N + 1$ numbers $\{k\alpha\}$ for $0 \le k \le N$, two lie in the same interval $[j/N, (j+1)/N)$, by the pigeonhole principle. Their difference gives an integer $q$ with $0 < |q| \le N$ and $\{q\alpha\}$ in $(0, 1/N)$ or $(1 - 1/N, 1)$. So the multiples of $q\alpha$ modulo $1$ have steps shorter than $1/N$, and they meet each interval of length $1/N$. Now take a point $(e^{2\pi i a}, e^{2\pi i b})$ of $T^2$. The points $\gamma(a + k)$ for $k \in \mathbb{Z}$ are $(e^{2\pi i a}, e^{2\pi i (\alpha a + \alpha k)})$, and the second angles $\alpha a + \alpha k$ come within $1/N$ of $b$ modulo $1$. As $N$ is arbitrary, the point is a limit of points of $\gamma(\mathbb{R})$.

*Not an embedding.* Let $I = (-1/2, 1/2)$. Then $\gamma(I)$ is not open in the image $\gamma(\mathbb{R})$. Each neighbourhood of $\gamma(0)$ in $T^2$ contains points $\gamma(t)$ with $|t| \ge 1/2$. By the density argument applied with $a = 0$, $b = 0$, there are integers $k \ne 0$ with $\alpha k$ as close to an integer as we like, and then $\gamma(k)$ is close to $\gamma(0)$.
:::

::: figure fig:sie-dense-line {fig=g4-sie-dense-line width=1.0}
The line $\gamma(t)$ of slope $\alpha = \sqrt{2}$ on the torus, drawn in the square $[0, 1)^2$ of angles divided by $2\pi$, for $0 \le t \le 3$, $10$ and $40$. The segments come closer together as $t$ grows, and the image meets each small cell of the square.
:::

The image of $\gamma$ has the same points as a dense subset of $T^2$, but as a manifold it is a line. The topology of $T^2$ cannot see this, since each open set of $T^2$ meets the image in infinitely many short arcs.

## Proper injective immersions

Compactness, or more generally properness, rules out both examples. Recall that a continuous map is [[proper-map|proper]] when the preimage of each compact set is compact (@def:tcpt-proper).

::: theorem thm:sie-proper-embedding (Proper injective immersions are embeddings)
Let $F \colon M \to N$ be an injective immersion. If $F$ is proper, then $F$ is a smooth embedding and $F(M)$ is closed in $N$. In particular, each injective immersion of a compact manifold is a smooth embedding.
:::

::: proof
A manifold is Hausdorff and locally compact. A proper map into a locally compact Hausdorff space is closed, by @prop:tcpt-proper-closed. So $F$ maps closed sets to closed sets, and $F(M)$ is closed. The map $F \colon M \to F(M)$ is a continuous bijection, and it maps closed sets of $M$ to sets that are closed in $N$, so closed in $F(M)$. So its inverse is continuous, and $F$ is a homeomorphism onto $F(M)$. If $M$ is compact, the preimage of a compact set $K$ is a closed subset of $M$, because $K$ is closed in the Hausdorff space $N$, so it is compact and $F$ is proper.
:::

::: lean thm:sie-proper-embedding
:::

Injectivity is needed. The map $S^1 \to \mathbb{R}^2$, $e^{it} \mapsto (\sin 2t, \sin t)$, is an immersion of a compact manifold, but it is not injective, since $e^{i0}$ and $e^{i\pi}$ both go to the origin. The map $(e^{iu}, e^{iv}) \mapsto X(u, v)$ from $S^1 \times S^1$ to $\mathbb{R}^3$, with $X$ the torus of @eq:sie-upright-torus, is injective, and it is an immersion because $\partial X/\partial u$ and $\partial X/\partial v$ are independent. By @thm:sie-proper-embedding it is a smooth embedding.

Properness is sufficient, not necessary. The inclusion of the open interval $(0, 1)$ into $\mathbb{R}$ is a smooth embedding, since $(0, 1)$ has the subspace topology. It is not proper: the preimage of $[0, 1]$ is $(0, 1)$, which is not compact.

::: check chk:sie-embeddings
1. Is $t \mapsto (t, |t|)$ a smooth embedding of $\mathbb{R}$ into $\mathbb{R}^2$?
2. Is the map $t \mapsto (\cos t, \sin t)$ from $(0, 2\pi)$ to $\mathbb{R}^2$ a smooth embedding? Is it proper?
3. In @prop:sie-dense-line, what goes wrong if $\alpha = 1/2$?
:::
