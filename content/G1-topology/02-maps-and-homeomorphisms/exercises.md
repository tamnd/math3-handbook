---
title: Exercises
---

::: exercise exr:tmap-finite-maps {level=1}
Let $X = \{ a, b, c \}$ with the open sets $\varnothing$, $\{ a \}$, $\{ a, b \}$ and $X$.

1. Decide which of these maps $X \to X$ are continuous: $f$ exchanges $a$ and $b$ and fixes $c$; $g$ sends $a, b, c$ to $a, a, b$; $h$ sends $a, b, c$ to $a, c, c$.
2. Show that the identity is the only homeomorphism $X \to X$.
:::

::: exercise exr:tmap-intervals {level=1}
1. Show that $t \mapsto a + (b - a) t$ is a homeomorphism from $[0, 1]$ onto $[a, b]$ for $a < b$.
2. Show that $t \mapsto t/(1 - t)$ is a homeomorphism from $[0, 1)$ onto $[0, \infty)$.
:::

::: exercise exr:tmap-identity {level=1}
On $\mathbb{R}$ take the cofinite, the cocountable, the usual and the discrete topologies. For which ordered pairs of them is the identity map continuous? Use the remark after @ex:tmap-sierpinski.
:::

::: exercise exr:tmap-sierpinski {level=1}
Let $S$ be the Sierpiński space of @ex:tmap-sierpinski. Show that a map $f \colon X \to S$ is continuous exactly when $f^{-1}(1)$ is open. Deduce that $U \mapsto$ (the map that is $1$ on $U$ and $0$ off $U$) is a bijection from the open sets of $X$ onto the continuous maps $X \to S$.
:::

::: exercise exr:tmap-pasting-proof {level=2}
1. Prove @thm:tmap-pasting for a finite cover of $X$ by closed sets $A_1, \dots, A_k$.
2. Prove it for any cover of $X$ by open sets $U_i$. Use the open sets.
:::

::: exercise exr:tmap-graph-closed {level=2}
Call $Y$ Hausdorff when any two distinct points of $Y$ lie in disjoint open sets; Chapter 5 studies these spaces. Give $X \times Y$ the topology with the basis of the sets $U \times V$, $U$ open in $X$ and $V$ open in $Y$.

1. Let $Y$ be Hausdorff and $f \colon X \to Y$ continuous. Show that the graph $\{ (x, f(x)) : x \in X \}$ is closed in $X \times Y$.
2. Let $S$ be the Sierpiński space. Show that the graph of the identity map of $S$ is not closed in $S \times S$.
:::

::: exercise exr:tmap-closure-image {level=2}
Show that for a map $f \colon X \to Y$ these are equivalent: $f$ is continuous; $f(\overline{A}) \subseteq \overline{f(A)}$ for each $A \subseteq X$; $\overline{f^{-1}(B)} \subseteq f^{-1}(\overline{B})$ for each $B \subseteq Y$.
:::

::: exercise exr:tmap-open-closed-examples {level=2}
Decide whether each map is open and whether it is closed.

1. The map $x \mapsto x^2$ from $\mathbb{R}$ to $\mathbb{R}$.
2. The map $x \mapsto (\cos x, \sin x)$ from $\mathbb{R}$ onto $S^1$.
3. The map $(x, y) \mapsto x + y$ from $\mathbb{R}^2$ to $\mathbb{R}$.
:::

::: exercise exr:tmap-subbasis-order {level=2}
1. Let $f, g \colon X \to \mathbb{R}$ be continuous. Show with @prop:tmap-subbasis-test that $\max(f, g)$ and $\min(f, g)$ are continuous.
2. Call $f \colon X \to \mathbb{R}$ lower semicontinuous when each set $\{ f > a \}$ is open. Show that the supremum of any family of continuous functions, if it is finite at each point, is lower semicontinuous, and that it need not be continuous.
:::

::: exercise exr:tmap-lean {level=2 lean=true}
In Mathlib, `Continuous f` says that a map `f : X → Y` between topological spaces is continuous, and `IsClosed s` says that `s` is closed. Prove in Lean that $f$ is continuous exactly when the preimage of each closed set is closed, and that the composite of two continuous maps is continuous.
:::

::: lean exr:tmap-lean
:::

::: exercise exr:tmap-initial-proof {level=3}
1. Prove @thm:tmap-initial-universal.
2. Let $\mathcal{T}'$ be a topology on $X$ such that, for each space $Z$, a map $g \colon Z \to (X, \mathcal{T}')$ is continuous exactly when each $f_i \circ g$ is continuous. Show that $\mathcal{T}'$ is the initial topology. Use the identity maps of $X$.
:::

::: exercise exr:tmap-cofinite {level=3}
Let $\mathbb{R}_f$ be $\mathbb{R}$ with the cofinite topology.

1. Show that a map $\mathbb{R}_f \to \mathbb{R}_f$ is continuous exactly when it is constant or each of its fibres $f^{-1}(y)$ is finite. Deduce that each polynomial map is continuous.
2. Show that each continuous map from $\mathbb{R}_f$ to $\mathbb{R}$ with its usual topology is constant.
:::

::: exercise exr:tmap-interval-not-homeomorphic {level=3}
Use that a subset of $\mathbb{R}$ is connected exactly when it is an interval (@thm:mcon-intervals), and that a homeomorphism keeps connected sets.

1. Show that $(0, 1)$ and $[0, 1)$ are not homeomorphic. Remove one point from each.
2. Show that $[0, 1)$ and $[0, 1]$ are not homeomorphic.
3. Show that $\mathbb{R}$ and $\mathbb{R}^2$ are not homeomorphic.
:::

::: exercise exr:tmap-embedding-criterion {level=3}
Let $f \colon X \to Y$ be injective and continuous.

1. Show that $f$ is an embedding when it is open or closed.
2. Let $r \colon Y \to X$ be continuous with $r \circ f = \mathrm{id}_X$. Show that $f$ is an embedding, and that $f$ is not open in general.
:::

::: exercise exr:tmap-frechet {level=4 source=frechet1906}
In his thesis, Fréchet studied sets in which some sequences have a limit. He took two rules: a constant sequence $x, x, \dots$ has the limit $x$, and each subsequence of a sequence with the limit $x$ has the limit $x$. He called them classes (L). Call a set $A$ of such a class closed when it holds the limits of all sequences of its points.

1. Show that the complements of the closed sets form a topology.
2. Show that a map between two classes (L) that keeps limits is continuous for these topologies.
3. Take on $\mathbb{R}$ the limits of the cocountable topology. Show that the topology of part 1 is discrete, not cocountable.
:::
