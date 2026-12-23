---
title: Quasi-geodesics
---

A quasi-isometry maps a geodesic to a path that may have jumps. What is still true for this image?

::: definition def:qiso-quasi-geodesic (Quasi-geodesic)
A **quasi-geodesic** in a metric space $X$ is a quasi-isometric embedding $\gamma \colon I \to X$ of an interval $I \subseteq \mathbb{R}$.
:::

So images of quasi-geodesics under quasi-isometric embeddings are quasi-geodesics. But they need not stay near a geodesic (@fig:qiso-spiral).

::: figure fig:qiso-spiral {fig=g17-qiso-spiral width=1.0}
The spiral $\gamma(t) = t(\cos \log t, \sin \log t)$ for $1 \leq t \leq T$ with $T = e^{2\pi}$, and the segment from $\gamma(1)$ to $\gamma(T)$. (a) The whole curve. The dark point is $\gamma(Te^{-\pi/2})$, at the distance $0.2079 \, T$ below the segment. (b) The part near $0$, enlarged by the factor $e^{\pi} = 23.14$. It is the same curve, turned by $\pi$.
:::

::: proposition prop:qiso-spiral (The logarithmic spiral)
Let $\gamma \colon [1, \infty) \to \mathbb{R}^2$, $\gamma(t) = t(\cos \log t, \sin \log t)$. Then
$$ |s - t| \leq |\gamma(s) - \gamma(t)| \leq \sqrt2 \, |s - t| \qquad \text{for all } s, t \geq 1 , $$ {#eq:qiso-spiral}
so $\gamma$ is a quasi-geodesic with $L = \sqrt2$ and $C = 0$. There is no constant $D$ such that for each $T$ the points $\gamma(t)$ with $1 \leq t \leq T$ are within $D$ of the segment from $\gamma(1)$ to $\gamma(T)$.
:::

::: proof
Since $|\gamma(t)| = t$, the triangle inequality gives the lower bound. The derivative $\gamma'(t) = (\cos \log t, \sin \log t) + (-\sin \log t, \cos \log t)$ is the sum of two orthogonal unit vectors, so it has length $\sqrt2$. This gives the upper bound.

Let $T = e^{2\pi k}$. Then $\gamma(1) = (1, 0)$ and $\gamma(T) = (T, 0)$. The point $\gamma(Te^{-\pi/2}) = (0, -Te^{-\pi/2})$ has a distance of at least $e^{-\pi/2} T > 0.2 \, T$ from the segment.
:::

In the hyperbolic plane this cannot happen. Chapter 4 shows that a quasi-geodesic in $\mathbb{H}^2$ stays within a distance of the geodesic between its ends that depends only on $L$ and $C$. This is the main tool of that chapter.

An infinite cyclic subgroup need not be a quasi-geodesic. In the Heisenberg group the central element $z$ satisfies $|z^{n^2}| \leq 4n$ (@prop:wmet-heisenberg-centre). So $n \mapsto z^n$ is not a quasi-isometric embedding of $\mathbb{Z}$.

::: check chk:qiso-quasigeodesics
1. Is $t \mapsto (t, \sqrt{t})$, $t \geq 0$, a quasi-geodesic in the plane? Is $t \mapsto (t, t^2)$ one?
2. A path in $\mathbb{Z}^2$ goes $n$ steps to the right and then $n$ steps up. It is a geodesic of the word metric. How far is its corner from the segment between its ends in the plane?
:::
