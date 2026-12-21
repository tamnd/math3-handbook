---
title: Partitions of unity
---

Many constructions are easy on a small open set and hard on the whole space. A partition of unity glues the local pieces: it writes the constant function $1$ as a sum of functions, each of which is zero outside one set of a given cover.

::: definition def:ury-support (Support)
The **support** of a function $f \colon X \to \mathbb{R}$ is the closed set
$$ \operatorname{supp} f = \overline{\{ x \in X : f(x) \ne 0 \}} . $$
:::

::: lean def:ury-support
:::

The support is the closure, so it can be larger than the set where $f \ne 0$. For $f(x) = x$ on $\mathbb{R}$ the support is $\mathbb{R}$, although $f(0) = 0$. A function is zero on the open set $X \setminus \operatorname{supp} f$.

::: definition def:ury-partition-of-unity (Partition of unity)
A **partition of unity** on a space $X$ is a finite family of continuous functions $\varphi_1, \dots, \varphi_n \colon X \to [0, 1]$ with
$$ \varphi_1(x) + \dots + \varphi_n(x) = 1 \qquad \text{for all } x \in X . $$
It is dominated by an open cover $U_1, \dots, U_n$ of $X$ when $\operatorname{supp} \varphi_i \subseteq U_i$ for each $i$.
:::

::: lean def:ury-partition-of-unity
:::

Infinite families are also in use. They need a condition of local finiteness, and Chapter 10 meets them. Here we keep to finite covers. The first step shrinks a cover.

::: lemma lem:ury-shrinking (Shrinking lemma)
Let $U_1, \dots, U_n$ be an open cover of a normal space $X$. Then there is an open cover $V_1, \dots, V_n$ of $X$ with $\overline{V_i} \subseteq U_i$ for each $i$.
:::

::: proof
We replace the sets one at a time. Suppose that $V_1, \dots, V_{k-1}$ are chosen, with $\overline{V_i} \subseteq U_i$, such that the sets $V_1, \dots, V_{k-1}, U_k, \dots, U_n$ cover $X$. The set
$$ C = X \setminus (V_1 \cup \dots \cup V_{k-1} \cup U_{k+1} \cup \dots \cup U_n) $$
is closed, and $C \subseteq U_k$ since the sets cover $X$. By part 2 of @prop:sax-regular-nbhd there is an open $V_k$ with $C \subseteq V_k \subseteq \overline{V_k} \subseteq U_k$. Then $V_1, \dots, V_k, U_{k+1}, \dots, U_n$ cover $X$: a point outside the other sets is in $C$, so it is in $V_k$. After $n$ steps we have the cover $V_1, \dots, V_n$.
:::

::: lean lem:ury-shrinking
:::

::: theorem thm:ury-partition (Partitions of unity exist)
Let $U_1, \dots, U_n$ be an open cover of a normal space $X$. Then there is a partition of unity on $X$ dominated by this cover.
:::

::: proof
Apply @lem:ury-shrinking twice: we get open covers $(V_i)$ and $(W_i)$ with $\overline{W_i} \subseteq V_i$ and $\overline{V_i} \subseteq U_i$. The closed sets $\overline{W_i}$ and $X \setminus V_i$ are disjoint, so @thm:ury-urysohn gives a continuous $\psi_i \colon X \to [0, 1]$ with $\psi_i = 1$ on $\overline{W_i}$ and $\psi_i = 0$ on $X \setminus V_i$. Then $\{ \psi_i \ne 0 \} \subseteq V_i$, so $\operatorname{supp} \psi_i \subseteq \overline{V_i} \subseteq U_i$. Each point lies in some $W_i$, so $\psi = \psi_1 + \dots + \psi_n \ge 1$ on $X$. The functions $\varphi_i = \psi_i / \psi$ are continuous, they take values in $[0, 1]$ and add up to $1$, and $\varphi_i$ has the same support as $\psi_i$.
:::

::: lean thm:ury-partition
:::

The proof uses three nested covers: the functions $\psi_i$ are $1$ on $\overline{W_i}$, they vanish outside $V_i$, and their supports stay inside $U_i$. @fig:ury-partition shows the functions for a cover of an interval.

::: figure fig:ury-partition {fig=g1-ury-partition width=0.95}
A partition of unity on $[0, 4]$ for the cover by four open intervals $U_i$, shown under the axis. (a) The functions $\psi_i$, each with its support inside $U_i$. (b) The quotients $\varphi_i = \psi_i / (\psi_1 + \dots + \psi_4)$, which add up to $1$ at each point.
:::

## Manifolds

The main use of partitions of unity is on manifolds, the spaces that look like $\mathbb{R}^n$ near each point.

::: definition def:ury-manifold (Topological manifold)
A **topological manifold** of dimension $n$ is a Hausdorff second countable space $X$ in which each point has an open neighbourhood $U$ with a homeomorphism $h \colon U \to h(U)$ onto an open set of $\mathbb{R}^n$. The pair $(U, h)$ is a chart.
:::

::: lean def:ury-manifold
:::

An open set of $\mathbb{R}^n$ is a manifold with one chart. The sphere $S^n$ is a manifold of dimension $n$: the two stereographic projections, from the north and the south pole, are charts that cover it. The torus is a manifold of dimension $2$. The two conditions are not automatic. The line with two origins, the quotient of two copies of $\mathbb{R}$ glued at the points $x \ne 0$, has charts near each point but is not Hausdorff. An uncountable set with the discrete topology has charts of dimension $0$ but is not second countable.

A manifold is defined by charts, and it need not lie in any $\mathbb{R}^N$. For a compact manifold, a partition of unity gives a place in some $\mathbb{R}^N$.

::: theorem thm:ury-manifold-embedding (Compact manifolds in Euclidean space)
Let $X$ be a compact manifold of dimension $n$. Then there is an embedding of $X$ in $\mathbb{R}^N$ for some $N$.
:::

Here is the map; @exr:ury-manifold-proof asks for the details. Finitely many charts $(U_1, h_1), \dots, (U_k, h_k)$ cover $X$. The space $X$ is normal by @thm:sax-compact-normal, so @thm:ury-partition gives a partition of unity $(\varphi_i)$ dominated by $(U_i)$. The function $\varphi_i h_i$, set to $0$ outside $U_i$, is continuous on $X$, and
$$ F = (\varphi_1, \dots, \varphi_k, \varphi_1 h_1, \dots, \varphi_k h_k) \colon X \to \mathbb{R}^{k(n+1)} $$
is the embedding. At each point some $\varphi_i$ is positive, and there the chart $h_i$ can be read off from $F$. @fig:ury-circle-chart shows the map for the circle with two charts.

::: figure fig:ury-circle-chart {fig=g1-ury-circle-chart width=0.95}
The circle with two charts. (a) The arcs $U_1$ and $U_2$, each homeomorphic to an open interval. (b) The partition of unity $\varphi_1$, $\varphi_2$ as functions of the angle $t$. (c) The image of the circle under $(\varphi_1 h_1, \varphi_2 h_2, \varphi_1)$ in $\mathbb{R}^3$. Since $\varphi_2 = 1 - \varphi_1$, three of the four coordinates of $F$ suffice here. The image is a closed curve that does not meet itself.
:::

::: check chk:ury-partitions
1. Give the support of the function equal to $\sin x$ on $[0, \pi]$ and to $0$ elsewhere on $\mathbb{R}$.
2. In the proof of @thm:ury-partition, why is $\psi \ge 1$ at each point?
3. Why is the line with two origins locally homeomorphic to $\mathbb{R}$?
:::
