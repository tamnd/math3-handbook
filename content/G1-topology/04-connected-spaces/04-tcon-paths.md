---
title: Paths
---

A path in a topological space $X$ is a continuous map $\gamma \colon [0, 1] \to X$. It joins its start $\gamma(0)$ to its end $\gamma(1)$. This is @def:mcon-path-connected with a topological space in place of a metric space.

::: definition def:tcon-path-connected (Path-connected space)
A topological space $X$ is **path-connected** when any two points of $X$ are joined by a path in $X$.
:::

::: lean def:tcon-path-connected
:::

Each convex subset of $\mathbb{R}^n$ is path-connected, by segments. The Sierpiński space $\{ 0, 1 \}$, with the open sets $\varnothing$, $\{ 1 \}$ and $\{ 0, 1 \}$, is path-connected. The map $\gamma$ with $\gamma(0) = 0$ and $\gamma(t) = 1$ for $t > 0$ is continuous, since $\gamma^{-1}(\{ 1 \}) = (0, 1]$ is open in $[0, 1]$.

::: definition def:tcon-path-component (Path component)
Let $X$ be a topological space. For $x, y \in X$, write $x \simeq y$ when a path in $X$ joins $x$ to $y$. The classes of this relation are the **path components** of $X$.
:::

::: lean def:tcon-path-component
:::

The relation is an equivalence relation (@exr:tcon-path-relation). A constant path joins $x$ to $x$, the path $t \mapsto \gamma(1 - t)$ runs back along $\gamma$, and two paths with a common end join by the pasting lemma (@thm:tmap-pasting).

::: theorem thm:tcon-paths (Paths and connectedness)
1. A path-connected space is connected.
2. Each path component of $X$ lies in a component of $X$.
3. A continuous image of a path-connected space is path-connected.
:::

::: proof
For part 1, let $X$ be path-connected and not empty, and fix $a \in X$. For each $x \in X$ a path $\gamma_x$ joins $a$ to $x$, and its image is connected by @thm:tcon-image, since $[0, 1]$ is connected. All these images contain $a$, and their union is $X$, so $X$ is connected by @thm:tcon-union. Part 2 follows, since a path component is path-connected. For part 3, if $\gamma$ joins $x$ to $y$ in $X$, then $f \circ \gamma$ joins $f(x)$ to $f(y)$.
:::

::: lean thm:tcon-paths
:::

The converse of part 1 fails. The topologist's sine curve of @fig:tcon-opening is connected and not path-connected (@prop:mcon-sine-curve). Its path components are the graph $G$ and the segment $J$, and the one component is the whole space. The path component $G$ is not closed. So path components, unlike components, need not be closed.

The comb space gives a second example, with a different lesson. Let $B = [0, 1] \times \{ 0 \}$, the base, and let $T_0 = \{ 0 \} \times [0, 1]$ and $T_n = \{ 1/n \} \times [0, 1]$ for $n \ge 1$, the teeth. The comb space is $K = B \cup T_0 \cup \bigcup_{n \ge 1} T_n$.

::: proposition prop:tcon-comb (The comb space)
1. The comb space $K$ is path-connected.
2. The deleted comb space $D = K \setminus (\{ 0 \} \times (0, 1))$ is connected and not path-connected.
:::

::: proof
For part 1, each point of $K$ lies on a tooth, and its tooth runs down to the base. So a path down the tooth and then along the base joins it to $(0, 0)$. For part 2, $D = A \cup \{ (0, 1) \}$ with $A = B \cup \bigcup_{n \ge 1} T_n$. This is the space $C$ of @exr:mcon-comb, which shows that $A$ is path-connected, that $D$ is connected, and that no path in $D$ joins $(0, 1)$ to a point of $A$.
:::

@fig:tcon-comb shows both spaces. The path components of $D$ are $\{ (0, 1) \}$ and $A$.

::: figure fig:tcon-comb {fig=g1-tcon-comb width=0.95}
(a) The comb space $K$: the base, the tooth $T_0$ at $0$ and the teeth $T_n$ at $1/n$. A path runs down a tooth and along the base. (b) The deleted comb space $D$: the tooth $T_0$ is gone except for its two ends. No path leaves the point $(0, 1)$.
:::

::: check chk:tcon-paths
1. Show that the circle $S^1$ is path-connected.
2. Is the union of the two axes of the plane path-connected? Is the union of the two open half lines $\{ (x, 0) : x > 0 \}$ and $\{ (0, y) : y > 0 \}$?
3. Show that a path-connected space with two points or more is not a discrete space.
:::
