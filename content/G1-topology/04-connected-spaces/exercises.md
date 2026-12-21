---
title: Exercises
---

::: exercise exr:tcon-plane-sets {level=1}
Which of these subsets of $\mathbb{R}^2$ are connected, and which are path-connected?

1. The set of the points with at least one rational coordinate.
2. The set of the points with both coordinates rational.
3. The union of the open discs of radius $1$ about $(0, 0)$ and about $(2, 0)$.
4. The same union with the point $(1, 0)$ added.
:::

::: exercise exr:tcon-q-cantor {level=1}
1. Show that the components of $\mathbb{Q}$ are its points, and that so are its quasi-components.
2. Show that the components of the Cantor set are its points.
:::

::: exercise exr:tcon-sorgenfrey {level=1}
Show that each set $[a, b)$ is clopen in the Sorgenfrey line, and deduce that the line is totally disconnected. Is it locally connected?
:::

::: exercise exr:tcon-union-proof {level=2}
Prove part 2 of @thm:tcon-union. Show by induction that $A_1 \cup \dots \cup A_n$ is connected, and apply part 1 to these sets.
:::

::: exercise exr:tcon-cofinite {level=2}
Let $X$ be an infinite set with the cofinite topology.

1. Show that $X$ is connected, and that so is each infinite subset of $X$.
2. Compare with @exr:mcon-countable: a connected metric space with two points is uncountable. Find a countable connected space with two points or more.
:::

::: exercise exr:tcon-path-relation {level=2}
Show that the relation $\simeq$ of @def:tcon-path-component is an equivalence relation. Write the path for the transitive step as one map on $[0, 1]$, and show that it is continuous with @thm:tmap-pasting.
:::

::: exercise exr:tcon-interval-square {level=2}
1. Show that $[0, 1]$ and $[0, 1]^2$ are not homeomorphic.
2. Show that the circle minus any two points is not connected, and that the theta curve of @fig:tcon-cut-points minus some two points is connected. Deduce that the two spaces are not homeomorphic.
3. Show that the circle $S^1$ and the sphere $S^2$ are not homeomorphic.
:::

::: exercise exr:tcon-sine-local {level=2}
1. Show that the topologist's sine curve is not locally connected at the point $(0, 0)$.
2. Show that a component of a locally connected space is open and closed.
:::

::: exercise exr:tcon-lean {level=2 lean=true}
In Mathlib, a set `s` is connected when `IsConnected s` holds. Prove these two facts in Lean.

1. The image of a connected set under a continuous map is connected.
2. Let `s i` be a connected subset of `X i` for each `i`. Then the product set `Set.univ.pi s` is connected.
:::

::: lean exr:tcon-lean
:::

::: exercise exr:tcon-products-proof {level=3}
Let $(X_i)_{i \in I}$ be nonempty spaces and let $X = \prod_i X_i$ be not empty.

1. Show that $X$ connected implies that each $X_i$ is connected.
2. Write out the step of the proof of @thm:tcon-products that the set $X_F$ is homeomorphic to $\prod_{i \in F} X_i$.
3. Show that the set $D$ of that proof is not closed when infinitely many $X_i$ have two points or more.
:::

::: exercise exr:tcon-quasi-proof {level=3}
Prove parts 1 and 2 of @prop:tcon-quasi.
:::

::: exercise exr:tcon-local-quotient {level=3}
Let $X$ be locally connected and let $q \colon X \to Y$ be a quotient map.

1. Let $W$ be open in $Y$ and let $C$ be a component of $W$. Show that $q^{-1}(C)$ is a union of components of the open set $q^{-1}(W)$.
2. Deduce that $Y$ is locally connected.
:::

::: exercise exr:tcon-cofinite-paths {level=3}
Let $X = \mathbb{N}$ with the cofinite topology. Show that $X$ is not path-connected. Let $\gamma$ be a path with $\gamma(0) \ne \gamma(1)$, and apply @exr:mcon-sierpinski to the sets $\gamma^{-1}(n)$.
:::

::: exercise exr:tcon-compact-quasi {level=3}
Let $X$ be a compact Hausdorff space. Chapter 6 proves that two disjoint closed sets of $X$ lie in disjoint open sets. Use this fact to show that each quasi-component $Q$ of $X$ is connected, and so that $Q$ is a component.

1. Suppose that $Q = A \cup B$ with $A$ and $B$ disjoint, closed and not empty, and take disjoint open sets $U \supseteq A$ and $V \supseteq B$.
2. Show that finitely many clopen sets about a point of $Q$ have an intersection $W \subseteq U \cup V$.
3. Show that $W \cap U$ is clopen, and find a contradiction.
:::

::: exercise exr:tcon-sura-bura {level=4 source=engelking1989}
Šura-Bura's lemma says that in a compact Hausdorff space $X$ each component $C$ is the intersection of the clopen sets that contain it.

1. Derive the lemma from @exr:tcon-compact-quasi.
2. Let $U$ be open with $C \subseteq U$. Show that there is a clopen set $W$ with $C \subseteq W \subseteq U$.
3. Deduce that a compact Hausdorff space that is totally disconnected has a basis of clopen sets.
:::

::: exercise exr:tcon-lennes {level=4 source=lennes1911}
Lennes called two sets separated when neither of them meets the closure of the other, and called a set connected when it is not the union of two nonempty separated sets.

1. Show that a subset $A$ of a space $X$ is connected in the sense of @def:tcon-connected exactly when it is not the union of two nonempty separated sets.
2. Show that two disjoint closed sets are separated, and that $(0, 1)$ and $(1, 2)$ are separated, while $(0, 1]$ and $(1, 2)$ are not.
:::
