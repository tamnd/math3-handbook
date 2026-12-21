---
title: Local connectedness
---

Connectedness is a property of the whole space. A second property asks for connected sets near each point, as small as we like.

::: definition def:tcon-locally-connected (Locally connected space)
A topological space $X$ is **locally connected** when for each $x \in X$ and each neighbourhood $N$ of $x$ there is a connected open set $V$ with $x \in V \subseteq N$.
:::

::: lean def:tcon-locally-connected
:::

::: definition def:tcon-locally-path-connected (Locally path-connected space)
A topological space $X$ is **locally path-connected** when for each $x \in X$ and each neighbourhood $N$ of $x$ there is a path-connected open set $V$ with $x \in V \subseteq N$.
:::

::: lean def:tcon-locally-path-connected
:::

By @thm:tcon-paths, a locally path-connected space is locally connected. The space $\mathbb{R}^n$ is locally path-connected, since its open balls are convex, and so is each open subset of $\mathbb{R}^n$. A discrete space is locally path-connected, since each point is an open set, but it is not connected when it has two points or more. So the local property does not give the global one.

The global property does not give the local one either. The comb space $K$ of @prop:tcon-comb is path-connected, and it is not locally connected at the point $x = (0, \tfrac12)$. Let $N$ be the set of the points of $K$ at distance less than $\tfrac14$ from $x$, and let $V \subseteq N$ be open with $x \in V$. Then $V$ holds a point $(1/n, \tfrac12)$ for some $n$. Take $c$ with $1/(n + 1) < c < 1/n$. No point of $N$ has first coordinate $c$, so $V$ is the union of its points with first coordinate less than $c$ and those with first coordinate greater than $c$. Both sets are open in $V$ and not empty, so $V$ is not connected. @fig:tcon-local shows the set $N$.

::: figure fig:tcon-local {fig=g1-tcon-local width=0.75}
The comb space near $x = (0, \tfrac12)$. The disc of radius $\tfrac14$ about $x$ cuts the comb in a set $N$ of vertical segments. An open set about $x$ in $N$ holds parts of two segments, and a vertical line at $c$ between them separates it.
:::

::: theorem thm:tcon-open-path-connected (Components of open sets)
Let $X$ be a topological space.

1. The space $X$ is locally connected exactly when, for each open set $U$ of $X$, each component of $U$ is open.
2. Let $X$ be locally path-connected and let $U$ be open in $X$. Then the path components of $U$ are open, and they are the components of $U$. In particular, each open connected subset of $X$ is path-connected.
:::

::: proof
*Part 1.* Let $X$ be locally connected, let $C$ be a component of $U$ and let $x \in C$. There is a connected open $V$ with $x \in V \subseteq U$, and $V \subseteq C$ since $C$ is the largest connected subset of $U$ that holds $x$. So $C$ is open. Conversely, let $N$ be a neighbourhood of $x$, and let $U \subseteq N$ be open with $x \in U$. The component of $x$ in $U$ is open and connected, it holds $x$, and it lies in $N$.

*Part 2.* Let $P$ be a path component of $U$ and let $x \in P$. There is a path-connected open $V$ with $x \in V \subseteq U$, and each point of $V$ is joined to $x$ in $V$, so $V \subseteq P$. So $P$ is open. The other path components of $U$ are open too, so $P$ is also closed in $U$. Let $C$ be the component of $x$ in $U$. Then $P \subseteq C$ by @thm:tcon-paths. The set $P \cap C = P$ is clopen in $C$ and not empty, so it is $C$.
:::

::: lean thm:tcon-open-path-connected
:::

For $X = \mathbb{R}^n$, part 2 gives @thm:mcon-open-path-connected again. An open set of the plane falls into open components, and inside each of them any two points are joined by a path, as in @fig:tcon-open-set.

::: figure fig:tcon-open-set {fig=g1-tcon-open-set width=0.8}
An open set $U$ of the plane with three components $C_1$, $C_2$ and $C_3$. A path in $C_1$ joins two of its points. No path in $U$ joins $C_1$ to $C_2$.
:::

::: check chk:tcon-local
1. Is the subspace $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$ of $\mathbb{R}$ locally connected?
2. Show that $\mathbb{Q}$ is not locally connected.
3. Let $X$ be connected and locally path-connected. Show that $X$ is path-connected.
:::
