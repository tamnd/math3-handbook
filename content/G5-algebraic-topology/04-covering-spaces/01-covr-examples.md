---
title: Unwrapping
---

Chapter 2 computed $\pi_1(S^1)$ by lifting loops from the circle to the line, which lies over each short arc of the circle as a stack of copies of the arc. This section collects more maps of this kind. Each one unwraps a space into a simpler space, and loops become paths.

## Five pictures

Each example below is a map $p \colon \tilde{X} \to X$ onto a space $X$, with the following property. Each point of $X$ has an open neighbourhood $U$ whose preimage $p^{-1}(U)$ is a disjoint union of open sets, and $p$ maps each of them homeomorphically onto $U$. Section 4.2 names this property.

::: example ex:covr-line-circle (The line over the circle)
The map $p \colon \mathbb{R} \to S^1$ of @eq:fgrp-p is the first example. For the open arc $U_+ = S^1 \setminus \{ (-1, 0) \}$, the preimage is the union of the intervals $(k - \frac12, k + \frac12)$, $k \in \mathbb{Z}$, and the proof of @prop:fgrp-homotopy-lifting gives the inverse of $p$ on each of them. The arc $U_-$ works in the same way. The preimage of each point of $S^1$ is a copy of $\mathbb{Z}$, so $p$ has infinitely many sheets. @fig:covr-opening draws the line as a helix, with the points over $x_0 = (1, 0)$ marked.
:::

::: example ex:covr-power (The power maps of the circle)
Let $n \ge 1$, and write the circle as the unit complex numbers. The map $p_n \colon S^1 \to S^1$, $p_n(z) = z^n$, wraps the circle $n$ times round itself (@fig:covr-zn). Let $U$ be the circle without one point $w$. Its preimage is the circle without the $n$ points $z$ with $z^n = w$, which is a disjoint union of $n$ open arcs, and $p_n$ maps each arc homeomorphically onto $U$. Each point has $n$ preimages. The loop $\omega_1$ of @sec:fgrp-examples lifts to the path $s \mapsto e^{2\pi i s / n}$, which runs once round only $1/n$ of the circle. The loop $\omega_n$ lifts to the loop $\omega_1$.
:::

::: figure fig:covr-zn {fig=g5-covr-zn width=0.8}
The map $z \mapsto z^3$ as a covering. (a) The circle drawn as a coil that goes three times round, above the base circle. The three points over $1$ are $1$, $\zeta$ and $\zeta^2$, with $\zeta = e^{2 \pi i / 3}$, and the open arcs over the arc $U$ are thick. (b) The same map on the upper circle seen from above: each third of the circle wraps once round the base circle.
:::

::: example ex:covr-plane-torus (The plane over the torus)
Let $q \colon \mathbb{R}^2 \to T^2 = S^1 \times S^1$ be $q(x, y) = (p(x), p(y))$. Two points have the same image exactly when they differ by a vector of the lattice $\mathbb{Z}^2$. Let $U$ be the image of an open square of side $1$, such as $(x_1 - \frac12, x_1 + \frac12) \times (y_1 - \frac12, y_1 + \frac12)$. Its preimage is the union of the translates of the square by $\mathbb{Z}^2$, which are disjoint, and $q$ maps each translate homeomorphically onto $U$. A loop at $q(0, 0)$ lifts to a path from $(0, 0)$ to a lattice point $(m, n)$, and by @cor:fgrp-torus its class in $\pi_1(T^2) \cong \mathbb{Z}^2$ is $(m, n)$ (@fig:covr-torus-plane).
:::

::: figure fig:covr-torus-plane {fig=g5-covr-torus-plane width=0.9}
The plane over the torus. (a) The plane with the lattice $\mathbb{Z}^2$ and the squares of side $1$. The thick path is the lift from $(0, 0)$ of a loop in the torus, and it ends at the lattice point $(2, 1)$. (b) The same loop on the torus, drawn on the square of @fig:fgrp-torus-loops. It starts and ends at the corner, and it crosses the vertical edge once on the way, so the square cuts it into two pieces.
:::

::: example ex:covr-sphere-projective (The sphere over the projective plane)
Let $n \ge 1$. The projective space $\mathbb{R}P^n$ is the orbit space of $S^n$ under the group $\{ 1, -1 \}$, which acts by $x \mapsto -x$ (@sec:spq-groups). Let $p \colon S^n \to \mathbb{R}P^n$ be the quotient map, and let $x \in S^n$. The open set $V = \{ y \in S^n : y \cdot x > 0 \}$ is a hemisphere, and $-V$ is the opposite hemisphere, disjoint from $V$. The set $U = p(V)$ is open, since $p$ is open (@prop:spq-orbit-open), and $p^{-1}(U) = V \cup (-V)$. On $V$ the map $p$ is injective, continuous and open, so it is a homeomorphism onto $U$, and the same holds on $-V$. Each point of $\mathbb{R}P^n$ has two preimages, a pair of antipodal points (@fig:covr-sphere-rp2). For $n = 1$, $\mathbb{R}P^1$ is a circle and $p$ is the map $z \mapsto z^2$ of @ex:covr-power.
:::

::: figure fig:covr-sphere-rp2 {fig=g5-covr-sphere-rp2 width=0.85}
The sphere over the projective plane. (a) The sphere $S^2$ with three pairs of antipodal points, each pair joined by a dashed segment through the centre. Each pair is one point of $\mathbb{R}P^2$. A small cap $V$ round the north pole and the opposite cap $-V$ are shaded, and $p$ maps each of them homeomorphically onto the same open set of $\mathbb{R}P^2$. (b) The great half circle from the north pole to the south pole. It is a path in $S^2$, and its image in $\mathbb{R}P^2$ is a loop that does not lift to a loop.
:::

::: example ex:covr-tree (The tree over the figure eight)
Let $\Gamma$ be the Cayley graph of $F_2$ and $S^1 \vee S^1$ the figure eight of @ex:svk-figure-eight, with the loops $a$ and $b$ at $x_0$. The map $p \colon \Gamma \to S^1 \vee S^1$ of @sec:svk-graphs sends each vertex to $x_0$, each edge labelled $a$ once round the circle $a$, and each edge labelled $b$ once round the circle $b$. Let $U$ be the open set of the points of $S^1 \vee S^1$ at distance less than $\frac12$ from $x_0$ along the circles, the open star of $x_0$. It is a cross with four arms. Its preimage is the union of the open stars of the vertices of $\Gamma$, which are disjoint crosses, and $p$ maps each of them homeomorphically onto $U$. A word in $a$ and $b$ lifts to the walk from $1$ that reads it, and the walk is closed exactly when the word reduces to $1$ (@fig:covr-tree).
:::

::: figure fig:covr-tree {fig=g5-covr-tree width=0.95}
The tree over the figure eight. (a) The Cayley graph $\Gamma$ of $F_2$ to the depth $4$, with horizontal edges labelled $a$ and vertical edges labelled $b$. The thick walk from $1$ reads the word $a b a^{-1} b^{-1}$ and ends at the vertex $a b a^{-1} b^{-1}$, not at $1$. (b) The figure eight with the loops $a$ and $b$ at $x_0$, and the open star $U$ of $x_0$ drawn thick: the figure eight without the two points opposite $x_0$.
:::

## Orbit spaces

In each of the examples, a group acts on a space and $p$ is the map onto the orbit space. Recall from G1 that when a group $G$ acts on a space $Y$ by homeomorphisms, the orbit space $Y / G$ is the set of the orbits with the quotient topology (@def:spq-orbit-space).

- The group $\mathbb{Z}$ acts on $\mathbb{R}$ by $n \cdot x = x + n$, and $\mathbb{R} / \mathbb{Z}$ is the circle (@ex:spq-r-mod-z).
- The group $\mathbb{Z}^2$ acts on $\mathbb{R}^2$ by translations, and $\mathbb{R}^2 / \mathbb{Z}^2$ is the torus.
- The group $\{ 1, -1 \}$ acts on $S^n$, and $S^n / \{ \pm 1 \}$ is $\mathbb{R}P^n$.

The power map $z \mapsto z^n$ is the orbit map of the $n$-th roots of unity, which act by multiplication. The tree is the orbit map of $F_2$, which acts on $\Gamma$ by left multiplication (@sec:covr-deck).

In each case, each point $y$ has a neighbourhood $V$ whose images $g V$ are pairwise disjoint, such as an open square of side $1$ in the plane. The images $g V$ are then the sheets over $p(V)$. Section 4.4 computes $\pi_1$ of such orbit spaces from the group.

Not every orbit map has the property. The translations by $\mathbb{Q}$ have dense orbits, so no interval has disjoint images, and $\mathbb{R} / \mathbb{Q}$ is indiscrete (@exr:spq-r-mod-q).

::: check chk:covr-examples
1. List the three preimages of $-1$ under the map $z \mapsto z^3$, and the lift from $1$ of the loop $\omega_2$ under this map. Is the lift a loop?
2. In @ex:covr-plane-torus, find the end of the lift from $(0, 0)$ of the loop $s \mapsto (\omega_3(s), \omega_{-1}(s))$ of the torus.
3. In the tree of @ex:covr-tree, the walk of which reduced word ends at the vertex reached by the walk $a b b^{-1} a b$?
:::
