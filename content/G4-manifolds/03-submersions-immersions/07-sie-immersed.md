---
title: Immersed submanifolds
---

The figure eight and the dense line are not embedded submanifolds, but they are images of injective immersions, and we can give them the structure of the domain. This section names such subsets and shows what goes wrong when the topology is not the subspace topology.

## Definition and examples

::: definition def:sie-immersed-submanifold (Immersed submanifold)
An **immersed submanifold** of $M$ is a subset $S \subseteq M$ with a topology and a smooth structure, not necessarily the subspace topology, for which the inclusion $\iota \colon S \to M$ is a smooth immersion.
:::

::: lean def:sie-immersed-submanifold
:::

Each embedded submanifold is an immersed submanifold. If $F \colon P \to M$ is an injective immersion, its image $F(P)$ is an immersed submanifold: give $F(P)$ the topology and the smooth structure that make the bijection $F \colon P \to F(P)$ a diffeomorphism. Then the inclusion of $F(P)$ is $F \circ F^{-1}$, an immersion. Conversely, each immersed submanifold is the image of the injective immersion $\iota$. So the immersed submanifolds are the images of injective immersions, with the structure carried over.

The structure is not determined by the subset. Let $E$ be the figure eight, the image of $\beta(t) = (\sin 2t, \sin t)$ on $(-\pi, \pi)$. The map $\tilde\beta(t) = \beta(t + \pi) = (\sin 2t, -\sin t)$ on $(-\pi, \pi)$ is also an injective immersion with the image $E$. It passes through the origin at $t = 0$, as $\beta$ does, but along the other branch:
$$ \beta'(0) = (2, 1) , \qquad \tilde\beta'(0) = (2, -1) . $$
So $E$ has two structures $E_\beta$ and $E_{\tilde\beta}$ as an immersed submanifold, with different tangent lines $T_{(0,0)}E$. In $E_\beta$, a small arc about the origin is the arc of slope $1/2$. In $E_{\tilde\beta}$ it is the arc of slope $-1/2$. Neither is the subspace topology, since by @prop:sie-figure-eight neither map is a homeomorphism onto $E$ with that topology.

The dense line $\gamma(\mathbb{R}) \subseteq T^2$ of @prop:sie-dense-line is an immersed submanifold of dimension $1$. Its topology is the topology of $\mathbb{R}$, and it is far from the subspace topology: each small open disc of $T^2$ meets $\gamma(\mathbb{R})$ in infinitely many disjoint intervals of the line.

## Maps into submanifolds

Let $S \subseteq M$ be a submanifold and $G \colon P \to M$ a smooth map with values in $S$. Is $G$ smooth as a map into $S$? For embedded submanifolds the answer is always yes. For immersed submanifolds, continuity is the only obstruction.

::: theorem thm:sie-immersed-smooth (Maps into submanifolds) {lean="none: the proof needs the slice chart theorem, which this library has not stated yet"}
Let $S \subseteq M$ be an immersed submanifold and $G \colon P \to M$ a smooth map with $G(P) \subseteq S$.

1. If $G$ is continuous as a map into $S$, it is smooth as a map into $S$.
2. If $S$ is embedded, $G$ is continuous as a map into $S$, so it is smooth into $S$.
:::

::: proof
*Part 1.* Let $p \in P$ and $q = G(p)$. By @cor:sie-local-forms for the immersion $\iota$, there are a chart $(U_0, \varphi_0)$ of $S$ at $q$ and a chart $(V, \psi)$ of $M$ at $q$, with $U_0 \subseteq V$, in which $\psi \circ \iota \circ \varphi_0^{-1}(\mathbf{x}) = (\mathbf{x}, \mathbf{0})$. Let $\pi$ be the projection to the first $k = \dim S$ coordinates. As $G$ is continuous into $S$, the set $W = G^{-1}(U_0)$ is an open neighbourhood of $p$. For $p' \in W$ the point $G(p')$ lies in $U_0$, and $\psi(G(p')) = \big( \varphi_0(G(p')), \mathbf{0} \big)$. So on $W$,
$$ \varphi_0 \circ G = \pi \circ \psi \circ G , $$
and the right side is smooth, because $G$ is smooth into $M$. So $G$ is smooth into $S$ near $p$.

*Part 2.* If $S$ has the subspace topology, a map into $S$ is continuous exactly when it is continuous into $M$, and $G$ is.
:::

The continuity in part 1 can fail. Take $S = E_\beta$ and the smooth map $\tilde\beta \colon (-\pi, \pi) \to \mathbb{R}^2$, with values in $E$. As a map into $E_\beta$ it is $\beta \circ \tau$, where $\tau = \beta^{-1} \circ \tilde\beta$ is
$$ \tau(t) = t + \pi \text{ for } -\pi < t < 0 , \qquad \tau(0) = 0 , \qquad \tau(t) = t - \pi \text{ for } 0 < t < \pi . $$
It jumps at $t = 0$, so $\tilde\beta$ is not continuous into $E_\beta$, and not smooth into $E_\beta$, although it is smooth into $\mathbb{R}^2$.

Part 2 completes the picture of @sec:sie-submanifolds. An embedded submanifold $S \subseteq M$ has a unique structure, and the smooth maps into $S$ are the smooth maps into $M$ with values in $S$. For example, the map $\mathbb{R} \to SO(3)$ that sends $t$ to the rotation by the angle $t$ about the $z$-axis is smooth into $SO(3)$, because its nine entries are smooth functions of $t$. The restriction of a smooth map $F \colon M \to M'$ to an embedded submanifold $S$, with values in an embedded submanifold $S'$, is smooth as a map $S \to S'$, since $F \circ \iota$ is smooth.

::: check chk:sie-immersed
1. At which points of $E$ do the structures $E_\beta$ and $E_{\tilde\beta}$ have different tangent lines?
2. Is each open subset of an immersed submanifold an immersed submanifold?
3. Let $S = E_\beta$. Is the map $t \mapsto \beta(t/2)$ from $(-\pi, \pi)$ smooth into $S$?
:::
