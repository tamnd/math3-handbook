---
title: Components and quasi-components
---

A space that is not connected falls into pieces. There are two natural ways to cut it up. One uses the connected sets, as in N3 (@def:mcon-component). The other uses the clopen sets.

::: definition def:tcon-component (Component)
Let $X$ be a topological space and let $x \in X$. The **component** of $x$ is the union $C(x)$ of all connected subsets of $X$ that contain $x$.
:::

::: lean def:tcon-component
:::

::: proposition prop:tcon-components-partition (Components)
Let $X$ be a topological space.

1. Each component $C(x)$ is connected and closed, and it is the largest connected subset of $X$ that contains $x$.
2. Two components are equal or disjoint, so the components partition $X$.
3. If $X$ has finitely many components, then each of them is open.
:::

::: proof
The set $C(x)$ is a union of connected sets that contain $x$, so it is connected by @thm:tcon-union, and it contains each of them. Its closure is connected by @thm:tcon-closure and contains $x$, so $\overline{C(x)} \subseteq C(x)$, and $C(x)$ is closed. If $C(x)$ and $C(y)$ have a common point, then $C(x) \cup C(y)$ is connected and contains $x$ and $y$. So it lies in $C(x)$ and in $C(y)$, and $C(x) = C(y)$. In part 3 the complement of a component is a finite union of closed sets, so it is closed.
:::

::: lean prop:tcon-components-partition
:::

A space is totally disconnected when each component is a single point (@def:mcon-totally-disconnected). The rationals, the Cantor set and the Sorgenfrey line are examples (@exr:tcon-q-cantor and @exr:tcon-sorgenfrey).

::: definition def:tcon-quasi-component (Quasi-component)
Let $X$ be a topological space and let $x \in X$. The **quasi-component** of $x$ is the intersection $Q(x)$ of all clopen subsets of $X$ that contain $x$.
:::

::: lean def:tcon-quasi-component
:::

A point $y$ lies in $Q(x)$ when no clopen set holds one of $x$ and $y$ and not the other. If a clopen set holds $y$ and not $x$, its complement holds $x$ and not $y$. So this is an equivalence relation, and the quasi-components are its classes.

::: proposition prop:tcon-quasi (Components and quasi-components)
Let $X$ be a topological space.

1. The quasi-components partition $X$, and each of them is closed.
2. For each $x$, the component $C(x)$ lies in the quasi-component $Q(x)$.
3. The two can differ. In the subspace $X = \{ p, q \} \cup \bigcup_{n \ge 1} S_n$ of the plane, with $S_n = \{ 1/n \} \times [0, 1]$, $p = (0, 0)$ and $q = (0, 1)$, the component of $p$ is $\{ p \}$, and its quasi-component is $\{ p, q \}$.
:::

::: proof
Parts 1 and 2 are @exr:tcon-quasi-proof. For part 3, each segment $S_n$ is closed in $X$. It is also open, as the trace of a vertical strip that meets no other segment. So $X \setminus S_n$ is a clopen set about $p$ for each $n$, and $Q(p) \subseteq \{ p, q \}$.

Let $W$ be a clopen set about $p$. Since $W$ is open, it holds the points of $X$ in a disc about $p$, and so it meets $S_n$ for all large $n$. The set $W \cap S_n$ is clopen in the connected set $S_n$, so it is $S_n$. So $W$ holds the points $(1/n, 1)$ for all large $n$, and their limit $q$, since $W$ is closed. So $Q(p) = \{ p, q \}$.

The component $C(p)$ lies in $\{ p, q \}$ by part 2. The two points have disjoint discs about them, so $\{ p, q \}$ is not connected, and $C(p) = \{ p \}$.
:::

::: lean prop:tcon-quasi
:::

@fig:tcon-quasi shows the space. The point $q$ is a limit of the tops of the segments, and $p$ of their feet, so no clopen set parts them. They are still in different components.

::: figure fig:tcon-quasi {fig=g1-tcon-quasi width=0.7}
The segments $S_n = \{ 1/n \} \times [0, 1]$ and the two points $p$ and $q$. Each clopen set that holds $p$ holds all but finitely many segments, and so holds $q$. The component of $p$ is $\{ p \}$, and its quasi-component is $\{ p, q \}$.
:::

The space of the proof is not compact. In a compact Hausdorff space components and quasi-components agree (@exr:tcon-compact-quasi).

::: check chk:tcon-components
1. Find the components of $[0, 1] \cup (2, 3) \cup \{ 4 \}$, a subspace of $\mathbb{R}$.
2. Find the components of the space $\{ 1, 2, 3 \}$ with the open sets $\varnothing$, $\{ 1 \}$, $\{ 1, 2 \}$, $\{ 3 \}$, $\{ 1, 3 \}$, $\{ 1, 2, 3 \}$.
3. Show that a homeomorphism maps each component onto a component.
:::
