---
title: Connectedness as an invariant
---

A homeomorphism keeps each property defined by open sets. So connectedness, path-connectedness, the number of components and local connectedness are topological properties. They tell spaces apart, and most often they do so after a point is removed.

N3 defines a cut point of a connected metric space $X$ as a point $p$ for which $X \setminus \{ p \}$ is not connected (@def:mcon-cut-point). The definition and @prop:mcon-cut-points hold in each topological space with the same proof, since that proof uses only homeomorphisms and images of connected sets. A homeomorphism $h \colon X \to Y$ restricts to a homeomorphism from $X \setminus \{ p \}$ onto $Y \setminus \{ h(p) \}$, and these two spaces have the same number of components.

In this way N3 shows that $\mathbb{R}$ and $\mathbb{R}^2$ are not homeomorphic (@ex:mcon-line-plane). The same idea, used near a point, gives more.

::: proposition prop:tcon-r-r2 (Open sets of the line and of the plane)
Let $n \ge 2$. No nonempty open subset of $\mathbb{R}$ is homeomorphic to an open subset of $\mathbb{R}^n$.
:::

::: proof
Let $U \subseteq \mathbb{R}$ be open and not empty, and let $h \colon U \to V$ be a homeomorphism onto an open set $V$ of $\mathbb{R}^n$. Take $p \in U$. The set $V$ holds an open ball $B$ about $h(p)$. The set $W = h^{-1}(B)$ is open in $U$, so open in $\mathbb{R}$, and it is connected, as the image of $B$ under the continuous map $h^{-1}$. So $W$ is an open interval about $p$, and $W \setminus \{ p \}$ is not connected. The map $h$ restricts to a homeomorphism from $W \setminus \{ p \}$ onto $B \setminus \{ h(p) \}$. This set is path-connected by the argument of @ex:mcon-line-plane, so it is connected, which is false.
:::

So the dimension of a space near a point can be seen with connectedness, at least the difference between $1$ and $n \ge 2$. Between $2$ and $3$ this tool fails: removing a point or finitely many points leaves $\mathbb{R}^2$ and $\mathbb{R}^3$ connected. The fundamental group of G5 tells them apart: a loop round the removed point in the plane cannot shrink to a point, and in space it can.

For spaces made of arcs, we can count. For each $k$, count the points $p$ for which $X \setminus \{ p \}$ has exactly $k$ components. A homeomorphism keeps each of these numbers. @fig:tcon-cut-points marks the points of four such spaces. The segment has two points with $k = 1$ and all others with $k = 2$. The letter Y has one point with $k = 3$. The figure eight has one point with $k = 2$, and the theta curve has no cut point at all. So no two of the four spaces are homeomorphic.

::: figure fig:tcon-cut-points {fig=g1-tcon-cut-points width=1}
Four spaces made of arcs, with the number of components left when a marked point is removed: (a) a segment, (b) the letter Y, (c) the figure eight, (d) the theta curve. At an unmarked point of an arc of (b), (c) and (d), the number is $2$, $1$ and $1$.
:::

The theta curve and the circle both have no cut point. Remove two points: some pair leaves the theta curve connected, and each pair splits the circle (@exr:tcon-interval-square).

::: check chk:tcon-invariants
1. Show that $[0, 1)$ and $(0, 1)$ are not homeomorphic.
2. Show that the letters L and O are not homeomorphic.
3. Show that $\mathbb{R}$ and $[0, 1]$ are not homeomorphic.
:::
