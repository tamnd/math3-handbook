---
title: Exercises
---

::: exercise exr:tcpt-which {level=1}
Which of these spaces are compact? Give a reason for each.

1. The set $\{ 0, 1, 2 \}$ with any topology.
2. The set $\{ (x, y) : x^2 + y^2 < 1 \}$ of the plane.
3. The unit sphere $S^2$.
4. An infinite set with the cocountable topology.
5. The set $[0, 1]$ in the Sorgenfrey line.
6. The set $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$ in the Sorgenfrey line.
7. The set $\mathbb{Z}$ with the cofinite topology.
:::

::: exercise exr:tcpt-no-subcover {level=1}
Give an open cover with no finite subcover for each of these spaces: $\mathbb{R}$; the open disc of the plane; $\mathbb{Q} \cap [0, 1]$; the space $[0, \omega_1)$.
:::

::: exercise exr:tcpt-interval-circle {level=1}
Show that the one-point compactification of $(0, 1)$ is homeomorphic to $S^1$, and that the one-point compactification of $[0, 1)$ is homeomorphic to $[0, 1]$.
:::

::: exercise exr:tcpt-tube-proof {level=2}
Prove @thm:tcpt-tube. For each $y \in Y$ choose a basic open set $U_y \times V_y$ with $(x, y) \in U_y \times V_y \subseteq N$, and use the compactness of $Y$.
:::

::: exercise exr:tcpt-two-compact {level=2}
Let $K$ and $L$ be disjoint compact subsets of a Hausdorff space $X$. Show that there are disjoint open sets $U \supseteq K$ and $V \supseteq L$.
:::

::: exercise exr:tcpt-intersection {level=2}
1. Show that the intersection of two compact subsets of a Hausdorff space is compact.
2. In the line with two origins, find two compact sets whose intersection is not compact.
:::

::: exercise exr:tcpt-order-max {level=2}
Let $Y$ be a totally ordered set with its order topology, let $X$ be compact, and let $f \colon X \to Y$ be continuous. Show that $f$ has a largest value. (If not, the sets $f^{-1}((-\infty, y))$ with $y \in f(X)$ cover $X$.)
:::

::: exercise exr:tcpt-product-factors {level=2}
Let $X \times Y$ be compact, and let $Y$ be nonempty. Show that $X$ is compact. Then use the tube lemma to show that the projection $X \times Y \to X$ is a closed map when $Y$ is compact, and find a closed set of $\mathbb{R} \times \mathbb{R}$ whose projection to the first factor is not closed.
:::

::: exercise exr:tcpt-lean {level=2 lean=true}
In Lean with Mathlib, prove that a closed subset of a compact space is compact, and that a compact subset of a Hausdorff space is closed. The statements are `IsClosed s → IsCompact s` under `[CompactSpace X]`, and `IsCompact s → IsClosed s` under `[T2Space X]`.
:::

::: lean exr:tcpt-lean
:::

::: exercise exr:tcpt-omega-one-closed {level=3}
1. Show that $[0, \omega_1]$ with its order topology is compact. (Let $\mathcal{U}$ be an open cover, and let $\beta$ be the least ordinal such that $[\beta, \omega_1]$ is covered by finitely many sets of $\mathcal{U}$. Show that $\beta = 0$.)
2. Deduce that $[0, \omega_1]$ is the one-point compactification of $[0, \omega_1)$.
3. Show that $[0, \omega_1]$ is sequentially compact.
:::

::: exercise exr:tcpt-q-star {level=3}
Show that the one-point compactification $\mathbb{Q}^*$ of $\mathbb{Q}$ is compact and not a Hausdorff space. Which part of the proof of @thm:tcpt-one-point fails?
:::

::: exercise exr:tcpt-closed-fibres {level=3}
Let $f \colon X \to Y$ be a closed continuous map such that each fibre $f^{-1}(y)$ is compact. Show that $f$ is proper. (Let $K \subseteq Y$ be compact, and let $\mathcal{U}$ cover $f^{-1}(K)$. For each $y \in K$ let $U_y$ be a finite union of sets of $\mathcal{U}$ that contains $f^{-1}(y)$. The set $V_y = Y \setminus f(X \setminus U_y)$ is open and holds $y$.)
:::

::: exercise exr:tcpt-compact-nbhds {level=3}
Let $X$ be a locally compact Hausdorff space, let $x \in X$, and let $W$ be an open set about $x$. Show that there is an open set $V$ about $x$ with a compact closure $\overline{V} \subseteq W$. (Apply @thm:tcpt-compact-closed in a compact set $K$ that contains a neighbourhood of $x$.)
:::

::: exercise exr:tcpt-not-sequential {level=3}
Let $X = \{ 0, 1 \}^{\mathcal{P}(\mathbb{N})}$, the product of copies of the discrete space $\{ 0, 1 \}$ indexed by the subsets of $\mathbb{N}$. Chapter 9 proves that $X$ is compact. Let $x_n \in X$ be the point with $x_n(S) = 1$ when $n \in S$ and $x_n(S) = 0$ when $n \notin S$. Show that the sequence $(x_n)$ has no convergent subsequence. (For a subsequence $(x_{n_k})$, look at the coordinate $S = \{ n_2, n_4, n_6, \dots \}$.)
:::

::: exercise exr:tcpt-bicompact {level=4 source=alexandroffurysohn1924}
Fréchet called a space compact when each infinite subset has a limit point, the limit point compactness of @def:tcpt-limit-point-compact. Alexandroff and Urysohn called a space bicompact when each open cover has a finite subcover. Read the definitions in their paper. Then show that the two notions agree for a Hausdorff space with a countable basis. (A countable basis gives each open cover a countable subcover; then use @thm:tcpt-variants.)
:::

::: exercise exr:tcpt-alexandroff {level=4 source=alexandroff1924}
Alexandroff introduced the added point in a paper on the metrization of locally compact spaces. Let $X$ be a locally compact Hausdorff space whose one-point compactification $X^*$ is metrizable, with a metric $d$. Show that $X$ is metrizable, and that $X$ is the union of the compact sets $K_n = \{ x \in X : d(x, \infty) \ge 1/n \}$. Find a locally compact metric space whose one-point compactification is not metrizable.
:::
