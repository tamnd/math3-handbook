---
title: Building continuous maps
---

Most maps are built from simpler ones. This section gives the rules, which are the same as in N3 and have shorter proofs.

::: proposition prop:tmap-composition (Constants, identity and composites)
Each constant map $X \to Y$ and the identity map of $X$ are continuous. If $f \colon X \to Y$ and $g \colon Y \to Z$ are continuous, then so is $g \circ f$.
:::

::: proof
A constant map with value $c$ has the preimage $X$ or $\varnothing$, as $c \in V$ or not. The identity has $V$ as the preimage of $V$. For $W$ open in $Z$, $(g \circ f)^{-1}(W) = f^{-1}(g^{-1}(W))$, and $g^{-1}(W)$ is open, so its preimage under $f$ is open.
:::

::: lean prop:tmap-composition
:::

For a subset $A$ of $X$, the sets $U \cap A$ with $U$ open in $X$ are a topology on $A$. Chapter 3 studies this topology, the subspace topology, and here we use it for restrictions. The closed sets of $A$ are the sets $F \cap A$ with $F$ closed in $X$, since $A \setminus (U \cap A) = (X \setminus U) \cap A$.

If $f \colon X \to Y$ is continuous and $A \subseteq X$, the restriction $f|_A$ is continuous, since $(f|_A)^{-1}(V) = f^{-1}(V) \cap A$. If $f(X) \subseteq B \subseteq Y$, the map $f$ with the target $B$ is continuous, since the preimage of $V \cap B$ is $f^{-1}(V)$. So we can shrink the domain and the target of a continuous map, or enlarge the target, and keep continuity.

The next theorem glues maps that are given on pieces of $X$, as in @fig:tmap-pasting.

::: theorem thm:tmap-pasting (Pasting lemma)
Let $X = A \cup B$ with $A$ and $B$ closed in $X$, and let $f \colon A \to Y$ and $g \colon B \to Y$ be continuous maps with $f = g$ on $A \cap B$. Then the map $h \colon X \to Y$ with $h = f$ on $A$ and $h = g$ on $B$ is continuous. The same holds for a finite cover of $X$ by closed sets, and for any cover of $X$ by open sets.
:::

::: proof
We prove the case of two closed sets; @exr:tmap-pasting-proof treats the others. Let $F$ be closed in $Y$. Then $h^{-1}(F) = f^{-1}(F) \cup g^{-1}(F)$. The set $f^{-1}(F)$ is closed in $A$, so it is $C \cap A$ for a closed set $C$ of $X$, and it is closed in $X$ as the intersection of two closed sets. In the same way $g^{-1}(F)$ is closed in $X$. So $h^{-1}(F)$ is a union of two closed sets, and it is closed.
:::

::: figure fig:tmap-pasting {fig=g1-tmap-pasting width=0.95}
(a) The map $x$ on the closed piece $A = [0, 1]$ and $2 - x$ on the closed piece $B = [1, 2]$ agree at $1$, and the pasted map is continuous. (b) The map $0$ on $A = [0, 1)$ and $1$ on $B = [1, 2]$: each piece is continuous, but $A$ is not closed, and the pasted map jumps at $1$.
:::

The pasting lemma fails for infinite closed covers: the sets $\{ x \}$ are closed in $\mathbb{R}$ and cover it, and each map is continuous on each of them. Panel (b) of @fig:tmap-pasting shows that it also fails when a piece is not closed.

A subbasis (@def:tsp-subbasis) gives a smaller test than a basis.

::: proposition prop:tmap-subbasis-test (Subbasis test)
Let $\mathcal{S}$ be a subbasis of the topology of $Y$. A map $f \colon X \to Y$ is continuous exactly when $f^{-1}(S)$ is open for each $S \in \mathcal{S}$.
:::

::: proof
The condition is needed, since each $S \in \mathcal{S}$ is open. Conversely, by @prop:tsp-subbasis-generates each open set of $Y$ is a union of finite intersections of members of $\mathcal{S}$. Preimages keep unions and intersections, so the preimage of an open set is a union of finite intersections of open sets, and it is open.
:::

::: lean prop:tmap-subbasis-test
:::

The open rays $(a, \infty)$ and $(-\infty, b)$ form a subbasis of $\mathbb{R}$. So $f \colon X \to \mathbb{R}$ is continuous exactly when the sets $\{ f > a \}$ and $\{ f < b \}$ are open for all $a$ and $b$. @exr:tmap-subbasis-order uses this test.

::: check chk:tmap-building
1. Let $f(x) = x$ for $x \le 0$ and $f(x) = x^2$ for $x \ge 0$. Show that $f \colon \mathbb{R} \to \mathbb{R}$ is continuous.
2. Let $R$ be $\mathbb{R}$ with the open sets $\varnothing$, $\mathbb{R}$ and $(a, \infty)$ for $a \in \mathbb{R}$. Show that the identity map from $\mathbb{R}$ with its usual topology to $R$ is continuous, and that $x \mapsto -x$ from $R$ to $R$ is not.
3. Cover $\mathbb{R}$ by two disjoint sets that are neither open nor closed, and give continuous maps on them that paste to a map that is not continuous.
:::
