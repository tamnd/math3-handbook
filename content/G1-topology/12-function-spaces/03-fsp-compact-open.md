---
title: The compact-open topology
---

The topology of compact convergence uses the metric of $Y$. On the set $C(X, Y)$ of continuous maps there is a topology with the same open sets that uses only the topologies of $X$ and $Y$.

::: definition def:fsp-compact-open (Compact-open topology)
Let $X$ and $Y$ be topological spaces. For $K \subseteq X$ compact and $U \subseteq Y$ open, let
$$ V(K, U) = \{ f \in C(X, Y) : f(K) \subseteq U \} . $$
The **compact-open topology** on $C(X, Y)$ is the topology with these sets as a subbasis.
:::

::: lean def:fsp-compact-open
:::

From here on, $C(X, Y)$ has the compact-open topology, unless we say otherwise. A one-point set is compact, so the sets $V(\{ x \}, U)$ are open, and the compact-open topology is finer than the pointwise topology on $C(X, Y)$. @fig:fsp-opening shows a set $V(K, U)$.

::: theorem thm:fsp-compact-open-metric (The compact-open topology of a metric target)
Let $X$ be a topological space and $(Y, d)$ a metric space. On $C(X, Y)$ the compact-open topology is the topology of compact convergence.
:::

::: proof
First, each $V(K, U)$ is open for compact convergence. Let $f \in V(K, U)$. The set $f(K)$ is compact and lies in $U$, so its distance $\varepsilon$ to the closed set $Y \setminus U$ is positive, or $U = Y$. Then $B_K(f, \varepsilon) \subseteq V(K, U)$.

Second, each $B_K(f, \varepsilon)$ with $f$ continuous contains a compact-open neighbourhood of $f$. For $x \in K$, by continuity there is an open $W_x \ni x$ with $f(W_x) \subseteq B(f(x), \varepsilon/4)$. Then $f(\overline{W_x}) \subseteq \overline{B}(f(x), \varepsilon/4) \subseteq U_x$, where $U_x = B(f(x), \varepsilon/3)$. The set $K_x = \overline{W_x} \cap K$ is compact. Finitely many sets $W_{x_1}, \dots, W_{x_m}$ cover $K$, and $f$ lies in
$$ W = V(K_{x_1}, U_{x_1}) \cap \dots \cap V(K_{x_m}, U_{x_m}) . $$
Let $g \in W$ and $y \in K$. Then $y \in K_{x_i}$ for some $i$, and $f(y)$ and $g(y)$ both lie in the ball $U_{x_i}$ of radius $\varepsilon/3$. So $d(f(y), g(y)) < 2 \varepsilon/3$, and $\sup_K d(f, g) \le 2 \varepsilon/3 < \varepsilon$. So $W \subseteq B_K(f, \varepsilon)$.

So each open set of one topology is open in the other. The first step shows this for the subbasis of the compact-open topology, and the second for a basic set around each of its points.
:::

So the compact-open topology does not depend on the metric of $Y$, and two metrics with the same topology give the same topology of compact convergence. For a compact $X$ it is the topology of the uniform metric, by @prop:fsp-comparison. For a discrete $X$ it is the pointwise topology, since the compact sets are finite (@exr:fsp-discrete).

::: proposition prop:fsp-hausdorff (A Hausdorff target)
If $Y$ is a Hausdorff space, then $C(X, Y)$ is a Hausdorff space.
:::

::: proof
Let $f \ne g$, say $f(x) \ne g(x)$. Take disjoint open sets $U \ni f(x)$ and $U' \ni g(x)$. Then $V(\{ x \}, U)$ and $V(\{ x \}, U')$ are disjoint open sets that contain $f$ and $g$.
:::

::: lean prop:fsp-hausdorff
:::

The pointwise topology on $C(X, Y)$ is also Hausdorff, by the same proof. The compact-open topology keeps more of the structure of $Y$: if $Y$ is regular, so is $C(X, Y)$ (@exr:fsp-regular).

::: check chk:fsp-compact-open
1. In $C([0, 1], \mathbb{R})$, describe the set $V([0, 1], (0, \infty))$. Is it open in the uniform metric? Why?
2. Show that $V(K, U) \cap V(K', U) = V(K \cup K', U)$.
3. In $C(\mathbb{R}, \mathbb{R})$, is the set of the maps with $f(0) = 0$ closed?
:::
