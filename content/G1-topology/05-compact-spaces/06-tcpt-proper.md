---
title: Proper maps
---

A continuous map sends compact sets to compact sets. Some maps also pull compact sets back to compact sets, and these maps behave much like maps between compact spaces.

::: definition def:tcpt-proper (Proper map)
A continuous map $f \colon X \to Y$ is **proper** when $f^{-1}(K)$ is compact for each compact set $K \subseteq Y$.
:::

::: lean def:tcpt-proper
:::

Some examples:

- A continuous map from a compact space to a Hausdorff space is proper. The set $f^{-1}(K)$ is closed, since $K$ is closed, and a closed subset of a compact space is compact.
- The inclusion of a closed subset $F$ of $X$ is proper, since $F \cap K$ is closed in $K$.
- A polynomial map $p \colon \mathbb{R} \to \mathbb{R}$ of degree at least $1$ is proper. We have $|p(x)| \to \infty$ as $|x| \to \infty$, so the preimage of a bounded set is bounded, and the preimage of a closed set is closed.
- A constant map $\mathbb{R} \to \mathbb{R}$ is not proper, and nor is $x \mapsto e^x$: the preimage of $[0, 1]$ is $(-\infty, 0]$.

@fig:tcpt-proper compares a proper map and a map that is not proper.

::: figure fig:tcpt-proper {fig=g1-tcpt-proper width=0.9}
Left: the graph of $x^3 - x$. The preimage of the interval $[-1, 1]$ on the vertical axis is a bounded closed set, marked on the horizontal axis. Right: the graph of $\arctan x$. The preimage of $[-2, 2]$ is the whole line, which is not compact.
:::

::: proposition prop:tcpt-proper-closed (Proper maps are closed)
Let $f \colon X \to Y$ be proper, and let $Y$ be a locally compact Hausdorff space. Then $f$ is a closed map.
:::

::: proof
Let $C \subseteq X$ be closed, and let $y$ be a point of the closure of $f(C)$. Take $U$ open and $K$ compact with $y \in U \subseteq K$. The set $C \cap f^{-1}(K)$ is closed in the compact set $f^{-1}(K)$, so it is compact, and its image $f(C) \cap K$ is compact, so it is closed in $Y$. Each open set $W$ about $y$ gives the open set $W \cap U$ about $y$, which meets $f(C)$ in a point of $K$. So $y$ lies in the closure of $f(C) \cap K$, which is $f(C) \cap K$. Hence $y \in f(C)$, and $f(C)$ is closed.
:::

::: lean prop:tcpt-proper-closed
:::

A proper map has compact fibres $f^{-1}(y)$, since a point is compact. The converse fails. The map $\arctan \colon \mathbb{R} \to \mathbb{R}$ is injective, so each fibre has at most one point, and it is not proper. It is not closed either: its image $(-\pi/2, \pi/2)$ is not closed. @exr:tcpt-closed-fibres shows that a closed map with compact fibres is proper. So proper maps are, for nice spaces, the closed maps with compact fibres.

Proper maps also fit the one-point compactification. A continuous map $f \colon X \to Y$ extends to $f^* \colon X^* \to Y^*$ with $f^*(\infty) = \infty$. When $X$ and $Y$ are locally compact Hausdorff spaces, $f^*$ is continuous exactly when $f$ is proper, since the open sets about $\infty$ are the complements of compact sets. In words, a proper map sends points that go to infinity to points that go to infinity.

::: check chk:tcpt-proper
1. Is the map $\mathbb{R}^2 \to \mathbb{R}$ with $(x, y) \mapsto x^2 + y^2$ proper? And $(x, y) \mapsto x$?
2. Show that a composite of two proper maps is proper.
3. Show that a homeomorphism is proper.
:::
