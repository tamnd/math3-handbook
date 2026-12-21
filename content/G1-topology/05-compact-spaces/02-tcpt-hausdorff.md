---
title: Hausdorff spaces and compact sets
---

In a metric space two different points $x$ and $y$ lie in the disjoint balls of radius $d(x, y)/2$. Many proofs on compact metric spaces use this fact, and a topological space need not have it.

::: definition def:tcpt-hausdorff (Hausdorff space)
A topological space $X$ is a **Hausdorff space** when for any two different points $x$ and $y$ of $X$ there are disjoint open sets $U$ and $V$ with $x \in U$ and $y \in V$.
:::

::: lean def:tcpt-hausdorff
:::

Each metric space is a Hausdorff space, and so is each subspace of a Hausdorff space. The Sorgenfrey line is a Hausdorff space, since its topology is finer than the usual topology of $\mathbb{R}$. These spaces are not Hausdorff spaces:

- an indiscrete space with two points or more, and the Sierpiński space;
- an infinite set with the cofinite topology, since any two nonempty open sets meet;
- the line with two origins of @prop:spq-two-origins.

::: proposition prop:tcpt-unique-limits (Limits are unique)
In a Hausdorff space a sequence has at most one limit.
:::

::: proof
Let $x_n \to x$ and $x_n \to y$ with $x \ne y$. Take disjoint open sets $U \ni x$ and $V \ni y$. For large $n$ the point $x_n$ lies in $U$ and in $V$, which is not possible.
:::

::: lean prop:tcpt-unique-limits
:::

The converse is false. An uncountable set with the cocountable topology is not a Hausdorff space, since any two nonempty open sets meet. But a sequence converges in it only when it is constant from some index on (@prop:tsp-cocountable-sequences), so it has at most one limit.

We now prove the facts that make compact sets useful. The first needs no separation.

::: theorem thm:tcpt-closed-subset (Closed subsets)
A closed subset $F$ of a compact space $X$ is compact.
:::

::: proof
Let $\mathcal{U}$ be a family of open sets of $X$ whose union contains $F$. Add the open set $X \setminus F$ to it. This gives an open cover of $X$, which has a finite subcover. The sets of $\mathcal{U}$ in the subcover cover $F$.
:::

::: lean thm:tcpt-closed-subset
:::

::: theorem thm:tcpt-compact-closed (Compact sets are closed)
Let $X$ be a Hausdorff space, let $K \subseteq X$ be compact, and let $x \in X \setminus K$. Then there are disjoint open sets $U \supseteq K$ and $V \ni x$. In particular, $K$ is closed.
:::

::: proof
For each $y \in K$ take disjoint open sets $U_y \ni y$ and $V_y \ni x$. The sets $U_y$ cover $K$, so finitely many of them, $U_{y_1}, \dots, U_{y_n}$, cover $K$. Let $U$ be their union and $V = V_{y_1} \cap \dots \cap V_{y_n}$. Then $U$ and $V$ are open, $K \subseteq U$, $x \in V$, and $U \cap V = \varnothing$. So each point outside $K$ has an open set about it that misses $K$, and $X \setminus K$ is open.
:::

::: lean thm:tcpt-compact-closed
:::

@fig:tcpt-separate shows the proof. Without the Hausdorff property the theorem fails: in an infinite cofinite space each subset is compact, and only the finite subsets and the whole space are closed.

::: figure fig:tcpt-separate {fig=g1-tcpt-separate width=0.8}
A compact set $K$ and a point $x$ outside it. Each point $y_i$ of $K$ has an open set $U_i$ that misses an open set $V_i$ about $x$. Three sets $U_i$ cover $K$, and the intersection of the three sets $V_i$ is the shaded set about $x$.
:::

::: theorem thm:tcpt-image (Continuous images)
Let $f \colon X \to Y$ be continuous and let $K \subseteq X$ be compact. Then $f(K)$ is compact.
:::

::: proof
Let $\mathcal{V}$ be a family of open sets of $Y$ whose union contains $f(K)$. The preimages $f^{-1}(V)$ with $V \in \mathcal{V}$ are open, and their union contains $K$. Finitely many of them, $f^{-1}(V_1), \dots, f^{-1}(V_n)$, contain $K$. Then $V_1, \dots, V_n$ contain $f(K)$.
:::

::: lean thm:tcpt-image
:::

So a continuous map from a compact space to $\mathbb{R}$ is bounded and has a largest and a smallest value, as in @thm:mcont-extreme-value. Its image is a compact subset of $\mathbb{R}$, so it is closed and bounded. The three theorems give the next result, which N3 proved for metric spaces as @thm:mcont-compact-bijection.

::: theorem thm:tcpt-homeomorphism (Bijections from a compact space)
Let $X$ be compact, let $Y$ be a Hausdorff space, and let $f \colon X \to Y$ be continuous. Then $f$ is a closed map. If $f$ is a bijection, then it is a homeomorphism.
:::

::: proof
Let $F \subseteq X$ be closed. Then $F$ is compact by @thm:tcpt-closed-subset, so $f(F)$ is compact by @thm:tcpt-image, and closed by @thm:tcpt-compact-closed. If $f$ is a bijection, then the inverse map $g$ satisfies $g^{-1}(F) = f(F)$ for each closed $F$. So $g$ is continuous, and $f$ is a homeomorphism.
:::

::: lean thm:tcpt-homeomorphism
:::

This theorem is a common way to prove that two spaces are homeomorphic. For example, the map $[0, 1] \to S^1$ with $t \mapsto (\cos 2\pi t, \sin 2\pi t)$ joins $0$ and $1$, and it gives a continuous bijection from the quotient $[0, 1]/\{0, 1\}$ onto $S^1$. The quotient is compact as a continuous image of $[0, 1]$, and $S^1$ is a Hausdorff space, so the two are homeomorphic. Both conditions matter. The identity map from $[0, 1]$ with the discrete topology to $[0, 1]$ with the usual topology is a continuous bijection onto a Hausdorff space. It is not a homeomorphism, since the discrete space is not compact.

::: check chk:tcpt-hausdorff
1. Which of these spaces are Hausdorff spaces: $\mathbb{Q}$, the Sierpiński space, $\mathbb{R}$ with the cocountable topology?
2. In the line with two origins $L$, show that the set $K = q([-1, 1] \times \{ 1 \})$ is compact and that $0_2$ lies in its closure. So $K$ is not closed.
3. Find a continuous bijection from $[0, 1)$ onto $S^1$. Why does @thm:tcpt-homeomorphism not apply?
:::
